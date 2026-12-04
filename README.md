# AI Social Video Studio

Arabic-first, mobile-oriented local video production studio.

## Current capabilities
- Arabic RTL dashboard with responsive section navigation and browser-local export preferences, persistent SQLite projects/jobs, script editor and storyboard.
- User-supplied content brief, research notes and source references; factual projects warn when references are missing.
- Deterministic Arabic scripts, hooks, scene plans, descriptions and hashtags (not LLM inference).
- Scene timeline, real Pillow scene previews, camera controls and editable subtitles.
- User media upload, validation, preview, license/source metadata and replacement.
- Original Pillow graphic scenes with zoom, pan and static camera movement.
- FFmpeg H.264 MP4 export in vertical 9:16, landscape 16:9 and square 1:1 with quality profiles.
- Local audio production: narration/music upload, sync, trim, volume, fades, ducking, normalization and AAC verification.
- ffprobe quality reports, persistent progress, cooperative cancellation and retry.
- Standalone render CLI and manual GitHub Actions workflow that produces a downloadable video package without external AI APIs.
- Portable project ZIP export/import with referenced image backgrounds.\n- Offline system health checks and Termux start/test scripts.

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
python scripts/check_system.py
bash scripts/run_tests.sh
bash scripts/start.sh
```
Open http://127.0.0.1:8080 and keep Termux running. Preserve studio.sqlite3, uploads/ and output/ when backing up.

## Render from the command line
```bash
python scripts/render_video.py --topic "موضوع الفيديو" --duration 20 --style documentary --profile vertical --quality draft
```
Or open GitHub Actions → Render Studio Video, enter the topic and export settings, then download the verified artifact package.

## Documentation
See docs/USER_GUIDE.md, docs/API.md, docs/CONFIGURATION.md and docs/TROUBLESHOOTING.md for usage, endpoints and local setup.

## Tests
```bash
python -m compileall -q engine app scripts tests
python -m unittest discover -s tests -v
```
FFmpeg and ffprobe are required for rendering and audio integration tests.
