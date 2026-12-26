"""Checks your work.

  python check.py 1              check your starter.py for week 1
  python check.py 1 --solution   check the finished solution instead
  python check.py all            check every week
  python check.py capstone       run the final project's tests

These checks use a pretend LLM, so they are free and need no keys.
"""
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def main() -> int:
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if len(args) != 1:
        print(__doc__)
        return 2
    target = "solution" if "--solution" in sys.argv else "starter"
    if args[0] == "capstone":
        paths = [ROOT / "capstone" / "tests"]
    elif args[0] == "all":
        paths = sorted(ROOT.glob("week*/test_*.py"))
    elif args[0].isdigit():
        paths = sorted(ROOT.glob(f"week{int(args[0]):02d}_*/test_*.py"))
    else:
        paths = []
    if not paths:
        print("No automatic check for that. Week 8 uses: python -m week08_ship_it.smoke")
        return 2
    print(f"Checking {args[0]}" + ("" if args[0] == "capstone" else f" ({target}.py)"))
    env = {**os.environ, "KIT_TARGET": target}
    code = subprocess.call(
        [sys.executable, "-m", "pytest", "-q", "--tb=short", *map(str, paths)], cwd=ROOT, env=env
    )
    print("\nPassed. Do the 'Done when' check in the README next." if code == 0
          else "\nNot there yet. Read the first failure above, fix it, and run this again.")
    return code


if __name__ == "__main__":
    sys.exit(main())
