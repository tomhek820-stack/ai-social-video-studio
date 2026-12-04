# AI Social Video Studio

Arabic-first, mobile-oriented local video production studio.

## Current capabilities
- Arabic RTL Flask interface and persistent SQLite projects/jobs.
- Deterministic, editable Arabic scripts and scene storyboards (not LLM inference).
- Storyboard scene create/edit/reorder/duplicate/delete operations.
- User media upload with extension, signature and content validation, 250MB limit, and license/source metadata.
- Original Pillow-generated graphic scenes (not photorealistic footage).
- FFmpeg MP4 output in vertical 9:16, landscape 16:9 and square 1:1 profiles.
- Draft, standard and high encoding profiles.
- SRT subtitle files and local ffprobe-based video QA.
- Local audio-engine discovery and mixing of user-provided narration/music tracks.
- Downloadable script, SRT and quality report.
- GitHub Actions unit and actual FFmpeg render integration tests.

## Honest limitations
- Content generation is deterministic template logic, not an AI model.
- The graphics are programmatic illustrations, not generated photographic/video footage.
- Arabic TTS is not shipped or claimed; detected local voices are reported only. User-supplied narration can be mixed with FFmpeg using the engine helper, but a complete narration editor is not yet connected.
- SRT is downloadable; burned-in subtitles still require Arabic visual regression verification.
- Persistent jobs recover interrupted states honestly but do not resume or support cancellation/retry yet.
- The app is a local single-user tool, not authenticated public hosting.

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
Open http://127.0.0.1:8080 and keep Termux running. SQLite is stored in studio.sqlite3; preserve studio.sqlite3, uploads/ and output/ when backing up projects.

## Tests
```bash
python -m compileall -q engine app tests
python -m unittest discover -s tests -v
```
FFmpeg and ffprobe are required for rendering and media integration tests.

## Documentation
See docs/INSTALLATION.md, docs/ARCHITECTURE.md, docs/VIDEO_ENGINE.md, docs/FEATURES.md, docs/ROADMAP.md, docs/AI_POLICY.md and docs/TESTING.md.
