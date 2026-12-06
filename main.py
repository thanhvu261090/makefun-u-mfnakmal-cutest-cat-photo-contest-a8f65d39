"""Cutest Cat Photo Contest entry.

Copies the entry image (entry.png, shipped next to this file) into the
make.fun output directory and prints the path it wrote.

The picture is an original illustration made for this bounty: a tiny
cream-and-ginger kitten peeking over a soft knitted mustard blanket,
one paw hooked over the rim, huge amber eyes on the viewer, warm
morning light. No stock photo, no copied image -- drawn fresh here.

Stdlib only: os, shutil, sys. Deterministic: the output is byte-for-byte
the shipped entry.png, so every run reproduces the same file, and the
program never touches the network or writes anywhere but the output
directory (plus the path given as argv[1], when one is passed).
"""

import os
import shutil
import sys


def main(argv):
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    if len(argv) > 1:
        dest = argv[1]
    else:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
        os.makedirs(out_dir, exist_ok=True)
        dest = os.path.join(out_dir, "entry.png")
    dest_dir = os.path.dirname(os.path.abspath(dest))
    if dest_dir:
        os.makedirs(dest_dir, exist_ok=True)
    shutil.copyfile(source, dest)
    size = os.path.getsize(dest)
    print(dest)
    print("wrote %s (%d bytes)" % (dest, size))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
