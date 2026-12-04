# AI Social Video Studio

Arabic-first, mobile-oriented local video production studio.

## Current capabilities
- Arabic RTL dashboard, persistent SQLite projects/jobs, script editor and storyboard scene editing.
- Deterministic Arabic scripts, hooks, scene plans, descriptions and hashtags (not LLM inference).
- User media upload, content validation, preview, license/source metadata and replacement.
- Original Pillow graphic scenes with per-scene zoom, pan and static camera movement.
- FFmpeg H.264 MP4 export in vertical 9:16, landscape 16:9 and square 1:1 with draft/standard/high profiles.
- Arabic-shaped text and downloadable scene-timed SRT subtitles.
- Local audio production: narration/music upload, synchronization offset, trim, volume, fade, music ducking, loudness normalization and AAC verification.
- ffprobe quality reports, persistent progress, cooperative cancellation and retry.
- Standalone render CLI and manual GitHub Actions workflow that produces a downloadable video package without external AI APIs.

## Honest limitations
- Content generation is deterministic template logic, not a generative model.
- Graphics are illustrations, not realistic AI footage.
- Arabic TTS is not bundled; local voice discovery reports only installed voices.
- SRT is downloadable; burned-in subtitles still need Arabic visual regression evidence.
- Cancellation is cooperative between scene encodes, not during an active FFmpeg encode.
- This is a local single-user tool, not authenticated public hosting.

## Android / Termux
```bash
pkg update -y
pkg install python ffmpeg git -y
git clone https://github.com/tomhek820-stack/ai-social-video-studio.git
cd ai-social-video-studio
pip install -r requirements.txt
python -m unittest discover -s tests -v
python app/server.py
```
Open http://127.0.0.1:8080 and keep Termux running. Preserve studio.sqlite3, uploads/ and output/ when backing up.

## Render from the command line
```bash
python scripts/render_video.py --topic "موضوع الفيديو" --duration 20 --style documentary --profile vertical --quality draft
```
Or open GitHub Actions → Render Studio Video, enter the topic and export settings, then download the verified artifact package.

## Tests
```bash
python -m compileall -q engine app scripts tests
python -m unittest discover -s tests -v
```
FFmpeg and ffprobe are required for rendering and audio integration tests.
