# Changelog

## Autonomous implementation — production foundation
- SQLite persistence for projects and render jobs, including interrupted-job recovery.
- Arabic project dashboard, CRUD, duplicate and interactive storyboard scene editing.
- Validated media upload, preview, attribution inventory and atomic replacement.
- Deterministic Arabic script generation with style-specific scene arcs, descriptions, social description and hashtags.
- Arabic font discovery, shaping and safe-area text wrapping.
- Pillow/FFmpeg rendering for 9:16, 16:9 and 1:1 with draft/standard/high encoding profiles.
- ffprobe validation and downloadable quality report.
- Local audio engine discovery, user narration/music upload and verified AAC mixing.
- Cooperative render cancellation, per-scene progress and retry endpoint.
- Automated tests for persistence, APIs, upload security, real MP4 exports and audio mixing.
- GitHub Actions CI for compilation and integration tests.

## Known limitations
Burned-in subtitles, verified TTS synthesis, audio editing effects, public authentication and Android visual validation remain incomplete.
