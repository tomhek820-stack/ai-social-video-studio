# Video Engine Documentation

## Current rendering pipeline

The current engine uses:
- Pillow for graphic generation.
- FFmpeg for video encoding.
- Python for scene management.

## Scene generation

Function:
create_scene(scene, path, index)

Location:
engine/renderer.py

Responsibilities:
- Read scene title and visual description.
- Detect basic visual themes using Arabic keywords.
- Create a gradient background.
- Draw topic-related illustrations.
- Add Arabic title text.
- Save a JPEG scene image.

Supported theme heuristics currently include:
- Ancient Egypt.
- Space.
- Sea.
- Technology/city.
- Generic scenes.

These are illustrations, not photographic footage.

## Animation

Function:
render(project, outdir)

Current effects:
- Slow zoom using FFmpeg zoompan.
- Fade-in.
- Fade-out.
- H.264 encoding.
- 30 FPS target.
- 1080x1920 vertical output.

## Concatenation

Individual scene MP4 files are listed in list.txt and combined using FFmpeg concat demuxer.

## Subtitles

engine/subtitles.py creates SRT files.

Important:
The current renderer does not burn subtitles into the final video and does not automatically mix narration.

## Future engine requirements

1. Implement scene-specific animation.
2. Add cinematic camera movement.
3. Add licensed image and footage management.
4. Add Arabic font discovery and validation.
5. Add local TTS integration.
6. Add audio mixing.
7. Add subtitle rendering and safe-area positioning.
8. Add crossfade transitions.
9. Add output validation using ffprobe.
10. Add horizontal and square rendering presets.
11. Add rendering progress and cancellation.
12. Add configurable quality and encoding presets.

## Output requirements

Default target:
- MP4
- H.264
- 1080x1920
- 30 FPS

Every successful render must be validated before being reported as complete.
