#!/usr/bin/env python3
"""Entry for make.fun "One Line to Your Boss You'd Never Send".

Writes one line (at most 200 characters) naming the exact boss moment
to /output/entry.txt, as the judged-artifact harness requires.

The line is assembled from three beats so each part of the moment --
the praise, the token raise, and the request that undoes both -- can
be tuned on its own.
"""

import os
from pathlib import Path

PRAISE_BEAT = "At my review you called me 'irreplaceable,'"
RAISE_BEAT = "gave me a 2% raise,"
TWIST_BEAT = "then asked me to document everything so anyone could do my job by Friday."

BOSS_LINE = f"{PRAISE_BEAT} {RAISE_BEAT} {TWIST_BEAT}"


def write_entry() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(BOSS_LINE, encoding="utf-8")


if __name__ == "__main__":
    write_entry()
