# Testing Strategy

## Current checks

Run:

```bash
python -m compileall -q engine app
```

Check FFmpeg:

```bash
ffmpeg -version
```

Check Python dependencies:

```bash
pip check
```

## Manual smoke test

1. Start the application.
2. Open the local browser interface.
3. Submit a short Arabic topic.
4. Wait for the job to complete.
5. Download final.mp4.
6. Open the MP4 in a video player.
7. Verify the SRT file.
8. Verify the scene count and duration.

## Recommended automated tests

- Script generation tests.
- SRT timestamp tests.
- Arabic text handling tests.
- Scene image generation tests.
- FFmpeg rendering tests.
- Invalid input tests.
- Missing FFmpeg tests.
- Download path security tests.
- Long-duration resource tests.

## Video validation

Future versions should use ffprobe:

```bash
ffprobe -v error -show_streams -show_format output.mp4
```

Verify:
- Video stream exists.
- Expected dimensions.
- Frame rate.
- Duration.
- Audio stream when narration is enabled.

## Test integrity

Never report a successful render merely because the HTTP request succeeded.
Verify the actual output file.
