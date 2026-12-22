"""Cat working the night shift: writes the finished picture for the judge.

The image ships in this repo as entry.png (1024x1024). This program only
copies it to wherever the grader looks, using nothing but the standard
library so it runs in the pinned grading image as-is.
"""

import os
import sys

MAX_BYTES = 1024 * 1024  # the gate refuses anything over 1 MiB


def destinations():
    """Every place the judge might read entry.png from, best first."""
    seen = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        seen.append(env_dir)
    seen.append("/output")
    seen.append(os.path.join(os.getcwd(), "output"))
    return seen


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    with open(source, "rb") as fh:
        picture = fh.read()
    if not picture.startswith(b"\x89PNG"):
        raise SystemExit("entry.png is not a PNG")
    if len(picture) > MAX_BYTES:
        raise SystemExit(f"entry.png is {len(picture)} bytes, over the 1 MiB gate")
    written = 0
    for folder in destinations():
        try:
            os.makedirs(folder, exist_ok=True)
            with open(os.path.join(folder, "entry.png"), "wb") as fh:
                fh.write(picture)
            written += 1
        except OSError:
            continue
    if written == 0:
        raise SystemExit("no writable output folder")
    print(f"entry.png ({len(picture)} bytes) written to {written} folder(s)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
