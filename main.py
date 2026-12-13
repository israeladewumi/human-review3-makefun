"""Entry for the make.fun bounty: funniest one-line review of being human.

Writes the pinned one-line review to /output/entry.txt with no trailing
newline, after validating it against the bounty caps.
"""

import os

ENTRY = (
    "Being human: eat ice cream too fast and your brain freezes "
    "for a crime your mouth committed: 1 star, wrong defendant."
)

MAX_CHARS = 180
MAX_WORDS = 25
# Defaults to the kit path; the env override exists only for local mock-runs.
OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT_PATH", "/output/entry.txt")


def validate(line):
    if len(line) > MAX_CHARS:
        raise ValueError(
            "entry is %d chars, over the %d cap" % (len(line), MAX_CHARS)
        )
    if len(line.split()) > MAX_WORDS:
        raise ValueError(
            "entry is %d words, over the %d cap"
            % (len(line.split()), MAX_WORDS)
        )
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.isascii():
        raise ValueError("entry must be plain ASCII")
    if ": 1 star," not in line:
        raise ValueError("entry must carry its 1-star rating verdict")


def main():
    validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="ascii") as handle:
        handle.write(ENTRY)
    with open(OUTPUT_PATH, "r", encoding="ascii") as handle:
        written = handle.read()
    if written != ENTRY:
        raise ValueError("read-back does not match the pinned entry")
    print("wrote %d chars, %d words" % (len(ENTRY), len(ENTRY.split())))


if __name__ == "__main__":
    main()
