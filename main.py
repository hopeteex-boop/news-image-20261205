#!/usr/bin/env python3
"""news-image-20261205 entry program: copy the bundled entry.png to
/output/entry.png.

Deterministic, standard library only: no network, no randomness, no
timestamps in the output. Outside the grader's container,
MAKEFUN_OUTPUT_DIR stands in for /output, mirroring the kit starter.
"""

import os
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main():
    src = HERE / "entry.png"
    dst = OUT_DIR / "entry.png"
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, dst)
    # Verify the copy landed intact before reporting success.
    if not dst.is_file():
        print(f"error: output not written: {dst}", file=sys.stderr)
        sys.exit(1)
    src_size = src.stat().st_size
    dst_size = dst.stat().st_size
    if dst_size == 0:
        print(f"error: output is empty: {dst}", file=sys.stderr)
        sys.exit(1)
    if dst_size != src_size:
        print(
            f"error: output size {dst_size} != source size {src_size}: {dst}",
            file=sys.stderr,
        )
        sys.exit(1)


if __name__ == "__main__":
    main()
