# Video Engine Documentation

## Rendering pipeline
- Pillow draws original, deterministic graphic illustrations.
- Arabic font discovery checks STUDIO_FONT, Android Noto fonts, Linux Noto fonts and DejaVu fallback.
- arabic-reshaper and python-bidi provide connected Arabic glyphs and bidirectional display when installed.
- FFmpeg creates zoom/pan-style scene clips and assembles H.264 MP4 with fast-start metadata.
- The renderer serializes render calls because scene dimensions are shared module state.

## Export profiles
- vertical: 1080x1920
- landscape: 1920x1080
- square: 1080x1080

Quality presets choose FFmpeg preset/CRF combinations: draft (ultrafast / CRF 28), standard (veryfast / CRF 22), high (medium / CRF 18).

## Subtitles
engine/subtitles.py produces UTF-8 SRT with scene-based timing. Burn-in is not yet enabled: do not confuse a downloadable SRT with embedded subtitles.

## Audio
engine/audio.py discovers local FFmpeg/ffprobe/Piper/eSpeak executables and Arabic voices exposed by eSpeak. The application does not claim TTS unless a voice is detected. mix_audio accepts user-provided narration and optional background music and creates an AAC audio stream; a complete timeline mixer UI and ducking/fade editor remain pending.

## Verification
engine/quality.py validates project scenes and uses ffprobe to inspect actual MP4 streams, dimensions, codec and duration. Every completed render writes quality.json. The integration suite renders real MP4 files and probes all three aspect ratios.

## Limitations
Visual illustrations are not photorealistic. Device-specific Arabic font rendering still needs manual visual review. No remote AI API, hosted inference or API key is used.
