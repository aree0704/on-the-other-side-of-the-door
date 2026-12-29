"""Runs main.py twice into fresh folders and checks what it wrote."""

import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WORK = ROOT / ".work"


def run_once(name):
    folder = WORK / name
    shutil.rmtree(folder, ignore_errors=True)
    folder.mkdir(parents=True)
    env = dict(os.environ, MAKEFUN_OUTPUT_DIR=str(folder))
    subprocess.run(
        [sys.executable, "-P", "-s", str(ROOT / "main.py")],
        env=env, check=True, timeout=30,
    )
    return (folder / "entry.txt").read_bytes()


def main():
    first, second = run_once("first"), run_once("second")
    text = first.decode("utf-8")
    checks = {
        "two runs wrote the same bytes": first == second,
        "1 to 200 characters": 1 <= len(text) <= 200,
        "not blank": bool(text.strip()),
        "one line, no break at the end": len(text.splitlines()) == 1 and text == text.strip(),
        "one full stop, at the end": text.endswith(".") and text.count(".") == 1,
        "no other sentence end": "!" not in text and "?" not in text,
        "says that the keys locked themselves in": "we locked ourselves in" in text,
        "the README shows this line": f"\n> {text}\n" in (ROOT / "README.md").read_text("utf-8"),
    }
    for name, passed in checks.items():
        print("ok  " if passed else "FAIL", name)
    print(len(text), "characters:", text)
    return 0 if all(checks.values()) else 1


if __name__ == "__main__":
    sys.exit(main())
