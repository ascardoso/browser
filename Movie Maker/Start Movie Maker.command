#!/bin/bash
# Double-click to start Movie Maker. First run sets up its own Python environment (takes a minute).
cd "$(dirname "$0")"
export PATH="/opt/homebrew/bin:/usr/local/bin:$PATH"
VENV="$HOME/.movie-maker-venv"
if ! command -v ffmpeg >/dev/null; then echo "ffmpeg not found. Install it with:  brew install ffmpeg"; read -n1 -p "Press a key to close"; exit 1; fi
if [ ! -x "$VENV/bin/python" ]; then
  echo "First run: setting up Python packages (pillow, numpy, opencv)…"
  python3 -m venv "$VENV" && "$VENV/bin/pip" install -q --upgrade pip && "$VENV/bin/pip" install -q pillow numpy opencv-python-headless || { echo "Setup failed."; read -n1; exit 1; }
fi
"$VENV/bin/python" movie_maker.py
