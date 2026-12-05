"""The 5 December 2026 news-image entry program.

Copies the bundled poster (entry.png) into the make.fun output
directory and verifies the copy byte-for-byte by size.

Deterministic: no network, no randomness, no timestamps.

Gate limits the image must satisfy: PNG or JPEG, at most 1 MiB,
at most 1024 by 1024 pixels.
"""

import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")

    shutil.copyfile(source, dest)

    if not os.path.exists(dest):
        print("error: output file was not created", file=sys.stderr)
        sys.exit(1)
    if os.path.getsize(dest) == 0:
        print("error: output file is empty", file=sys.stderr)
        sys.exit(1)
    if os.path.getsize(dest) != os.path.getsize(source):
        print("error: output file size does not match the source", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
