# Changelog

## 2026-12-05 — Video backgrounds, crossfades and timeline controls
- Storyboard media picker now supports uploaded videos as scene backgrounds with a per-scene timestamp.
- FFmpeg extracts a single verified frame locally; previews and final renders use the same extracted frame.
- Portable project ZIP now preserves referenced video assets and their timestamps.
- Added real FFmpeg crossfade transitions between scenes while preserving cut transitions and legacy fade project values.
- Added draggable and keyboard-operable timeline reordering, connected to the persistent scene reorder API.
- Added integration tests for video upload/preview/project roundtrip/final MP4 and crossfade timing.
- Zero external AI APIs and no API keys.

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
Browser/device drag/drop review, human subtitle visual review, verified local Arabic TTS, animated typography/lower thirds/parallax, hard cancellation during FFmpeg encoding, public authentication and Android device-level QA remain incomplete.
