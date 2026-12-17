#!/usr/bin/env python3
"""
Session bootstrap for the quest skills. Picks the project a new session goes
in, prints settings, and creates the session folder
<root>/logs/agent-sessions/_current-<MMDD>-<name>/ with its starting files.

Modes (run one per call):

  --choose-root [--from PATH] [--open PATH [PATH ...]]
      Decide which project a new session goes in. The candidate is the git
      repository containing PATH (default: the current directory), or PATH
      itself outside a repository. The user-level settings file
      (~/.agents/skill-settings/quest.md) may list folders in its frontmatter:
        never:    sessions never go in these folders (or anything inside them)
        options:  sessions go only in one of these folders
      Both lists are optional. --open names the folders open in this
      conversation; when the candidate isn't inside an option, only options
      that are open (or inside or around an open folder) are offered, and all
      options are offered when none is open. Prints exactly one result line:
        ROOT: <path>            use this project
        ASK: <path> | <path>    ask the user which of these (may be empty)
      Never touches disk.

  --show-settings --root PATH
      Print the user-level folder lists and the project's settings file
      (<root>/.agents/skill-settings/quest.md). Never touches disk.

  --root PATH [--slug NAME] [--forked-from PATH] [--allow-same-name]
      Create the session folder under PATH/logs/agent-sessions/, named
      `_current-<MMDD>-<NAME>/` (a random color-animal pair without --slug;
      suffix -2, -3, ... if that folder exists). Seeds `current-state.md` and
      `timeline.md` from the skill's templates. `current-state.md` starts with
      frontmatter the skills read later: `name`, `started_at` (local time with
      its UTC offset) and, for a fork, `forked_from` (the origin's folder,
      prefixed with its project folder's name, e.g.
      `my-project/logs/agent-sessions/_current-1103-foo`).
      If an open session already has the same name, prints `SAME-NAME: <path>`
      and exits with status 3 without creating anything; rerun with
      --allow-same-name to create a second one anyway.

  --help, -h   Print this text.

There is no automatic reuse: the quest skill resolves a continuation (a
session the user names) before it ever calls this script.

Examples:
  python3 session-bootstrap.py --choose-root
  python3 session-bootstrap.py --show-settings --root ~/projects/my-project
  python3 session-bootstrap.py --root ~/projects/my-project --slug api-cleanup
  python3 session-bootstrap.py --root ~/projects/my-project \\
      --slug fork-skill-patches \\
      --forked-from my-project/logs/agent-sessions/_current-1103-api-cleanup
"""

from __future__ import annotations

import datetime as dt
import random
import subprocess
import sys
from pathlib import Path

LOG_ROOT = "logs/agent-sessions"  # single place to change the session log root
SETTINGS_FILE = ".agents/skill-settings/quest.md"  # project settings, relative to --root
USER_SETTINGS = Path.home() / ".agents/skill-settings/quest.md"  # user-level settings
EXIT_SAME_NAME = 3

# Word lists for readable session names (color + animal)
COLORS = [
    "amber", "azure", "black", "blue", "bronze", "brown", "coral", "cream",
    "crimson", "cyan", "gold", "green", "grey", "indigo", "ivory", "jade",
    "lavender", "lime", "mint", "navy", "olive", "orange", "peach", "pink",
    "plum", "purple", "red", "rose", "ruby", "rust", "sage", "scarlet",
    "silver", "slate", "teal", "violet", "white", "yellow",
]

ANIMALS = [
    "badger", "bear", "beaver", "bison", "cobra", "condor", "crane", "crow",
    "deer", "dolphin", "eagle", "falcon", "ferret", "finch", "fox", "gecko",
    "hare", "hawk", "heron", "ibis", "jackal", "jaguar", "kestrel", "kite",
    "lemur", "lynx", "marten", "mink", "moose", "otter", "owl", "panda",
    "parrot", "penguin", "puffin", "quail", "raven", "seal", "shrew", "skunk",
    "sloth", "snipe", "stoat", "swift", "tapir", "thrush", "vole", "weasel",
    "wolf", "wombat", "wren", "yak",
]


def say(msg: str) -> None:
    sys.stdout.write(f"[session-bootstrap] {msg}\n")


def flag_value(argv: list[str], flag: str) -> str | None:
    """Return the value after `flag`, or None when the flag is absent."""
    if flag in argv:
        i = argv.index(flag)
        if i + 1 < len(argv) and not argv[i + 1].startswith("--"):
            return argv[i + 1].strip()
        sys.exit(f"[session-bootstrap] {flag} needs a value")
    return None


def flag_values(argv: list[str], flag: str) -> list[str] | None:
    """Return every value after `flag` up to the next `--` flag, or None when absent."""
    if flag not in argv:
        return None
    i = argv.index(flag) + 1
    values: list[str] = []
    while i < len(argv) and not argv[i].startswith("--"):
        values.append(argv[i].strip())
        i += 1
    if not values:
        sys.exit(f"[session-bootstrap] {flag} needs at least one value")
    return values


def resolve_root(argv: list[str]) -> Path:
    """Return the project root passed as `--root PATH`. Exits if missing or not a dir."""
    value = flag_value(argv, "--root")
    if value is None:
        sys.exit(
            "[session-bootstrap] missing --root PATH (the project the session "
            "belongs to; run --choose-root to pick it)"
        )
    root = Path(value).expanduser().resolve()
    if not root.is_dir():
        sys.exit(f"[session-bootstrap] --root is not a directory: {root}")
    return root


# --- Frontmatter (no PyYAML dependency) ------------------------------------


def unquote(value: str) -> str:
    """Strip one level of YAML double or single quotes, undoing \\ escapes."""
    value = value.strip()
    if len(value) >= 2 and value[0] == value[-1] == '"':
        out: list[str] = []
        i = 1
        while i < len(value) - 1:
            if value[i] == "\\" and i + 1 < len(value) - 1:
                out.append(value[i + 1])
                i += 2
                continue
            out.append(value[i])
            i += 1
        return "".join(out)
    if len(value) >= 2 and value[0] == value[-1] == "'":
        return value[1:-1]
    return value


def read_frontmatter(path: Path) -> dict[str, str | list[str] | None]:
    """Read the `---` block at the top of a file: `key: value` scalars and
    block lists (`key:` followed by `  - item` lines). Returns {} when the file
    has none. Exits with a message on a line it can't read, so a typo in a
    settings file is reported rather than silently ignored.
    """
    try:
        lines = path.read_text(encoding="utf-8").splitlines()
    except OSError:
        return {}
    if not lines or lines[0].strip() != "---":
        return {}
    data: dict[str, str | list[str] | None] = {}
    current_list: list[str] | None = None
    for n, line in enumerate(lines[1:], start=2):
        if line.strip() == "---":
            return data
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        stripped = line.strip()
        if stripped.startswith("- ") and current_list is not None:
            current_list.append(unquote(stripped[2:]))
            continue
        if ":" in line and not line[0].isspace():
            key, _, rest = line.partition(":")
            rest = rest.strip()
            if rest == "":
                current_list = []
                data[key.strip()] = current_list
            elif rest.startswith("["):
                sys.exit(
                    f"[session-bootstrap] {path}:{n}: write `{key.strip()}` as a "
                    "list with one `  - item` line per entry, not [a, b]"
                )
            else:
                current_list = None
                data[key.strip()] = None if rest == "null" else unquote(rest)
            continue
        sys.exit(f"[session-bootstrap] {path}:{n}: can't read this frontmatter line: {line!r}")
    sys.exit(f"[session-bootstrap] {path}: frontmatter has no closing `---`")


def yaml_double_quoted(value: str) -> str:
    """Escape a string for a YAML double-quoted scalar."""
    escaped = value.replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n")
    return f'"{escaped}"'


# --- Choosing the project ---------------------------------------------------


def as_path(value: str) -> Path:
    return Path(value).expanduser().resolve()


def is_within(path: Path, folder: Path) -> bool:
    return path == folder or folder in path.parents


def repo_root(path: Path) -> Path:
    """The git repository containing `path`, else `path` itself."""
    try:
        out = subprocess.run(
            ["git", "-C", str(path), "rev-parse", "--show-toplevel"],
            capture_output=True, text=True, check=True,
        ).stdout.strip()
        return Path(out).resolve() if out else path
    except (OSError, subprocess.CalledProcessError):
        return path


def user_lists() -> tuple[list[Path], list[Path]]:
    """Return (never, options) from the user-level settings file."""
    data = read_frontmatter(USER_SETTINGS)
    lists: dict[str, list[Path]] = {}
    for key in ("never", "options"):
        raw = data.get(key) or []
        if isinstance(raw, str):
            raw = [raw]
        lists[key] = [as_path(v) for v in raw if v]
    never = lists["never"]
    options: list[Path] = []
    for p in lists["options"]:
        if any(is_within(p, n) for n in never):
            say(f"note: {p} is on both lists; treating it as never")
        elif not p.is_dir():
            say(f"note: option {p} doesn't exist; skipping it")
        else:
            options.append(p)
    return never, options


def choose_root(argv: list[str]) -> int:
    start = flag_value(argv, "--from")
    start_path = as_path(start) if start else Path.cwd().resolve()
    candidate: Path | None = repo_root(start_path)
    never, options = user_lists()

    if candidate is not None and any(is_within(candidate, n) for n in never):
        say(f"{candidate} is on the never list")
        candidate = None

    if options:
        if candidate is not None:
            for opt in options:
                if is_within(candidate, opt):
                    sys.stdout.write(f"ROOT: {opt}\n")
                    return 0
        open_values = flag_values(argv, "--open")
        if open_values is not None:
            open_dirs = [as_path(v) for v in open_values if v]
            open_options = [
                o for o in options
                if any(is_within(o, d) or is_within(d, o) for d in open_dirs)
            ]
            if open_options:
                options = open_options
            else:
                say("note: no option is open in this conversation; offering all of them")
        if len(options) == 1:
            sys.stdout.write(f"ROOT: {options[0]}\n")
            return 0
        sys.stdout.write("ASK: " + " | ".join(str(o) for o in options) + "\n")
        return 0

    if candidate is None:
        sys.stdout.write("ASK: \n")
        say("no allowed folder to offer; ask the user where the session should go")
        return 0
    sys.stdout.write(f"ROOT: {candidate}\n")
    return 0


def show_settings(ws: Path) -> None:
    """Print the user-level folder lists and the project's settings file."""
    never, options = user_lists()
    if never or options:
        say(f"User-level folder lists ({USER_SETTINGS}):")
        sys.stdout.write("  never: " + (", ".join(map(str, never)) or "(none)") + "\n")
        sys.stdout.write("  options: " + (", ".join(map(str, options)) or "(none)") + "\n")
    path = ws / SETTINGS_FILE
    if not path.is_file():
        say(f"No project settings ({SETTINGS_FILE}); using quest's defaults.")
        return
    say(
        f"Project settings from {SETTINGS_FILE}. Apply them: they override "
        "quest's and tidy-quest's defaults, and the project's AGENTS.md on "
        "anything about sessions."
    )
    sys.stdout.write("----- begin settings -----\n")
    text = path.read_text(encoding="utf-8")
    sys.stdout.write(text if text.endswith("\n") else text + "\n")
    sys.stdout.write("----- end settings -----\n")


# --- Creating a session -----------------------------------------------------


def now_local_iso() -> str:
    """Local time with its UTC offset, e.g. 2026-12-11T14:05:00-0800."""
    return dt.datetime.now().astimezone().strftime("%Y-%m-%dT%H:%M:%S%z")


def random_word_pair() -> str:
    return f"{random.choice(COLORS)}-{random.choice(ANIMALS)}"


def mmdd_local() -> str:
    """Return MMDD in the computer's local time (month and day, no year)."""
    return dt.datetime.now().strftime("%m%d")


def session_name(folder: Path) -> str:
    """A session's name: current-state.md frontmatter, else an older session's
    session.yml, else the folder name without `_current-MMDD-`."""
    name = read_frontmatter(folder / "current-state.md").get("name")
    if not name:
        name = read_frontmatter_like_yml(folder / "session.yml").get("name")
    if isinstance(name, str) and name:
        return name
    parts = folder.name.split("-", 2)
    return parts[2] if len(parts) == 3 else folder.name


def read_frontmatter_like_yml(path: Path) -> dict[str, str | None]:
    """Read flat `key: value` lines from an older session's session.yml."""
    try:
        lines = path.read_text(encoding="utf-8").splitlines()
    except OSError:
        return {}
    out: dict[str, str | None] = {}
    for line in lines:
        key, sep, rest = line.partition(":")
        if sep and not line[0].isspace():
            rest = rest.strip()
            out[key.strip()] = None if rest in ("", "null") else unquote(rest)
    return out


def find_open_session_dirs(log_root: Path) -> list[Path]:
    """Open `_current-*/` session folders (with current-state.md, or an older
    session's session.yml)."""
    if not log_root.exists():
        return []
    return sorted(
        p for p in log_root.glob("_current-*")
        if p.is_dir() and ((p / "current-state.md").exists() or (p / "session.yml").exists())
    )


def unique_named_session_dir(log_root: Path, mmdd: str, name: str) -> tuple[Path, str]:
    """Return (dir, folder slug) for a new session: MMDD-NAME, or MMDD-NAME-2,
    -3, ... when that folder exists. Never reuses an existing folder."""
    base = f"{mmdd}-{name}"
    slug = base
    n = 2
    while (log_root / f"_current-{slug}").exists():
        slug = f"{base}-{n}"
        n += 1
    return log_root / f"_current-{slug}", slug


def seed_files(ws: Path, session_dir: Path, frontmatter: dict[str, str]) -> None:
    """Write current-state.md (frontmatter + template) and timeline.md from
    this skill's templates, which sit next to this script's folder."""
    templates = Path(__file__).resolve().parent.parent / "references"
    for name in ("current-state.md", "timeline.md"):
        src = templates / name
        if not src.is_file():
            say(f"WARNING: missing template {src}; did not seed {name}")
            continue
        text = src.read_text(encoding="utf-8")
        if name == "current-state.md":
            head = ["---"] + [f"{k}: {yaml_double_quoted(v)}" for k, v in frontmatter.items()] + ["---", ""]
            text = "\n".join(head) + text
        dest = session_dir / name
        dest.write_text(text, encoding="utf-8")
        say(f"Seeded {dest.relative_to(ws)}")


def create_session(argv: list[str]) -> int:
    ws = resolve_root(argv)
    custom_slug = flag_value(argv, "--slug")
    forked_from = flag_value(argv, "--forked-from")
    name = custom_slug or random_word_pair()

    log_root = ws / LOG_ROOT
    others = find_open_session_dirs(log_root)
    same = [p for p in others if session_name(p).lower() == name.lower()]
    if same and "--allow-same-name" not in argv:
        for p in same:
            sys.stdout.write(f"SAME-NAME: {p.relative_to(ws)}\n")
        say(
            "an open session already has this name; nothing was created. Offer "
            "to continue it, or rerun with --allow-same-name for a second one."
        )
        return EXIT_SAME_NAME

    log_root.mkdir(parents=True, exist_ok=True)
    session_dir, slug = unique_named_session_dir(log_root, mmdd_local(), name)
    session_dir.mkdir(parents=True)

    frontmatter = {"name": name, "started_at": now_local_iso()}
    if forked_from:
        frontmatter["forked_from"] = forked_from
    seed_files(ws, session_dir, frontmatter)

    if others:
        say("FYI: other open sessions (not reused; a new session was created):")
        for p in others:
            sys.stdout.write(f"  {p.relative_to(ws)}\n")

    say(f"Active session: {session_dir.relative_to(ws)}/")
    say(f'Session ID: {slug}. Tell the user the session ID is "{slug}".')
    return 0


def main() -> int:
    argv = sys.argv[1:]
    if not argv or "--help" in argv or "-h" in argv:
        sys.stdout.write(__doc__ or "")
        return 0
    if "--choose-root" in argv:
        return choose_root(argv)
    if "--show-settings" in argv:
        show_settings(resolve_root(argv))
        return 0
    return create_session(argv)


if __name__ == "__main__":
    sys.exit(main())
