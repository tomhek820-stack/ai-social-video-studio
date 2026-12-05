# AI Social Video Studio

Arabic-first, mobile-oriented, local video production studio for Android/Termux and desktop browsers.

## Current capabilities
- Arabic RTL dashboard with responsive section navigation and browser-local export preferences.
- Persistent SQLite projects, render jobs, production history and download center.
- User-supplied content brief, research notes and references; factual projects warn when references are missing.
- Deterministic Arabic scripts, hooks, scene plans, descriptions and hashtags (not LLM inference).
- Script editor and storyboard CRUD with a duration-weighted draggable timeline and keyboard reordering.
- Image and video scene backgrounds; uploaded video frames are extracted at a chosen timestamp using local FFmpeg.
- Portable project ZIP export/import through the dashboard with referenced scene images/videos, plus an optional complete media-library archive (bounded by the import safety limits).
- Animated independent title/lower-third layers (slide-up, slide-right, fade, pop-in, Arabic right-to-left typewriter and static), camera movement, cut/crossfade transitions and safe per-scene SVG vector overlays.
- Arabic SRT and burned-in subtitle panels with connected glyph shaping, local font-family selection, configurable placement, outline and optional blur shadow.
- User media upload, validation, preview, license/source metadata and replacement.
- FFmpeg H.264 MP4 export in vertical 9:16, landscape 16:9 and square 1:1 with draft/standard/high profiles, including a two-layer SVG parallax motion mode.
- Local audio production: narration/music upload, sync, trim, volume, fades, ducking, normalization and AAC verification.
- ffprobe quality reports, persistent progress, active FFmpeg cancellation, retry and restart recovery.
- Bounded local rotating diagnostic logs and safe cleanup of temporary render intermediates.
- Standalone render CLI and manual GitHub Actions artifact workflow.
- Offline system health checks and Termux start/test scripts.

## Honest limitations
- Content generation is deterministic template logic, not a generative model.
- Graphics are locally composed illustrations and user media, not photorealistic AI footage.
- Optional Arabic WAV narration can be synthesized locally with an installed eSpeak NG Arabic voice; its speech quality is synthetic, and manual narration upload remains available.
- Android device-level subtitle readability and browser drag/drop behavior still require manual verification.
- More advanced kinetic typography presets, full SVG path/filter/text support and device-level Android visual review remain incomplete; the implemented title modes and parallax are CI-tested.
- The app is a local single-user tool, not authenticated public hosting.

## Zero external AI API
The deployed application does not call external AI, image, video, transcription or TTS APIs and does not require API keys. FFmpeg, Pillow and optional local binaries perform media processing.

## Android / Termux
```bash
pkg update -y
pkg install python ffmpeg git -y
# Optional local Arabic text-to-speech:
pkg install espeak-ng
git clone https://github.com/tomhek820-stack/ai-social-video-studio.git
cd ai-social-video-studio
pip install -r requirements.txt
python scripts/check_system.py
bash scripts/run_tests.sh
bash scripts/start.sh
```
Open http://127.0.0.1:8080 and keep Termux running. Preserve studio.sqlite3, uploads/, output/ and logs/ when backing up.

## Render from the command line
```bash
python scripts/render_video.py --topic "موضوع الفيديو" --duration 20 --style documentary --profile vertical --quality draft
```
Or open GitHub Actions → Render Studio Video, enter the topic and export settings, then download the verified artifact package.

## Documentation
See docs/USER_GUIDE.md, docs/API.md, docs/CONFIGURATION.md, docs/VIDEO_ENGINE.md and docs/TROUBLESHOOTING.md.

## Tests
```bash
python -m compileall -q engine app scripts tests
python -m unittest discover -s tests -v
```
FFmpeg and ffprobe are required for rendering and audio integration tests.
