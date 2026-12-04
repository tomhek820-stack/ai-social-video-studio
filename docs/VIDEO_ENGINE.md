# Video Engine Documentation

## Rendering
Pillow creates original scene illustrations. Arabic text uses discovered fonts and arabic-reshaper/python-bidi when installed. The renderer uses a stable 1080x1920 artwork canvas and fits the complete composition into the selected export size with a blurred background, avoiding coordinate overflow and clipping.

Per-scene camera movement supports slow zoom, pan-left, pan-right and static. FFmpeg encodes H.264 MP4 with fade-in/fade-out and fast-start metadata. Render calls are serialized because canvas dimensions are shared module state.

## Export profiles
- vertical: 1080x1920
- landscape: 1920x1080
- square: 1080x1080

Quality presets: draft (ultrafast / CRF 28), standard (veryfast / CRF 22), high (medium / CRF 18).

## Subtitles
engine/subtitles.py creates UTF-8 SRT using scene timing. The SRT is downloadable. Burn-in is not enabled because Arabic font rendering in the target FFmpeg/libass environments has not passed visual regression.

## Audio
engine/audio.py discovers local FFmpeg/ffprobe/Piper/eSpeak executables and Arabic voices exposed by eSpeak. The app accepts user narration and optional music, pads narration to the video duration, mixes with volume controls and AAC-encodes the final MP4. The actual audio stream is verified with ffprobe. TTS synthesis, trimming, fades, normalization and ducking are not implemented.

## Validation
engine/quality.py validates scenes and probes actual MP4 streams. Every completed render includes quality.json. CI generates real vertical, landscape and square MP4 files and verifies dimensions and codecs.
