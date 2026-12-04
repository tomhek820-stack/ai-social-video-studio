# Testing Strategy

Run:
```bash
python -m compileall -q engine app tests
python -m unittest discover -s tests -v
```

The GitHub Actions workflow installs FFmpeg, ffprobe and Noto fonts, compiles all Python modules and runs the unittest suite on Python 3.11.

Coverage includes:
- SQLite project persistence, deletion and interrupted-job recovery.
- API project creation, storyboard mutations, cancellation and retry.
- Upload signature/content validation, media inventory and replacement.
- Arabic deterministic script roles and SRT output.
- Actual FFmpeg MP4 creation and ffprobe verification for all three aspect ratios.
- Actual narration/music mixing and verification of the resulting audio stream and duration.
- Invalid scene and download-path handling.

Manual Android/Termux verification is still required for device-specific browser behavior, installed fonts, media playback and memory limits. Burned-in subtitle visual regression and local TTS synthesis are not claimed.
