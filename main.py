#!/usr/bin/env python3
"""Entrypoint for the news-image-20261204 entry (program/v1).

Stdlib only. Copies the pre-rendered entry.png shipped in this repository
to $MAKEFUN_OUTPUT_DIR/entry.png (default /output/entry.png) and verifies
its SHA-256 against the hash recorded at build time. No rendering happens
here and no Pillow is needed: the sandbox grader has no Pillow installed.
Exit 0 only when the copied file hashes exactly to the expected value.
"""
import hashlib
import os
import sys

EXPECTED_SHA256 = (
    "15594bca54c0711e768a8327ebc88144e8045c4735c1a7f8e65c8cbbfeed1ba9"
)


def sha256_hex(data):
    return hashlib.sha256(data).hexdigest()


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    dst = os.path.join(out_dir, "entry.png")

    try:
        with open(src, "rb") as f:
            data = f.read()
    except OSError as exc:
        print("main.py: cannot read entry.png: %s" % exc, file=sys.stderr)
        return 1

    if sha256_hex(data) != EXPECTED_SHA256:
        print("main.py: source entry.png hash mismatch", file=sys.stderr)
        return 1

    if data[:8] != b"\x89PNG\r\n\x1a\n":
        print("main.py: source entry.png is not a PNG", file=sys.stderr)
        return 1

    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError as exc:
        print("main.py: cannot create output dir: %s" % exc, file=sys.stderr)
        return 1

    try:
        fd = os.open(dst, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
        try:
            os.fchmod(fd, 0o644)
            os.write(fd, data)
        finally:
            os.close(fd)
    except OSError as exc:
        print("main.py: cannot write output: %s" % exc, file=sys.stderr)
        return 1

    try:
        with open(dst, "rb") as f:
            written = f.read()
    except OSError as exc:
        print("main.py: cannot re-read output: %s" % exc, file=sys.stderr)
        return 1

    if sha256_hex(written) != EXPECTED_SHA256:
        print("main.py: output entry.png hash mismatch", file=sys.stderr)
        return 1

    print("main.py: wrote %s (%d bytes, sha256 %s)"
          % (dst, len(written), EXPECTED_SHA256))
    return 0


if __name__ == "__main__":
    sys.exit(main())
