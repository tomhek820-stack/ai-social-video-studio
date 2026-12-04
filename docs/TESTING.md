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
- Actual crossfade rendering with FFmpeg xfade and output-duration verification; hard cuts remain covered by existing render tests.
- Drag/drop/keyboard timeline wiring smoke assertions plus API reorder tests; real browser drag event simulation and Android touch behavior remain manual.
- Arabic deterministic script roles, factual-reference warnings and SRT output including numeric-string durations.
- Actual FFmpeg MP4 creation and ffprobe verification for all three aspect ratios and camera movements.
- Actual narration/music mixing, trimming, synchronization, fades, ducking, normalization and audio stream/duration verification.
- End-to-end CLI creation of a complete verified MP4/script/SRT/quality package.
- Offline system health script and local readiness endpoint.
- Invalid scene/media references, timestamps, transitions and download paths.

Latest fully verified code commit at time of this document: d0689796e0515079c8ceb22b30dcc63555b3335b; GitHub Actions run 47436591946 passed 29 tests in 11.770 seconds. Later UI-only timeline commits require their own CI verification.

Manual Android/Termux verification is still required for device-specific browser behavior, installed fonts, subtitle readability, media playback and memory limits. Local TTS synthesis is not claimed.
