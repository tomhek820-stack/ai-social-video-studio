# AI Social Video Studio
Arabic-first social video production starter.

## Requirements
Python 3.11+, FFmpeg, Flask and Pillow.

## Run
pip install -r requirements.txt
python app/server.py

Open http://127.0.0.1:8080

## Architecture
Codex writes scripts and develops the project.
The renderer uses FFmpeg and original generated graphic scenes.
No external AI APIs or keys are required.

## Limitations
The initial renderer creates animated-production-ready scene assets
and static graphic clips. Arabic TTS requires a separately installed
local voice engine. Cloud deployment requires a hosting environment.
