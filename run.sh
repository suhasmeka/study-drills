#!/bin/bash
# Sets up Study Drills the first time, then starts it.
set -e
cd "$(dirname "$0")"

if [ ! -d .venv ]; then
  echo "Setting up (first time only)..."
  python3 -m venv .venv
fi
source .venv/bin/activate
python -m pip install -q -r requirment.txt

if [ ! -f .env ]; then
  echo "You must be 18 or older to use this."
  echo "Get a free key at https://console.groq.com/keys"
  read -r -s -p "Paste your Groq key (it stays hidden), then press Enter: " key
  echo
  cat > .env << ENV
GROQ_API_KEY=$key
GROQ_MODEL=openai/gpt-oss-120b
GROQ_VISION_MODEL=qwen/qwen3.6-27b
ENV
fi

python app.py