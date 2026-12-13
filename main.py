#!/usr/bin/env python3
"""Entry for make.fun "One Line to Your Boss You'd Never Send".

Writes one line (at most 200 characters) naming the exact boss moment
to /output/entry.txt, as the judged-artifact harness requires.
"""

import os

# The moment: praised as irreplaceable at the review, given a token
# raise, then asked to write the manual that replaces you.
LINE = (
    "At my review you called me 'irreplaceable,' gave me a 2% raise, "
    "then asked me to document everything so anyone could do my job by Friday."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
