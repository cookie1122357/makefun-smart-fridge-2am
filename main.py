"""What Your Smart Fridge Judges You For at 2 AM entry.

Final group-chat line: fourth visit, same pad thai, unresolved feelings.
"""

import os

LINE = (
    "Fourth 2 a.m. visit tonight, and still no new snacks - just the "
    "same pad thai and your unresolved feelings."
)

LIMIT = 180


def check(line):
    if not line.strip() or "\n" in line or "\r" in line:
        raise ValueError("entry must be one non-blank line")
    if len(line) > LIMIT:
        raise ValueError(f"entry is {len(line)} chars, over {LIMIT}")


def main():
    check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
