#!/usr/bin/env python3
"""Write Santa's excuse for delivering the wrong gift to /output/entry.txt."""

import os

LINE = (
    "Ho ho \u2014 oh dear, sorry, kiddo! Blitzen sneezed the nice list blurry, "
    "so you got your brother's socks... and he got your pony."
)


def main() -> int:
    target = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(target, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(LINE + "\n")
        try:
            os.chmod(target, 0o644)
        except OSError:
            pass
    except OSError:
        fallback = os.path.join(os.getcwd(), "entry.txt")
        with open(fallback, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(LINE + "\n")
        try:
            os.chmod(fallback, 0o644)
        except OSError:
            pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
