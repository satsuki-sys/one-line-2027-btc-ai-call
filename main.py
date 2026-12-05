#!/usr/bin/env python3
"""One Line, 2027: The Bold Bitcoin and AI Call.

Writes a single bold, checkable prediction about Bitcoin and AI in 2027
to /output/entry.txt (1-180 UTF-8 characters, one line).

The line stakes a dated, ratioed crossover claim: by mid-2027 AI data
centers use twice the electricity of the whole Bitcoin network, with
Bitcoin miners leasing their power to AI labs instead of mining.
"""

import os

LINE = "By mid-2027, AI data centers will use twice the electricity of the whole Bitcoin network \u2014 and miners will lease them the watts."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
