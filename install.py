#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
install.py — Install paper-suite to Claude Code and / or Codex skills directory.

Cross-platform aware (v0.2.2+): both Claude Code and Codex read SKILL.md
frontmatter, but Codex also reads the `metadata:` block (version, codex_adapter)
and the `allowed-tools:` field. We install the same files to both targets;
the platform-specific bits live in SKILL.md frontmatter and (optionally)
in marketplace manifests that you author separately.

Usage:
    python install.py                              # auto-detect target, install router + all 3 skills
    python install.py --target claude              # install to ~/.claude/skills/
    python install.py --target codex               # install to ~/.codex/skills/
    python install.py --target both                # install to both
    python install.py --only paper-suite           # install only the router
    python install.py --only paper-writing         # install only one domain skill
    python install.py --only paper-figure
    python install.py --only paper-ppt
    python install.py --dry-run                    # show what would happen, do nothing
    python install.py --check                      # just print what's installed where, don't touch

Cross-platform install notes (see docs/CROSS_PLATFORM.md):
  - Claude Code:  `cp -R <skill> ~/.claude/skills/<name>`
  - Codex 1.x+:    `cp -R <skill> ~/.codex/skills/<name>`  (also: plugin marketplace)
  - Both read SKILL.md frontmatter; Codex additionally needs `metadata:` + `allowed-tools:`
  - Our SKILL.md files include both since v0.2.2.
"""
import argparse
import fnmatch
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SKILL_SOURCES = {
    "paper-suite": ROOT,
    "paper-writing": ROOT / "writing",
    "paper-figure": ROOT / "figure",
    "paper-ppt": ROOT / "ppt",
}
SKILL_ALIASES = {
    "writing": "paper-writing",
    "figure": "paper-figure",
    "ppt": "paper-ppt",
}
SKILLS = list(SKILL_SOURCES)
SOURCE_SUB_SKILLS = {"writing", "figure", "ppt"}
GENERATED_ARTIFACT_NAMES = {
    "__pycache__",
    ".pytest_cache",
    "test_outputs",
    "out",
    "out_v2",
}
GENERATED_ARTIFACT_PATTERNS = {
    "*.pyc",
    "*.tmp",
    "*.log",
}

# Read the current VERSION (single source of truth).
VERSION_FILE = ROOT / "VERSION"


def read_version() -> str:
    if VERSION_FILE.exists():
        return VERSION_FILE.read_text(encoding="utf-8").strip()
    return "0.0.0"


def detect_targets() -> list[str]:
    """Return the list of platforms whose skills dir already exists."""
    targets = []
    if Path.home().joinpath(".claude").exists():
        targets.append("claude")
    if Path.home().joinpath(".codex").exists():
        targets.append("codex")
    return targets


def check_installed(target: str) -> dict[str, bool]:
    """Return {skill_name: is_installed} for the target platform."""
    if target == "claude":
        base = Path.home() / ".claude" / "skills"
    elif target == "codex":
        base = Path.home() / ".codex" / "skills"
    else:
        raise ValueError(f"Unknown target: {target}")
    return {s: (base / s).exists() for s in SKILLS}


def normalize_skill_name(skill_name: str) -> str:
    return SKILL_ALIASES.get(skill_name, skill_name)


def skill_source(skill_name: str) -> Path:
    normalized = normalize_skill_name(skill_name)
    return SKILL_SOURCES[normalized]


def build_ignore(_dir: str, names: list[str]) -> set[str]:
    """Ignore generated artifacts while copying installable skill folders."""
    ignored = set()
    for name in names:
        if name in GENERATED_ARTIFACT_NAMES:
            ignored.add(name)
            continue
        if any(fnmatch.fnmatch(name, pattern) for pattern in GENERATED_ARTIFACT_PATTERNS):
            ignored.add(name)
    if Path(_dir).resolve() == ROOT:
        ignored.update(SOURCE_SUB_SKILLS)
    return ignored


def rewrite_installed_skill_name(dst: Path, skill_name: str) -> None:
    """Make manually installed domain skills use the public paper-* trigger names."""
    skill_md = dst / "SKILL.md"
    if skill_name == "paper-suite" or not skill_md.exists():
        return
    text = skill_md.read_text(encoding="utf-8")
    old_name = skill_name.removeprefix("paper-")
    text = text.replace(f"name: {old_name}", f"name: {skill_name}", 1)
    skill_md.write_text(text, encoding="utf-8")


def install_skill(skill_name: str, target: str, dry_run: bool = False) -> bool:
    skill_name = normalize_skill_name(skill_name)
    src = skill_source(skill_name)
    if not src.exists():
        print(f"  [SKIP] {skill_name}: not found at {src}")
        return False
    if target == "claude":
        dst = Path.home() / ".claude" / "skills" / skill_name
    elif target == "codex":
        dst = Path.home() / ".codex" / "skills" / skill_name
    else:
        print(f"  [ERR] Unknown target: {target}")
        return False

    if dry_run:
        print(f"  [DRY] would copy {src} -> {dst}")
        return True

    dst.parent.mkdir(parents=True, exist_ok=True)
    if dst.exists():
        shutil.rmtree(dst)
    shutil.copytree(src, dst, ignore=build_ignore)
    rewrite_installed_skill_name(dst, skill_name)
    size_kb = sum(f.stat().st_size for f in dst.rglob('*') if f.is_file()) / 1024
    print(f"  [OK] {skill_name} -> {dst}  ({size_kb:.1f} KB)")
    return True


def main():
    parser = argparse.ArgumentParser(
        description="Install paper-suite to Claude Code and / or Codex (cross-platform).",
    )
    parser.add_argument("--target", choices=["claude", "codex", "both", "auto"],
                        default="auto", help="target installation directory (default: auto-detect)")
    parser.add_argument("--only", choices=SKILLS + list(SKILL_ALIASES) + ["all"], default="all",
                        help="install only specific skill (default: all)")
    parser.add_argument("--dry-run", action="store_true",
                        help="print what would happen, don't actually install")
    parser.add_argument("--check", action="store_true",
                        help="just print install status, don't touch anything")
    args = parser.parse_args()

    version = read_version()
    print(f"=== paper-suite v{version} — cross-platform installer ===")
    print(f"    See docs/CROSS_PLATFORM.md for Claude Code vs Codex differences")
    print()

    # --check: just report
    if args.check:
        targets = detect_targets() or ["claude", "codex"]
        for target in targets:
            print(f"[Target: {target}]")
            installed = check_installed(target)
            base = Path.home() / f".{target}" / "skills"
            for s in SKILLS:
                mark = "[INSTALLED]" if installed[s] else "[missing]"
                vfile = base / s / "SKILL.md"
                if vfile.exists():
                    # Read frontmatter to check version
                    text = vfile.read_text(encoding="utf-8")
                    if f"version: \"{version}\"" in text:
                        mark = "[up-to-date]"
                    else:
                        mark = "[out-of-date — run install]"
                print(f"  {mark}  {s}")
        return

    # Resolve targets
    if args.target == "auto":
        targets = detect_targets()
        if not targets:
            print("[INFO] No Claude Code or Codex detected. Use --target to specify manually.")
            print("       Or install one of them first:")
            print("         Claude Code:  pip install claude-code   (then run once)")
            print("         Codex:         pip install codex-cli      (then run once)")
            sys.exit(1)
    elif args.target == "both":
        targets = ["claude", "codex"]
    else:
        targets = [args.target]

    if args.only == "all":
        skills_to_install = SKILLS
    else:
        skills_to_install = [normalize_skill_name(args.only)]

    if args.dry_run:
        print("  (DRY RUN - no actual changes)")
    print(f"=== Installing {len(skills_to_install)} skill(s) to {len(targets)} target(s) ===")
    print()

    total = 0
    for target in targets:
        print(f"[Target: {target}]  (skills dir: ~/.{target}/skills/)")
        for skill in skills_to_install:
            if install_skill(skill, target, dry_run=args.dry_run):
                total += 1

    print()
    if args.dry_run:
        print(f"DRY: would install {total} skill(s)")
    else:
        print(f"Done. Installed {total} skill(s).")
    print()
    print("Verify: open a chat with Claude Code or Codex, and say")
    print('  "Use paper-suite to polish this paragraph"        (router triggers)')
    print('  "Use paper-writing to polish this paragraph"      (writing triggers)')
    print('  "Use paper-figure to draw a Nature line plot"     (figure triggers)')
    print('  "Use paper-ppt to make a group-meeting deck"      (ppt triggers)')
    print()
    print("Cross-platform notes:")
    print("  - Both platforms read SKILL.md frontmatter")
    print("  - Codex additionally uses `metadata:` and `allowed-tools:` (already set)")
    print("  - Both platforms are MIT-licensed, no external API calls")
    print("  - See docs/CROSS_PLATFORM.md for full details")


if __name__ == "__main__":
    main()
