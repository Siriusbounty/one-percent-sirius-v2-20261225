"""One Percent, One Last Line — entry program.

Writes a single dramatic final line from a phone clinging to
1 percent battery to /output/entry.txt as UTF-8 text.
"""

import os

LINE = (
    "You spent my last 1% tapping the battery icon to check "
    "if I was serious. I was. Goodbye."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # The grader hands us /output, but create it if it is missing.
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
