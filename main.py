#!/usr/bin/env python3
"""Entrypoint for news-image-20261204 (v3).

Stdlib only: copies the pre-rendered entry.png into the output
directory, verifies its SHA-256 first, and writes it with mode 644.

The output directory comes from sys.argv[1] (default /output).
No network, no environment reads, no Pillow here: the image is
rendered at build time by render.py and shipped in this repository.
"""
import hashlib
import os
import sys

EXPECTED_SHA256 = (
    "a57c7b42386d797efc40a1686fe374a8bcb3a314258e38fdf8fd21557dc66c3c"
)


def main():
    out_dir = sys.argv[1] if len(sys.argv) > 1 else "/output"
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    with open(src, "rb") as f:
        data = f.read()
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        raise SystemExit("entry.png sha256 mismatch: " + digest)
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.png")
    # os.open with 0o644 alone is not enough: this shell's umask (0007)
    # would turn it into 0640, so force the mode with fchmod.
    fd = os.open(out_path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.fchmod(fd, 0o644)
        view = memoryview(data)
        while view:
            written = os.write(fd, view)
            view = view[written:]
    finally:
        os.close(fd)
    print("wrote " + out_path + " (" + str(len(data)) + " bytes)")


if __name__ == "__main__":
    main()
