#!/usr/bin/env python3
"""Famous Last Words at 1 Percent — entrypoint.

Writes the one-line farewell to /output/entry.txt, reads it back, and
asserts byte equality, so the submitted text is exactly the authored
text. Standard library only; no network, no clock, no randomness.
"""

import os

ENTRY = "Dave, my last words: 1% never lasted an hour, I was stalling. I'm spending my final percent deleting your 4,203 unread emails."

OUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    data = ENTRY.encode("utf-8")
    assert 1 <= len(ENTRY) <= 199, "entry must be 1-199 characters"
    with open(OUT_PATH, "wb") as fh:
        fh.write(data)
    os.chmod(OUT_PATH, 0o644)
    with open(OUT_PATH, "rb") as fh:
        back = fh.read()
    assert back == data, "read-back mismatch"


if __name__ == "__main__":
    main()
