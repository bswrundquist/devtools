"""Install a shared skills library and select the entries each client discovers."""

from __future__ import annotations

import argparse
import json
import os
import re
import tempfile
from importlib.resources import files
from pathlib import Path

__version__ = "2.0.0"


def _data_root() -> Path:
    """Use the wheel's bundled data or the checkout's files for editable installs."""
    packaged = Path(str(files("devtools"))) / "_data"
    if packaged.is_dir():
        return packaged
    repo = Path(__file__).resolve().parents[2]
    if (repo / "skills").is_dir():
        return repo
    raise SystemExit("error: bundled skills not found")


def _profiles(root: Path) -> dict[str, list[str]]:
    groups = json.loads((root / "profiles.json").read_text(encoding="utf-8"))
    names = [name for group in groups.values() for name in group]
    if (
        set(groups) != {"global", "manual", "project"}
        or len(names) != len(set(names))
        or set(names) != {p.parent.name for p in root.glob("*/SKILL.md")}
        or any(not re.fullmatch("[a-z0-9-]+", n) for n in names)
    ):
        raise SystemExit("error: each skill must occur in exactly one profile")
    return groups


def _directory(path: Path) -> None:
    if path.is_symlink() or (path.exists() and not path.is_dir()):
        raise SystemExit(
            f"error: expected a directory at {path}. See migration in README.md."
        )


class Install:
    """Check conflicts before applying the plan. Only replace regular files."""

    def __init__(self, force: bool) -> None:
        self.force = force
        self.writes: dict[Path, tuple[bytes | None, bytes]] = {}
        self.links: dict[Path, Path] = {}
        self.skipped = 0

    def file(self, path: Path, data: bytes, *, starter: bool = False) -> None:
        if path.is_symlink():
            raise SystemExit(f"error: refusing to replace symlink {path}")
        if path.exists():
            if not path.is_file():
                raise SystemExit(f"error: expected a file at {path}")
            if starter:
                return
            old = path.read_bytes()
            if data == old:
                return
            if not self.force:
                print(f"  ! {path} differs, left alone (--force to update)")
                self.skipped += 1
                return
        else:
            old = None
        self.writes[path] = old, data

    def tree(self, source: Path, dest: Path) -> None:
        _directory(dest)
        for src in sorted(source.rglob("*")):
            if src.name == ".DS_Store" or "__pycache__" in src.parts:
                continue
            target = dest / src.relative_to(source)
            if src.is_dir():
                _directory(target)
            elif src.is_file():
                self.file(target, src.read_bytes())

    def link(self, path: Path, target: Path) -> None:
        if path.is_symlink() and path.resolve() == target.resolve():
            return
        if path.is_symlink() or path.exists():
            raise SystemExit(
                f"error: {path} already exists. See migration in README.md."
            )
        self.links[path] = target

    def manual_settings(self, path: Path, names: list[str]) -> None:
        if path.is_symlink() or (path.exists() and not path.is_file()):
            raise SystemExit(f"error: expected a regular settings file at {path}")
        old = path.read_bytes() if path.exists() else None
        try:
            settings = json.loads(old) if old is not None else {}
        except (ValueError, UnicodeError):
            raise SystemExit(f"error: invalid JSON in {path}") from None
        if not isinstance(settings, dict) or not isinstance(
            settings.get("skillOverrides", {}), dict
        ):
            raise SystemExit(
                f"error: expected JSON objects for settings and skillOverrides in {path}"
            )
        overrides = settings.setdefault("skillOverrides", {})
        changed = False
        for name in names:
            if name not in overrides:
                overrides[name] = "user-invocable-only"
                changed = True
            elif overrides[name] not in ("user-invocable-only", "off"):
                print(f"  ! keeping your existing Claude override for {name}")
                self.skipped += 1
        if changed:
            data = json.dumps(settings, ensure_ascii=False, indent=2) + "\n"
            self.writes[path] = old, data.encode("utf-8")

    def apply(self, dry_run: bool) -> None:
        if dry_run:
            print("dry run — no changes")
        for path, (old, new) in self.writes.items():
            print("  +" if old is None else "  ~", path)
            if dry_run:
                continue
            path.parent.mkdir(parents=True, exist_ok=True)
            if old is None:
                with path.open("xb") as stream:
                    if path.name == "settings.json":
                        path.chmod(0o600)
                    stream.write(new)
                continue
            with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as stream:
                temp = Path(stream.name)
                stream.write(new)
            try:
                if path.is_symlink() or path.read_bytes() != old:
                    raise SystemExit(f"error: {path} changed during installation")
                temp.chmod(path.stat().st_mode & 0o777)
                temp.replace(path)
            finally:
                temp.unlink(missing_ok=True)
        for path, target in self.links.items():
            print(f"  + {path} -> {target}")
            if not dry_run:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.symlink_to(target, target_is_directory=True)
        print(
            f"{len(self.writes)} files, {len(self.links)} links, {self.skipped} skipped"
        )


def _connect(plan: Install, root: Path, library: Path, names: list[str]) -> None:
    for client in (".agents", ".claude"):
        _directory(root / client)
        dest = root / client / "skills"
        _directory(dest)
        for name in names:
            plan.link(dest / name, library / name)


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(
        prog="devtools",
        description="Install Codex and Claude Code skills or link project skills.",
    )
    dest = parser.add_mutually_exclusive_group()
    dest.add_argument(
        "--home", type=Path, help="home for both clients (default: your home)"
    )
    dest.add_argument(
        "--dest", type=Path, help="standalone Claude directory (or $CLAUDE_DIR)"
    )
    parser.add_argument(
        "--project", type=Path, help="attach selected skills in this existing project"
    )
    parser.add_argument(
        "--skill", action="append", default=[], help="project skill (repeatable)"
    )
    parser.add_argument(
        "--dry-run", action="store_true", help="preview changes without writing"
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="update changed copies, preserving starters and overrides",
    )
    parser.add_argument("--version", action="version", version=__version__)
    args = parser.parse_args(argv)

    data = _data_root()
    src = data / "skills"
    groups = _profiles(src)
    active = groups["global"] + groups["manual"]
    home = (args.home or Path.home()).expanduser().resolve()
    library = home / "agents" / "skills"
    plan = Install(args.force)
    if args.project:
        project = args.project.expanduser().resolve()
        if args.dest or args.force or not project.is_dir() or project == home:
            parser.error(
                "choose an existing project distinct from home, without --dest or --force"
            )
        if not args.skill or set(args.skill) - set(groups["project"]):
            parser.error(
                "--project needs --skill from: " + ", ".join(groups["project"])
            )
        for name in args.skill:
            if not (library / name / "SKILL.md").is_file():
                parser.error(f"install the shared library first, missing {name}")
        _connect(plan, project, library, args.skill)
        plan.apply(args.dry_run)
        return
    if args.skill:
        parser.error("--skill requires --project")

    standalone = args.dest or (os.environ.get("CLAUDE_DIR") if not args.home else None)
    claude = (
        Path(standalone).expanduser().absolute() if standalone else home / ".claude"
    )
    _directory(claude)
    if standalone:
        _directory(claude / "skills")
        for name in active:
            plan.tree(src / name, claude / "skills" / name)
        for guide in ("SKILLS_GUIDE.md", "SKILLS_GUIDE.html"):
            plan.file(claude / "skills" / guide, (src / guide).read_bytes())
    else:
        _directory(home / "agents")
        _directory(home / ".codex")
        plan.tree(src, library)
        _connect(plan, home, library, active)
        plan.file(
            home / ".codex/AGENTS.md",
            (data / "templates/user/AGENTS.md").read_bytes(),
            starter=True,
        )
    plan.manual_settings(claude / "settings.json", groups["manual"])
    plan.tree(data / "agents", claude / "agents")
    plan.file(
        claude / "CLAUDE.md",
        (data / "templates/user/CLAUDE.md").read_bytes(),
        starter=True,
    )
    plan.apply(args.dry_run)
