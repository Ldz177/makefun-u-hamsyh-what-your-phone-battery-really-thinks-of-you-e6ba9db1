#!/usr/bin/env python3
"""Write the one-line entry (20 words) to /output/entry.txt, UTF-8."""
import os

LINE = "You've deleted that text to your ex six times today. I'm at 3%. Send it, or let us both die."


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
