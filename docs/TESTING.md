# Testing Strategy

Run:
```bash
python -m compileall -q engine app tests
python -m unittest discover -s tests -v
```

The integration suite requires FFmpeg and ffprobe. It generates an actual two-scene MP4, checks file size, probes the video stream and verifies 1080x1920 output. Other tests cover SQLite persistence across Store instances, job interruption recovery, deletion, invalid scene detection and Arabic SRT output.

GitHub Actions installs FFmpeg and Noto fonts, compiles Python and runs the same tests on Python 3.11.

Manual checks still required on Android/Termux:
- Install FFmpeg and dependencies.
- Run the Flask app and verify mobile browser behavior.
- Upload representative image, video and audio files.
- Confirm output playback and Arabic typography on the target device.

A passing unit test does not establish Arabic subtitle burn-in, TTS availability or Android compatibility.
