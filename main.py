"""Writes the keys' one-sentence excuse to entry.txt."""

import os
import sys

# "Somebody" is the person now outside: the keys took a finished chore for a
# stranger, so the line has to end on the locked door (checked below).
EXCUSE = (
    "In six years we've never once seen you take the trash out, "
    "so when somebody did, we locked the door."
)
LIMIT = 200


def problem_with(line):
    """Say what is wrong with the line, or return an empty string."""
    if not line.strip():
        return "the line is blank"
    if len(line) > LIMIT:
        return f"the line has {len(line)} characters, the limit is {LIMIT}"
    if len(line.splitlines()) != 1:
        return "the text is not a single line"
    if not line.endswith(".") or sum(line.count(mark) for mark in ".!?") != 1:
        return "the text is not one sentence with its full stop at the end"
    if not line.endswith("we locked the door."):
        return "the line does not end on the locked door"
    return ""


def main():
    problem = problem_with(EXCUSE)
    if problem:
        print(f"error: {problem}", file=sys.stderr)
        return 1
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "wb") as handle:
        handle.write(EXCUSE.encode("utf-8"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
