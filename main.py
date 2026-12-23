#!/usr/bin/env python3
"""Write Santa's excuse for delivering the wrong gift to /output/entry.txt."""

import os
import tempfile
from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
FILE_MODE = 0o644

LINE = (
    "Ho ho \u2014 oh dear, sorry, kiddo! Blitzen sneezed the nice list blurry, "
    "so you got your brother's socks... and he got your pony."
)


def write_entry(target: Path) -> None:
    """Atomically write the single entry line to *target* with mode 0644."""
    target.parent.mkdir(parents=True, exist_ok=True)
    payload = (LINE + "\n").encode("utf-8")
    fd, tmp_name = tempfile.mkstemp(
        dir=str(target.parent), prefix=".entry-", suffix=".tmp"
    )
    tmp_path = Path(tmp_name)
    try:
        with os.fdopen(fd, "wb") as fh:
            fh.write(payload)
            fh.flush()
            os.fsync(fh.fileno())
        os.chmod(tmp_path, FILE_MODE)
        os.replace(tmp_path, target)
    except BaseException:
        tmp_path.unlink(missing_ok=True)
        raise
    # Re-assert the mode in case the filesystem ignored it on the temp file.
    try:
        os.chmod(target, FILE_MODE)
    except OSError:
        pass


def main() -> int:
    try:
        write_entry(OUTPUT_PATH)
    except OSError:
        write_entry(Path.cwd() / "entry.txt")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
