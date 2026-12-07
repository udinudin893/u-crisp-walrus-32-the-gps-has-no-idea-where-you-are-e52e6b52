#!/usr/bin/env python3
"""Entry for make.fun competition
"u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52"
(The GPS Has No Idea Where You Are).

Writes exactly one joke - a single line of dialogue spoken by a GPS
unit to a driver who is completely lost - to /output/entry.txt.

Python 3.13, standard library only, fully deterministic.
"""

import os

LINE = (
    "Good news \u2014 I found your destination. It is behind us. "
    "It has been behind us for some time. I did not want to worry you."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
