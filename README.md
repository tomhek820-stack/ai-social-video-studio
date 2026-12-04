# AI Social Video Studio

Arabic-first, mobile-oriented local video production studio.

## Current capabilities
- Arabic RTL responsive dashboard and persistent SQLite projects/jobs.
- Deterministic, editable Arabic scripts, descriptions, hashtags and scene storyboards (not LLM inference).
- Storyboard scene add/edit/reorder/duplicate/delete.
- User media upload, preview, license/source metadata and validated replacement.
- Original Pillow graphic scenes (not photorealistic footage).
- FFmpeg MP4 export in vertical 9:16, landscape 16:9 and square 1:1.
- Draft, standard and high encoding profiles.
- SRT subtitle files and local ffprobe quality reports.
- Arabic font discovery and connected glyph shaping when the configured dependencies/fonts are available.
- Local audio engine discovery; upload narration and optional music, set volumes, mix AAC and verify the final audio stream.
- Persistent job progress, cooperative scene-boundary cancellation and retry.
- GitHub Actions tests for persistence, APIs, upload validation, real MP4 profiles and audio mixing.

## Honest limitations
- Content generation is deterministic template logic, not a generative model.
- Graphics are programmatic illustrations, not realistic AI footage.
- Arabic TTS is not bundled or claimed; local voice discovery reports only what is actually installed.
- SRT is downloadable; burned-in subtitles need further Arabic visual regression work.
- Audio trimming, fades, normalization and ducking are not yet available.
- Cancellation is cooperative between scene encodes; it does not terminate an FFmpeg encode already in progress.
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

## Tests
```bash
python -m compileall -q engine app tests
python -m unittest discover -s tests -v
```
FFmpeg and ffprobe are required for render and audio integration tests.

## Documentation
See docs/INSTALLATION.md, docs/ARCHITECTURE.md, docs/VIDEO_ENGINE.md, docs/FEATURES.md, docs/ROADMAP.md, docs/AI_POLICY.md and docs/TESTING.md.
