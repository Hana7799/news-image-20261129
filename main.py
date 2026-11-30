#!/usr/bin/env python3
"""News-image entry for make.fun competition news-image-20261129.

Writes one image summing up the world's news of Sunday 29 November 2026
to /output/entry.png.

The image is a dense newspaper front page (1024x1024, 44 stories) drawn
for this day: Spain swings right, tankers hit in Hormuz, and Russia claims
1,246 Ukrainian drones downed, plus 41 more dated, sourced stories.

The program is deterministic and uses only the Python standard library:
it decodes the base64 image data shipped beside it in entry.png.b64 and
writes the exact same bytes on every run. It reads no network, no
environment secret, no file outside this repository, and no timestamp.

Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import base64
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA_FILE = HERE / "entry.png.b64"

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1048576  # the bounty caps the image at 1 MiB


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    encoded = DATA_FILE.read_text(encoding="ascii").strip()
    image_bytes = base64.b64decode(encoded, validate=True)
    if not image_bytes.startswith(PNG_SIGNATURE):
        raise SystemExit("entry.png.b64 does not decode to a PNG image")
    if len(image_bytes) > MAX_BYTES:
        raise SystemExit("decoded image exceeds the 1 MiB cap")
    out_path = out_dir / "entry.png"
    out_path.write_bytes(image_bytes)
    sys.stderr.write(
        "wrote %s (%d bytes)\n" % (out_path, len(image_bytes))
    )


if __name__ == "__main__":
    main()
