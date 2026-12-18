#!/bin/sh
# Regenerates every image in assets/ from the scripts in this folder.
cd "$(dirname "$0")" && for s in header contact areas research experience wave quote projects outside footer; do python3 "$s.py"; done
