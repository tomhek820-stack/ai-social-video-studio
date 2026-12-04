# AI Social Video Studio — Project Overview

## Purpose
A local-first, Arabic RTL social-video production studio designed for mobile browsers and Android/Termux.

## Implemented workflow
Topic → deterministic Arabic script → editable storyboard → user media library → Pillow scene artwork → FFmpeg render → SRT subtitles → optional narration/music mix → ffprobe quality report → downloads.

## Technology
Python, Flask, SQLite, Pillow, arabic-reshaper, python-bidi, FFmpeg and ffprobe. No external AI APIs or API keys are used.

## Implemented capabilities
- Persistent projects and render jobs.
- Arabic content templates for documentary, storytelling, education, advertising, news, facts and motivation.
- Script editing and storyboard scene add/edit/reorder/duplicate/delete.
- Image/video/audio uploads with signature and content verification, attribution metadata, preview and replacement.
- Original programmatic illustrations with per-scene zoom/pan/static camera movement.
- 9:16, 16:9 and 1:1 MP4 exports with quality profiles.
- Scene-timed SRT subtitles and Arabic typography shaping.
- Optional user narration and background music mixing with AAC verification.
- Persistent progress, cooperative scene-boundary cancellation, retry and output QA.

## Limitations
Text/script generation is deterministic and template-based, not LLM inference. Visuals are illustrations, not photorealistic footage. Arabic TTS synthesis is not bundled. SRT is downloadable but not yet burned into the video. Audio trim/fades/ducking/normalization, full visual timeline, public authentication and Android device-level visual QA remain incomplete.
