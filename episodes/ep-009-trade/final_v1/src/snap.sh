#!/usr/bin/env bash
# bash snap.sh c0 1.5,4.2 out.png [cols] [width]: snap.py with its picture library
cd "$(dirname "$0")"; uv run --no-project --with pillow python -X utf8 snap.py "$@"
