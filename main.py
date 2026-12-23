"""Phone at 1%: The Funniest Excuse.

Writes one funny line, in the phone's own voice, to /output/entry.txt.
The line blames the owner's usage in a quick list, then lands its punch
at the very end: the phone is not dying, it is quitting.
"""

import os

LINE = (
    "You opened 47 tabs, filmed the sunset in 4K, and said "
    "'five more minutes' at 20% \u2014 I'm not dying at 1%, I'm resigning."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
