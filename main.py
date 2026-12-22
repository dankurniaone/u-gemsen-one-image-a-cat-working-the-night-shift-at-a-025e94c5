"""Cat on the night shift: copy the finished picture where the judge reads it."""

import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"


def destinations():
    seen = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        seen.append(Path(env_dir))
    seen.append(Path("/output"))
    seen.append(Path.cwd() / "output")
    seen.append(HERE / "output")
    unique = []
    for path in seen:
        if path not in unique:
            unique.append(path)
    return unique


def main():
    if not SOURCE.is_file() or SOURCE.stat().st_size == 0:
        raise SystemExit("entry.png is missing next to main.py")
    written = 0
    for folder in destinations():
        try:
            folder.mkdir(parents=True, exist_ok=True)
            target = folder / "entry.png"
            if target.resolve() != SOURCE.resolve():
                shutil.copyfile(SOURCE, target)
            written += 1
        except OSError:
            continue
    if written == 0:
        raise SystemExit("could not write entry.png to any output folder")
    # One clear line for the grader log; the picture itself is the entry.
    print(f"night-shift cat: entry.png ({SOURCE.stat().st_size} bytes) "
          f"written to {written} output folder(s)")


if __name__ == "__main__":
    main()
