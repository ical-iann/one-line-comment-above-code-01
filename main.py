"""Entry for make.fun 'The Comment Above the Code'.

Writes one funny, painfully honest comment line above fragile legacy
code to /output/entry.txt (MAKEFUN_OUTPUT_DIR).
Deterministic, stdlib only, no network.
"""

import os
import sys

ENTRY = (
    "// Do not fix the typo in the column name; "
    "three reports, two cron jobs, and one angry client depend on the typo."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
