# Changelog

## 2026-12-05 — Animated title and lower-third compositor (31-test CI passed)
- Added a separate transparent Pillow title/lower-third layer so the title can animate independently from camera movement.
- Added per-scene slide-up, fade and static title animation modes.
- Added editable lower-third kicker text and opening-scene title defaults.
- Integrated title overlays into still previews and actual FFmpeg scene encoding.
- Added a real-MP4 integration test and editor wiring assertions; CI run 47437059278 passed 31 tests in 17.515 seconds.\n- Verified draft, standard and high encoding presets all produce valid H.264 MP4 files in CI run 47438771448 (36 tests).
- No external APIs or API keys.

## 2026-12-05 — Active FFmpeg cancellation and safe output cleanup (cleanup CI pending)\n- Replaced blocking FFmpeg subprocess.run calls in scene encoding and final assembly with a bounded Popen/communicate loop.\n- Cancellation now terminates an in-flight encoder, escalates to kill after five seconds and reports a real cancelled state.\n- Added a subprocess termination test; CI run 47437890475 passed 33 tests.\n- Added rotating local diagnostic logs with bounded backups and no external telemetry; log rotation test passed.\n- Added a confirmed cleanup control that removes only generated scene/title/clip/list intermediates under finished job output folders; it never deletes projects, uploaded media, final MP4, script, SRT or quality report. Cleanup preservation test passed. GitHub Actions run 47438427758 passed 35 tests in 19.339 seconds.\n\n## 2026-12-05 — Production history, navigation and preferences (32-test CI passed)\n- Added a persistent job-history endpoint and dashboard download center.\n- Only existing, whitelisted artifacts inside the output root are linked for completed jobs.\n- Added responsive Arabic navigation anchors and local browser-persisted default profile/quality preferences; CI run 47437499344 passed 32 tests.\n\n## 2026-12-05 — Video backgrounds, crossfades and timeline controls
- Storyboard media picker supports uploaded videos as scene backgrounds with a per-scene timestamp.
- FFmpeg extracts a verified frame locally; previews and final renders use the same extracted frame.
- Portable project ZIP preserves referenced video assets and timestamps.
- Added real FFmpeg crossfade transitions between scenes while preserving hard cuts and legacy fade project values.
- Added draggable and keyboard-operable timeline reordering connected to the persistent scene reorder API.
- Added integration tests for video upload/preview/project roundtrip/final MP4 and crossfade timing.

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
Animated title CI verification, browser/device drag/drop review, human subtitle visual review, verified local Arabic TTS, parallax, hard cancellation during FFmpeg encoding, public authentication and Android device-level QA remain incomplete.
