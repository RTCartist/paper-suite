#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
test_monorepo.py — 一键跑 3 个 skill 的 self-test
检查整个 monorepo 完整
"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

def run_subprocess(cmd, cwd):
    """跑一个子测试, 返回 (returncode, stdout+stderr)"""
    try:
        result = subprocess.run(
            cmd,
            cwd=cwd,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=120,
        )
        return result.returncode, (result.stdout or "") + (result.stderr or "")
    except subprocess.TimeoutExpired:
        return -1, "TIMEOUT"
    except Exception as e:
        return -2, str(e)

def main():
    print("=" * 80)
    print("paper-suite monorepo self-test")
    print("=" * 80)
    print()

    tests = [
        ("writing", "tests/test_abstract_craft.py"),
        ("figure", "tests/test_anti_defect.py"),
        ("ppt", "tests/test_deck_outline.py"),
    ]

    all_pass = True
    for skill, script in tests:
        skill_dir = ROOT / skill
        if not (skill_dir / script).exists():
            print(f"  [SKIP] {skill}: {script} not found")
            all_pass = False
            continue
        rc, output = run_subprocess(
            [sys.executable, "-X", "utf8", str(skill_dir / script)],
            cwd=skill_dir,
        )
        if rc == 0:
            print(f"  [OK]   {skill}: self-test passed (rc=0)")
        else:
            print(f"  [FAIL] {skill}: self-test failed (rc={rc})")
            # 输出最后 5 行
            for line in output.split("\n")[-10:]:
                if line.strip():
                    print(f"    | {line}")
            all_pass = False
        print()

    # 加 1 项: 顶层文件都存在
    print("=" * 80)
    print("Monorepo structure check")
    print("=" * 80)
    expected_files = [
        "README.md",
        "SKILL.md",
        "LICENSE",
        "CHANGELOG.md",
        "paper-suite.SKILL.md",
        "install.py",
    ]
    for f in expected_files:
        path = ROOT / f
        if path.exists():
            size = path.stat().st_size
            print(f"  [OK]   {f:30s}  {size:>5d} bytes")
        else:
            print(f"  [MISS] {f:30s}  MISSING")
            all_pass = False

    # 3 个 skill 都齐
    print()
    print("Sub-skill check:")
    for skill in ["writing", "figure", "ppt"]:
        skill_md = ROOT / skill / "SKILL.md"
        if skill_md.exists():
            skills_dir = ROOT / skill / "skills"
            n_sub = len([p for p in skills_dir.iterdir() if p.is_dir()]) if skills_dir.exists() else 0
            print(f"  [OK]   {skill:10s}  SKILL.md + {n_sub} sub-skill(s)")
        else:
            print(f"  [MISS] {skill:10s}  SKILL.md MISSING")
            all_pass = False

    print()
    print("=" * 80)
    if all_pass:
        print("[OK] ALL PASS: monorepo complete + 3 self-tests passed")
    else:
        print("[WARN] Some checks failed; see details above")
    print("=" * 80)
    return 0 if all_pass else 1

if __name__ == "__main__":
    sys.exit(main())
