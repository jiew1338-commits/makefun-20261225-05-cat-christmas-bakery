#!/usr/bin/env python3
"""Cat Christmas bakery entry: publish the bundled artwork as entry.png.

The image itself lives next to this script as ``entry.png``. Running the
script copies it into the output directory chosen by the ``ENTRY_OUT_DIR``
environment variable (falling back to ``/output``), creating that directory
first if needed, and prints the size of the copied file in bytes so a
caller can sanity-check that a non-empty image was produced.
"""

import os
import shutil
import sys
from pathlib import Path


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    if not source.is_file():
        print(f"missing source image: {source}", file=sys.stderr)
        return 1

    out = Path(os.environ.get("ENTRY_OUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)

    destination = out / "entry.png"
    shutil.copy(source, destination)

    size = destination.stat().st_size
    if size == 0 or size != source.stat().st_size:
        print(f"copied image size mismatch: {destination}", file=sys.stderr)
        return 1
    print(size)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
