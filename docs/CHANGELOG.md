# Changelog

## 2026-12-05 — Video media in storyboard (CI pending)
- Extended storyboard media selection to images and uploaded videos.
- Added per-scene video timestamp control and FFmpeg frame extraction using validated local media.
- Connected the same extracted frame to scene preview and final MP4 rendering.
- Extended portable project ZIP export/import to retain referenced video files and timestamps.
- Added safe media reference/timestamp validation.
- Added an integration test that generates a source MP4 locally, uploads it, previews a selected frame, exports/imports the project and renders a real MP4.
- No external APIs or API keys added.

## Autonomous implementation — local production foundation
- Added SQLite persistence for projects/jobs and interrupted-job recovery.
- Added Arabic dashboard, project CRUD, script editor, content brief, research notes and source references.
- Added interactive storyboard, duration-weighted timeline, scene previews and editable subtitles.
- Added media upload, content validation, preview, attribution and atomic replacement.
- Added deterministic Arabic scripts, descriptions, hashtags and factual-reference warnings.
- Added Arabic font discovery, shaping and wrapping.
- Added original Pillow scene artwork, camera movement and burned-in subtitle panels.
- Added FFmpeg H.264 MP4 profiles for 9:16, 16:9 and 1:1 with quality presets.
- Added SRT generation and ffprobe quality reports.
- Added user narration/music upload, synchronization, trimming, fades, ducking, normalization and AAC verification.
- Added persistent render progress, cooperative cancellation and retry.
- Added offline system health checks and Termux start/test scripts.
- Added standalone render CLI and manual GitHub Actions artifact workflow.
- Added automated persistence, API, media, subtitle, rendering, audio, CLI and health tests.

## Remaining limitations
CI verification of video-background roundtrip/rendering is pending. Human subtitle visual review, verified local Arabic TTS, advanced motion graphics, hard cancellation during FFmpeg encoding, public authentication and Android device-level QA remain incomplete.
