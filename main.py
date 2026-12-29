"""Writes the keys' one-sentence excuse to entry.txt."""

import os
import sys

# The keys turn the owner's old lie into the truth. Readers missed the locked
# door in an earlier wording, so the line has to say it outright (checked below).
EXCUSE = (
    "You told your boss you couldn't find us while we were in your hand, "
    "so this morning we locked ourselves in and made it true."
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
    if "we locked ourselves in" not in line:
        return "the line does not say that the keys locked themselves in"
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
