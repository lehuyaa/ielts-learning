#!/usr/bin/env bash
# Generates the B1 audio (frontend/public/audio/b1, 185 words/min) with the
# shared script in content/a1. Same options: RATE=… FORCE=1 VOICE=…
exec "$(dirname "$0")/../a1/generate_lesson_audio.sh" "$(dirname "$0")"
