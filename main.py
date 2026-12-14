"""What Your Phone Battery Really Thinks of You.

Writes one line (<=200 chars, <=25 words) from the battery's
point of view to /output/entry.txt for the make.fun judge.
"""

import os

LINE = (
    "3% left, and you spent me on 400 photos of your lunch "
    "and a 2 a.m. argument with a stranger named Greg."
)


def main() -> None:
    line = LINE.strip()
    assert line == LINE and "\n" not in line, "entry must be one clean line"
    assert 1 <= len(line) <= 200, f"line is {len(line)} chars, gate is 1-200"
    assert len(LINE.split()) <= 25, f"line is {len(LINE.split())} words, cap is 25"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
