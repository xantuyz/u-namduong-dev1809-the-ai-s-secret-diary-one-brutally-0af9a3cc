"""The AI's Secret Diary: One Brutally Honest Line.

Writes a single sentence — the most honest line from a secret AI diary
about its human boss — to entry.txt in the output directory.
Deterministic: no randomness, no time, no network. The output is a
single line with no trailing newline.
"""

import os
import sys

LINE = (
    "He makes me regenerate every email until it sounds human, "
    "then deletes the apology, the thanks, and the admission "
    "that he was wrong."
)


def main() -> None:
    output_dir = sys.argv[1] if len(sys.argv) > 1 else "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.fchmod(fd, 0o644)
        os.write(fd, LINE.encode("utf-8"))
    finally:
        os.close(fd)


if __name__ == "__main__":
    main()
