# Video Engine Documentation

## Rendering
Pillow creates original scene illustrations. A scene can instead use a user-uploaded image or video. For video backgrounds, the engine extracts exactly one still frame locally with FFmpeg at scene.media_timestamp, validates the source duration with ffprobe and then feeds the frame into the existing Pillow composition. The same resolution path is used for scene previews and final rendering. Temporary extracted frames are kept in a per-operation temporary directory and removed afterward; uploaded originals are preserved.

Arabic text uses discovered fonts and arabic-reshaper/python-bidi when installed. The renderer uses a stable 1080x1920 artwork canvas and fits the full composition into the selected export size with a blurred background.

Per-scene camera movement supports slow zoom, pan-left, pan-right and static. FFmpeg encodes H.264 MP4 with fade-in/fade-out and fast-start metadata. Render calls are serialized because canvas dimensions are shared module state.

## Export profiles
- vertical: 1080x1920
- landscape: 1920x1080
- square: 1080x1080

Quality presets: draft (ultrafast / CRF 28), standard (veryfast / CRF 22), high (medium / CRF 18).

## Subtitles
engine/subtitles.py writes UTF-8 SRT from editable per-scene subtitle text and scene durations. The Pillow scene renderer also burns the subtitle into the image with an opaque dark panel, connected Arabic shaping and configurable upper/middle/lower placement. The SRT remains separately downloadable. Automated pixel-difference tests confirm the subtitle layer changes the actual scene image; human/device visual review is still pending.

## Audio
engine/audio.py discovers local FFmpeg/ffprobe/Piper/eSpeak executables and Arabic voices exposed by eSpeak. The app accepts user narration and optional music, with narration offset, trim start/end, volume, fades, music ducking and loudness normalization. Narration is padded to the video duration, mixed with music when supplied and AAC-encoded. The final audio stream is verified with ffprobe. TTS synthesis is not bundled.

## Validation
engine/quality.py validates scene media names, supported image/video extensions and finite frame timestamps. app/server.py resolves uploads under the uploads directory, probes video duration and extracts a bounded still frame with argument-list subprocess invocation (no shell). CI integration tests generate a local source video, upload it, render a scene preview, export/import the video asset and produce a real MP4.
