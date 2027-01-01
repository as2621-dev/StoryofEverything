#!/usr/bin/env bash
# All Whisper work for the voice in one turn on the graphics card (needs about 5 GB): cut take 1 again (only paragraphs whose sound changed are heard),
# copy it into final_v1/ep, then time every word. Run it behind the card's lock: bash build_r1/gpu.sh 5000 "Whisper, voice" bash final_v1/voice_all.sh
set -e; cd "/e/Youtube/Story of Everything"
U=(uvx --with "google-genai>=2.32.0" --with faster-whisper --with nvidia-cublas-cu12 --with "nvidia-cudnn-cu12>=9,<10" --with numpy --with soundfile python -X utf8)
"${U[@]}" tools/tts_onetake.py episodes/ep-009-trade --take 1
cd episodes/ep-009-trade; mkdir -p final_v1/ep/audio; cp script.md script_annotated.md sections.json episode.json final_v1/ep/; cp audio/narration.wav audio/timeline.json final_v1/ep/audio/
cd final_v1; "${U[@]}" words.py
