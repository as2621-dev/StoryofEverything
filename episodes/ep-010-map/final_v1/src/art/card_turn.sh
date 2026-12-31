#!/usr/bin/env bash
# One turn on the graphics card for both jobs that still need it: the thumbnail pictures (stage6.json), then the Whisper check of the finished mix. Run it with gpu.sh.
cd "$(dirname "$0")"; uv run --script klein2.py stage6.json; echo "pictures exit $?"
cd ../..; uv run --no-project --python 3.12 --with faster-whisper --with nvidia-cublas-cu12 --with "nvidia-cudnn-cu12>=9,<10" --with numpy python -X utf8 final_v1/check_voice.py; echo "voice check exit $?"
