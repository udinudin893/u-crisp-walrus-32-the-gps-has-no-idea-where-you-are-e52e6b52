#!/usr/bin/env python3
"""Entry for make.fun competition
"u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52"
(The GPS Has No Idea Where You Are).

Writes exactly one joke - a single line of dialogue spoken by a GPS
unit to a driver who is completely lost - to /output/entry.txt.

Python 3.13, standard library only, fully deterministic.
"""

import os
import sys

LINE = (
    "Good news \u2014 I found your destination. It is behind us. "
    "It has been behind us for some time. I did not want to worry you."
)

# Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters,
# not only white space, single line, no trailing newline.
MIN_CHARS = 1
MAX_CHARS = 200


def validate(text: str) -> None:
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} chars, got {len(text)}"
        )
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")  # raises UnicodeEncodeError if not encodable


def main() -> None:
    validate(LINE)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write exact bytes: UTF-8, no trailing newline.
    with open(path, "wb") as f:
        f.write(LINE.encode("utf-8"))
    # Read back and confirm what was written is exactly the line.
    with open(path, "rb") as f:
        written = f.read().decode("utf-8")
    if written != LINE:
        raise RuntimeError("entry.txt content does not match the line")
    validate(written)


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, UnicodeError, RuntimeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        raise SystemExit(1)
