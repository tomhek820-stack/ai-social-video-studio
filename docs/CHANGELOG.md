# Changelog

## Autonomous implementation — local production foundation
- Added SQLite persistence for projects/jobs and interrupted-job recovery.
- Added Arabic dashboard, project CRUD, script editor and interactive storyboard operations.
- Added media upload, content validation, preview, attribution and atomic replacement.
- Added deterministic Arabic scripts, descriptions, hashtags and distinct scene roles.
- Added Arabic font discovery, glyph shaping and wrapping.
- Added original Pillow scene artwork and per-scene zoom/pan/static motion.
- Added FFmpeg H.264 MP4 profiles for 9:16, 16:9 and 1:1 with quality presets.
- Added SRT generation and ffprobe quality reports.
- Added user narration/music upload, synchronization, trimming, fades, ducking, normalization and AAC verification.
- Added persistent render progress, cooperative cancellation and retry.
- Added standalone render CLI and manual GitHub Actions artifact workflow.
- Added automated persistence, API, upload security, real render, audio and CLI package tests.
- Added GitHub Actions compilation and integration CI.

## Known limitations
Burned-in subtitles, verified local Arabic TTS, advanced motion graphics, hard cancellation during FFmpeg encoding, public authentication and Android device-level visual QA remain incomplete.
