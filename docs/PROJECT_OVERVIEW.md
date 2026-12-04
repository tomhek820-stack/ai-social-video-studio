# AI Social Video Studio — Project Overview

## Purpose
A local-first, Arabic RTL social-video production studio designed for mobile browsers and Android/Termux.

## Implemented workflow
Topic and user content brief → research notes and source references → deterministic Arabic script → editable storyboard → user media library → Pillow scene artwork → FFmpeg render → SRT subtitles → optional narration/music mix → ffprobe quality report → export package.

## Technology
Python, Flask, SQLite, Pillow, arabic-reshaper, python-bidi, FFmpeg and ffprobe. No external AI APIs or API keys are used.

## Implemented capabilities
- Persistent projects and render jobs.
- Arabic content templates for documentary, storytelling, education, advertising, news, facts and motivation.
- User-supplied content brief, research notes and source references; factual scripts warn when references are absent.
- Script editing and storyboard scene add/edit/reorder/duplicate/delete.
- Image/video/audio uploads with signature and content verification, attribution metadata, preview and replacement; uploaded images can be assigned to individual scenes.
- Original programmatic illustrations with per-scene zoom/pan/static camera movement.
- 9:16, 16:9 and 1:1 MP4 exports with quality profiles.
- Scene-timed SRT subtitles and Arabic typography shaping.
- Optional user narration and background music with trim, sync, fades, ducking and normalization.
- Persistent progress, cooperative scene-boundary cancellation, retry and output QA.
- Standalone CLI and manual GitHub Actions artifact workflow.

## Limitations
Text generation is deterministic and template-based, not LLM inference. Visuals are illustrations, not photorealistic footage. Arabic TTS synthesis is not bundled. SRT is downloadable but not yet burned into the video. A visual timeline, advanced motion graphics, public authentication and Android device-level visual QA remain incomplete.
