#!/bin/bash
# Double-click to start Movie Maker. First run sets up its own Python environment (takes a minute).
cd "$(dirname "$0")"

# Use the same command path as your Terminal (reads your zsh settings), plus common install locations.
USERPATH="$(/bin/zsh -lic 'print -r -- $PATH' 2>/dev/null </dev/null | tail -1)"
export PATH="$USERPATH:$PATH:/opt/homebrew/bin:/usr/local/bin:/opt/local/bin:$HOME/bin:$HOME/.local/bin"

find_tool() {  # finds a program even if your shell only knows it through its settings
  local p; p="$(command -v "$1" 2>/dev/null)"
  [ -z "$p" ] && p="$(/bin/zsh -lic "whence -p $1" 2>/dev/null </dev/null | tail -1)"
  [ -x "$p" ] && echo "$p"
}
MM_FFMPEG="$(find_tool ffmpeg)"; MM_FFPROBE="$(find_tool ffprobe)"
if [ -z "$MM_FFPROBE" ] && [ -n "$MM_FFMPEG" ] && [ -x "$(dirname "$MM_FFMPEG")/ffprobe" ]; then MM_FFPROBE="$(dirname "$MM_FFMPEG")/ffprobe"; fi
if [ -z "$MM_FFMPEG" ]; then
  echo "Movie Maker can't find ffmpeg."
  echo "In Terminal, run:  which ffmpeg   and add that folder to the PATH line in this file."
  read -n1 -p "Press a key to close"; exit 1
fi
export MM_FFMPEG MM_FFPROBE
echo "Using ffmpeg:  $MM_FFMPEG"
[ -n "$MM_FFPROBE" ] && echo "Using ffprobe: $MM_FFPROBE"

VENV="$HOME/.movie-maker-venv"
if [ ! -x "$VENV/bin/python" ]; then
  echo "First run: setting up Python packages (pillow, numpy, opencv)…"
  python3 -m venv "$VENV" && "$VENV/bin/pip" install -q --upgrade pip && "$VENV/bin/pip" install -q pillow numpy opencv-python-headless || { echo "Setup failed."; read -n1; exit 1; }
fi
"$VENV/bin/python" movie_maker.py
