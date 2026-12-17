"""Copy the bundled entry.png to the output directory.

Standard library only: the grading environment has no Pillow,
so this entrypoint must not depend on any imaging package.
The image bytes are passed through untouched, preserving the
authored artwork exactly as committed alongside this script.
"""

import os
import sys


def main():
    base = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(base, "entry.png")
    out_dir = sys.argv[1] if len(sys.argv) > 1 else os.environ.get(
        "MAKEFUN_OUTPUT_DIR", "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    with open(src, "rb") as src_file:
        payload = src_file.read()
    # Gate self-check: a whole PNG, at most 1 MiB, before anything is written.
    if not payload.startswith(b"\x89PNG\r\n\x1a\n"):
        raise ValueError("entry.png is not a PNG file")
    if len(payload) > 1_048_576:
        raise ValueError(f"entry.png is {len(payload)} bytes, over the 1 MiB gate limit")
    dst = os.path.join(out_dir, "entry.png")
    with open(dst, "wb") as dst_file:
        dst_file.write(payload)
    # Make the result readable by whoever collects the output file.
    os.chmod(dst, 0o644)
    print(f"copied {src} -> {dst} ({len(payload)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
