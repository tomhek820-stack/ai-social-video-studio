# Testing Strategy

Run:
```bash
python -m compileall -q engine app scripts tests
python -m unittest discover -s tests -v
```

The GitHub Actions workflow installs FFmpeg, ffprobe and Noto fonts, compiles all Python modules and runs the unittest suite on Python 3.11.

Coverage includes:
- SQLite project persistence, deletion and interrupted-job recovery.
- API project creation, content brief/research/reference persistence, storyboard mutations, cancellation and retry.
- Scene preview API returning an actual JPEG and subtitle pixel-difference verification.
- Image and video upload signature/content validation, media inventory and replacement.
- Video timestamp extraction from a locally generated MP4, selected-frame preview, project ZIP export/import and a real MP4 render using that video frame.
- Arabic deterministic script roles, factual-reference warnings and SRT output including numeric-string durations.
- Actual FFmpeg MP4 creation and ffprobe verification for all three aspect ratios and camera movements.
- Actual narration/music mixing, trimming, synchronization, fades, ducking, normalization and audio stream/duration verification.
- End-to-end CLI creation of a complete verified MP4/script/SRT/quality package.
- Offline system health script and local readiness endpoint.
- Invalid scene/media references, timestamps and download paths.

Manual Android/Termux verification is still required for device-specific browser behavior, installed fonts, subtitle readability, media playback and memory limits. Local TTS synthesis is not claimed.
