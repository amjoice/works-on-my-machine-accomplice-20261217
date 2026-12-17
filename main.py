"""Write the one-line excuse this entry exists to deliver.

The grader runs this program and reads /output/entry.txt: one UTF-8
line of at most 280 characters. The line is a straight-faced
confession, so the program does exactly one honest thing with it.
"""

import os
import stat

LINE = (
    "Works on my machine was technically true: my machine had the "
    "uncommitted .env, the hand-fed database, and the cached tokens, "
    "and like any good accomplice, it said nothing."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    # The grader reads /output as another user; keep the file world-readable.
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
