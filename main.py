"""Funniest One-Line Excuse for Being Late — make.fun bounty entry.

Writes one line (max 200 characters) to /output/entry.txt.
Python 3.13, standard library only, no network access.
"""

import os

ENTRY = "My bed filed for custody of me this morning, and the hearing ran long."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
