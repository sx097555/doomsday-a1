#!/usr/bin/env python3
"""The End Is Nigh: Funniest Doomsday Prediction.

Writes one line to /output/entry.txt: the day the world ends, followed
by a short funny reason. The date and the reason are one idea: December
31 is the night humanity's New Year's resolution expires, and the
universe -- like a debt collector who kept the receipt -- shows up to
collect.
"""

import os

ENTRY = (
    "The world ends on December 31, 2027 \u2014 humanity's resolution to "
    "'finally get its act together' expires at midnight, and the universe "
    "shows up to collect."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote /output/entry.txt ({len(ENTRY)} chars, "
          f"{len(ENTRY.split())} words)")


if __name__ == "__main__":
    main()
