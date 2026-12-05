# AI Social Video Studio — Project Overview

## Purpose
A local-first, Arabic RTL social-video production studio designed for mobile browsers and Android/Termux.

## Implemented workflow
Topic and user content brief → research notes and source references → deterministic Arabic script → editable storyboard → image/video media selection → local video-frame extraction → independent animated title/lower-third layer → cut/crossfade transitions and camera motion → Arabic burned subtitles/SRT → FFmpeg MP4 render → optional narration/music mix → ffprobe quality report → persistent job/download history and export.

## Technology
Python, Flask, SQLite, Pillow, arabic-reshaper, python-bidi, FFmpeg and ffprobe. No external AI APIs or API keys are used.

## Implemented capabilities
- Persistent projects and render jobs with restart recovery.
- Arabic content templates for documentary, storytelling, education, advertising, news, facts and motivation.
- User-supplied content brief, research notes and source references; factual scripts warn when references are absent.
- Script editing, storyboard scene CRUD, reorder and duration-weighted timeline.
- Drag/drop and keyboard timeline reorder controls connected to the persistent reorder API.
- Image/video/audio uploads with signature and content verification, attribution, preview and replacement.
- Uploaded image backgrounds and timestamp-based video-frame backgrounds.
- Portable project ZIP export/import from the dashboard with referenced image/video assets or the complete validated media library.
- Original Pillow illustrations, safe per-scene SVG primitive overlays, separate animated titles/lower thirds (slide-up, slide-right, fade, pop-in, Arabic typewriter and static), camera zoom/pan, SVG-backed two-layer parallax and FFmpeg crossfades.
- 9:16, 16:9 and 1:1 MP4 exports with draft/standard/high quality profiles.
- Scene-timed SRT and Arabic connected-glyph subtitles burned into rendered scenes with configurable local font family, color, size, panel opacity, outline and optional shadow blur.
- Optional user narration/music with trim, sync, fades, ducking, normalization and AAC verification.
- Persistent progress, active FFmpeg process cancellation, retry and output QA.
- Persistent production history/download center, local rotating diagnostics and safe temporary-render cleanup.
- Standalone CLI, manual GitHub Actions artifact workflow and Termux health/start/test scripts.

## Honest limitations
Text generation is deterministic and template-based, not LLM inference. Visuals are original programmatic illustrations and user-provided media, not photorealistic AI footage. Arabic TTS synthesis is optional through a locally installed eSpeak NG Arabic voice; it is synthetic rather than human-quality. Human Arabic subtitle visual QA and Android device-level performance verification remain pending. Basic SVG parallax and title animation modes are implemented and CI-tested; advanced kinetic typography remains incomplete. Public authentication/deployment is not implemented; the server binds to localhost.
