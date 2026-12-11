#!/usr/bin/env python3
"""Write the 3-ingredient recipe entry to /output/entry.txt.

One line, 138 characters, no trailing newline.
"""

import os

LINE = "Vanilla ice cream, hot espresso, flaky salt: pour the espresso over the ice cream, salt the top \u2014 tastes like a Milanese caf\u00e9 at midnight."


def main() -> None:
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
