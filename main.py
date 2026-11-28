"""Melody in Frame -- entry program.

Copies the built Your Melody image (output/entry.png, committed in this
repository) into the grader's output directory as entry.png.

Pure Python standard library: no third-party package is imported, so the
program runs unchanged in the grader's sandbox and on any plain Python 3.
Paths are resolved from this file itself, never from the working directory,
because the grader may run it from anywhere.
"""

import hashlib
import os
import shutil
import sys
from pathlib import Path


def _sha256(path):
    """Return the hex SHA-256 of the file at path."""
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _output_dir():
    """The grader's output directory, or MAKEFUN_OUTPUT_DIR outside it."""
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return Path(override)
    return Path("/output")


def main():
    here = Path(__file__).resolve().parent
    source = here / "output" / "entry.png"
    if not source.is_file():
        print("missing entry image: %s" % source, file=sys.stderr)
        return 1

    target_dir = _output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.png"
    shutil.copyfile(source, target)

    before = _sha256(source)
    after = _sha256(target)
    if before != after:
        print("copy mismatch: %s != %s" % (before, after), file=sys.stderr)
        return 1

    size = target.stat().st_size
    print("entry.png: %d bytes, sha256 %s" % (size, after))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
