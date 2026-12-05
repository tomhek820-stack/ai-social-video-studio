# Testing Strategy

Run:
```bash
python -m compileall -q engine app scripts tests
python -m unittest discover -s tests -v
```

The GitHub Actions workflow installs FFmpeg, ffprobe and Noto fonts, compiles all Python modules and runs the unittest suite on Python 3.11.

Coverage includes:
- SQLite project persistence, deletion and interrupted-job recovery.
- API project creation, content brief/research/reference persistence, storyboard mutations, save-edits-and-rerender with actual MP4/ffprobe verification, duplicate active-job guard, cancellation and retry.
- Scene preview API returning an actual JPEG and subtitle pixel-difference verification, including per-scene subtitle color, font-size, panel-opacity, outline and Gaussian shadow-blur changes; real MP4 rendering includes the shadow setting.
- Image and video upload signature/content validation, media inventory and replacement.
- Video timestamp extraction from a locally generated MP4, selected-frame preview, project ZIP export/import and a real MP4 render using that video frame. Optional full media-library ZIP export also roundtrips unreferenced image assets and attribution sidecars.
- Actual crossfade rendering with FFmpeg xfade and output-duration verification; hard cuts remain covered by existing render tests.
- Animated title/lower-third encoding through a separate RGBA overlay, including spring-like pop-in, right-to-left slide entrance and Arabic right-to-left typewriter reveal; extracted real MP4 frames verify animation and settling.
- Real Chromium mobile-viewport browser tests verify drag/drop and keyboard timeline reordering persist through the API, local export preferences survive reload, local subtitle font selection saves, and a project ZIP downloads and re-imports; run 47520367809 passed 4 tests in 5.003 seconds. Android touch behavior remains manual.
- Persistent job history and download center only expose existing, whitelisted artifacts inside the output root; active-job resume/cancel and history audio-mixer wiring passed in CI run 47439858635 (37 tests).
- Active subprocess cancellation uses a real long-running child process and verifies prompt termination; passed in run 47437890475.
- Arabic deterministic script roles, factual-reference warnings and SRT output including numeric-string durations.
- Actual FFmpeg MP4 creation and ffprobe verification for all three aspect ratios, camera movements and draft/standard/high encoding presets (36-test CI run 47438771448).
- Actual narration/music mixing, trimming, synchronization, fades, ducking, normalization and audio stream/duration verification.
- Actual Arabic eSpeak NG WAV synthesis, media-library persistence, WAV preview and use of the generated asset as narration in the FFmpeg audio mixer.
- SVG primitive parsing/security rejection, preview pixel changes, and a real MP4 frame extracted after FFmpeg encoding to verify the vector overlay is present.
- Two-layer parallax render: two frames are extracted from a real MP4 and the SVG foreground bounding box is checked for independent movement; CI run 47443743353 passed 46 tests.
- Full application process restart using two independent Python child processes; persisted project and original media survive while an in-flight job is explicitly recovered as an error (CI run 47443052461).
- End-to-end CLI creation of a complete verified MP4/script/SRT/quality package.
- Offline system health script and local readiness endpoint.
- Invalid scene/media references, timestamps, transitions, title animation modes and download paths.

Latest verified render integration evidence: GitHub Actions run 47519313831 passed 57 tests in 65.790 seconds, including the slide-right real MP4 motion assertion. Browser interaction evidence: run 47520367809 passed 4 tests in 5.003 seconds. It includes Arabic RTL typewriter/pop-in title frame-motion tests, subtitle shadow preview and MP4 coverage, full media-library ZIP roundtrip for unreferenced assets, local Arabic eSpeak synthesis/mixing, SVG overlays/parallax and two-process restart recovery.

Historical baseline before the animated-title stage: commit 8a48b42ec60be796e9abb6ee706052e74a074ca6; GitHub Actions run 47436702095 passed 29 tests in 10.832 seconds. The animated-title and lower-third real-MP4 test passed in GitHub Actions run 47437059278: 31 tests passed in 17.515 seconds. Video-background rendering, crossfades and persistent job/download history passed in run 47437346146: 32 tests passed in 24.224 seconds. Navigation/settings UI passed in run 47437499344: 32 tests passed in 18.580 seconds.

Manual Android/Termux verification is still required for device-specific browser behavior, installed fonts, subtitle readability, media playback and memory limits. Local eSpeak NG Arabic WAV synthesis is optional and tested when the CI environment provides the executable and Arabic voice; it remains synthetic rather than human-quality.
