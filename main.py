"""Grandma's funniest one-liner: the Sunday lunch audition.

Writes one original grandma text (at most 120 characters) to
/output/entry.txt, falling back to ./entry.txt for local runs.
Standard library only.
"""

import os

# Staccato sales-pitch list: Grandma is marketing her grandchild, and the
# clipped rhythm lands faster than a grammatical "employed and handy"
# (also keeps a safe margin under the 120-character gate).
LINE = (
    "Honey, I told the church ladies you're single, employed, handy. "
    "Sunday lunch is an audition. Bring pie, not excuses."
)


def main() -> None:
    target_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(target_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
