# Video Engine Documentation

## Rendering
Pillow creates original scene illustrations. A scene can instead use a user-uploaded image or video. For video backgrounds, the engine extracts one still frame locally with FFmpeg at scene.media_timestamp, validates source duration with ffprobe and feeds the frame into the Pillow composition. The same resolver is used for scene previews and final rendering. Temporary extracted frames are operation-scoped and removed afterward; uploaded originals are preserved.

Arabic text uses discovered local fonts and arabic-reshaper/python-bidi when installed; the editor exposes only locally installed font families and falls back automatically when a selected font is missing. A separate transparent Pillow layer carries the caption and optional lower-third kicker. The title layer can animate independently from the camera using slide-up, slide-right entrance, fade, spring-like pop-in, Arabic right-to-left typewriter reveal or static mode. The typewriter uses a full-frame FFmpeg geq alpha mask so encoded dimensions remain stable; CI extracts frames from a real MP4 to verify reveal motion and settling. Still previews composite the same layer at its final position. Final clips use FFmpeg overlay and alpha-fade expressions; no video frames are accumulated in Python memory.

Per-scene SVG vector overlays support rect, circle, ellipse, line, polygon and polyline primitives in a bounded viewBox. The parser rejects scripts, entities, external href/url references, images, paths, filters, CSS, unsupported attributes and malformed geometry; overlays are rasterized locally with Pillow and composited into both preview and final scene renders. SVG text, filters, path commands and transforms are intentionally not supported.

The optional parallax mode requires a vector SVG foreground. It renders the background as a separately animated slow zoom, encodes the SVG as a transparent PNG layer, then applies independent foreground translation and scale in FFmpeg before compositing the title layer. A real MP4 test extracts frames at two timestamps and verifies the foreground bounding box moves independently.

Per-scene camera movement supports slow zoom, pan-left, pan-right, static and SVG-backed parallax. The scene's transition value controls the transition into that scene: cut (default) or crossfade. Crossfade uses FFmpeg's xfade filter; overlap duration is clamped to valid clip lengths. Legacy "fade" scene values are treated as crossfade for compatibility. Opening and ending clips retain global fade-in/fade-out treatment.

## Export profiles
- vertical: 1080x1920
- landscape: 1920x1080
- square: 1080x1080

Quality presets: draft (ultrafast / CRF 28), standard (veryfast / CRF 22), high (medium / CRF 18).

## Subtitles
engine/subtitles.py writes UTF-8 SRT from editable per-scene subtitle text and scene durations. The Pillow scene renderer burns the subtitle into the image with an opaque dark panel, connected Arabic shaping and configurable upper/middle/lower placement. The SRT remains separately downloadable. Subtitle color, font size, panel opacity, outline and optional Gaussian-blurred shadow are editable per scene. Automated pixel-difference tests confirm subtitle style and shadow changes in previews; the real MP4 integration path also renders shadow settings. Human/device visual review is still pending.

## Audio
engine/audio.py discovers local FFmpeg/ffprobe/Piper/eSpeak executables and Arabic voices exposed by eSpeak. The app accepts user narration and optional music, with narration offset, trim start/end, volume, fades, music ducking and loudness normalization. Narration is padded to the video duration, mixed with music when supplied and AAC-encoded. The final audio stream is verified with ffprobe. When eSpeak NG and its Arabic voice are installed, engine/audio.py can synthesize an actual WAV locally; generated WAVs are validated with ffprobe, saved into the media library and can be selected by the narration mixer. This is optional and produces synthetic, non-human-quality speech.

## Validation
engine/quality.py validates scene media names, supported image/video extensions, finite frame timestamps, transition types, crossfade durations, title animation modes and bounded subtitle shadow settings. app/server.py resolves uploads under the uploads directory, probes video duration and extracts a bounded still frame with argument-list subprocess invocation (no shell). CI integration tests generate local source video, upload it, render a scene preview, export/import the video asset and produce a real MP4. Crossfade and animated-title tests inspect real FFmpeg output.
