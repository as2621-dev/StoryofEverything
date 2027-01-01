#!/usr/bin/env bash
# one turn on the card: the check of the voice, then the first half of the pictures
R="E:/Youtube/Story of Everything"; A="$R/episodes/ep-012-city/build_r1/art"
cd "$R" && uvx --with "google-genai>=2.32.0" --with faster-whisper --with nvidia-cublas-cu12 --with "nvidia-cudnn-cu12>=9,<10" --with numpy --with soundfile python -X utf8 tools/tts_onetake.py episodes/ep-012-city --take 1 > episodes/ep-012-city/_work/check_take1.log 2>&1; echo "voice check: exit $? at $(date +%H:%M:%S)"
cd "$A" && uv run --script klein2.py jobs_run.json > run1.log 2>&1; echo "pictures: exit $? at $(date +%H:%M:%S)"
