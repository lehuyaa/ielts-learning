#!/usr/bin/env bash
# Generates the A2 audio (frontend/public/audio/a2, 170 words/min) with the
# shared script in content/a1. Same options: RATE=… FORCE=1 VOICE=…
exec "$(dirname "$0")/../a1/generate_lesson_audio.sh" "$(dirname "$0")"
