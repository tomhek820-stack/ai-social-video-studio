# Changelog

## 2026-12-05 — Browser interaction verification, project restore UI and slide-right title motion
- Added an independent right-to-left slide entrance for title/lower-third overlays using a fixed-size FFmpeg overlay canvas; a real MP4 frame-motion test passed in CI run 47519313831 (57 tests).
- Fixed Python triple-quoted HTML template escaping so JavaScript newline and quote escapes survive rendering; repaired the dashboard startup path.
- Restored the missing project ZIP import form and result element, connecting the existing import endpoint to the Arabic UI.
- Added mobile-viewport Chromium tests for persisted drag/drop reorder, keyboard reorder, local export preference persistence, per-scene font-family save, actual ZIP download and ZIP re-import.
- Browser CI run 47520367809 passed all 4 tests in 5.003 seconds. Project import test preserves the downloaded ZIP filename when uploading it again.
- Earlier browser failures were traced to the unsupported Ubuntu 26.04 Playwright runner, HTTP 503 readiness handling, malformed inline JavaScript, missing import form elements and the temporary download path lacking a .zip filename; each cause has a targeted correction.


## 2026-12-05 — Local subtitle font selection and browser interaction coverage
- Connected the per-scene subtitle font selector to a local font inventory endpoint; only font families with installed local files are offered.
- Added graceful fallback to the automatic local font when a selected file is missing or unreadable.
- Added a preview pixel-difference test proving a selected local font changes the rendered subtitle when that family is available; CI run 47518750768 passed 54 tests in 49.865 seconds with compilation successful.
- Added real mobile-viewport browser tests for saving a selected font family and downloading the portable project ZIP.
- Corrected browser test startup so a degraded-health HTTP 503 is recognized as a live Flask server; the browser workflow is being re-run after additional test harness fixes.


## 2026-12-05 — Arabic title motion, subtitle shadows and full media-library export (50-test CI passed)
- Added an Arabic right-to-left typewriter reveal title mode using a stable full-frame FFmpeg alpha mask; extracted MP4 frames verify the reveal and settled state.
- Added a spring-like pop-in title mode with real MP4 frame-motion verification.
- Added a per-scene subtitle shadow-blur slider, bounded validation, preview pixel-difference test and real MP4 rendering coverage.
- Added an optional complete media-library ZIP export that includes unreferenced validated assets and metadata; the existing used-assets-only export remains the default.
- Bounded export archives to 100 entries and 250MB to match import safety limits; roundtrip test restores unreferenced assets and metadata.
- GitHub Actions run 47517808087 passed 50 tests in 61.631 seconds.

## 2026-12-05 — SVG-backed parallax and vector-frame cleanup (46-test CI passed)
- Added an optional two-layer parallax camera mode: the background uses a slow zoom while a transparent SVG foreground is independently translated/scaled.
- Parallax requires a valid SVG foreground; missing vector layers are rejected before render.
- Added an MP4 integration test that extracts two frames and verifies foreground bounding-box movement.
- Extended safe temporary cleanup to remove generated vector_*.png frames while preserving final MP4s and source uploads.
- GitHub Actions run 47444026301 passed 46 tests in 47.711 seconds.

## 2026-12-05 — SVG-backed two-layer parallax (46-test CI passed)
- Added a parallax camera mode requiring a validated SVG foreground layer.
- Background motion uses its own slow zoom while the transparent SVG layer is independently translated/scaled before title compositing.
- Added an MP4 integration test that extracts two frames and verifies the foreground bounds move between timestamps.
- Added cleanup coverage for temporary vector PNG frames.
- GitHub Actions run 47443743353 passed 46 tests in 46.713 seconds.

## 2026-12-05 — SVG vector scene layers and process restart recovery (44-test CI passed)
- Added a safe dependency-free SVG primitive renderer for per-scene rect, circle, ellipse, line, polygon and polyline layers.
- Connected editable SVG source to the storyboard; vector overlays are composited in previews and final scene renders.
- Rejects DTD/entities, scripts, external references, image/path/filter elements, unsupported attributes, malformed colors and invalid geometry.
- Added a real MP4 frame extraction assertion proving the SVG vector layer survives FFmpeg encoding.
- Made database/output/upload roots configurable for isolated local installations and tests.
- Added a true two-process restart test proving project and uploaded media preservation and explicit recovery of a previously running job.
- GitHub Actions run 47443052461 passed 44 tests in 25.465 seconds.

## 2026-12-05 — Local Arabic narration and subtitle styling (41-test CI passed)
- Added optional local eSpeak NG Arabic speech synthesis to a real WAV file; no remote API or key is used.
- Generated WAV files are ffprobe-validated, saved into the media library, previewable/downloadable, and selectable directly in the narration mixer.
- Fixed the history audio mixer to append to its supplied panel rather than always appending to the global notice area.
- Added per-scene subtitle color, font size, background opacity and outline controls with project validation and actual rendered-preview/MP4 coverage.
- GitHub Actions run 47441738432 passed 41 tests in 40.384 seconds.

## 2026-12-05 — Animated title and lower-third compositor (31-test CI passed)
- Added a separate transparent Pillow title/lower-third layer so the title can animate independently from camera movement.
- Added per-scene slide-up, fade and static title animation modes.
- Added editable lower-third kicker text and opening-scene title defaults.
- Integrated title overlays into still previews and actual FFmpeg scene encoding.
- Added a real-MP4 integration test and editor wiring assertions; CI run 47437059278 passed 31 tests in 17.515 seconds.
- Verified draft, standard and high encoding presets all produce valid H.264 MP4 files in CI run 47438771448 (36 tests).
- No external APIs or API keys.

## 2026-12-05 — Active FFmpeg cancellation and safe output cleanup (cleanup CI pending)
- Replaced blocking FFmpeg subprocess.run calls in scene encoding and final assembly with a bounded Popen/communicate loop.
- Cancellation now terminates an in-flight encoder, escalates to kill after five seconds and reports a real cancelled state.
- Added a subprocess termination test; CI run 47437890475 passed 33 tests.
- Added rotating local diagnostic logs with bounded backups and no external telemetry; log rotation test passed.
- Added a confirmed cleanup control that removes only generated scene/title/clip/list intermediates under finished job output folders; it never deletes projects, uploaded media, final MP4, script, SRT or quality report. Cleanup preservation test passed. GitHub Actions run 47438427758 passed 35 tests in 19.339 seconds.

## 2026-12-05 — Production history, navigation and preferences (32-test CI passed)
- Added a persistent job-history endpoint and dashboard download center.
- Only existing, whitelisted artifacts inside the output root are linked for completed jobs.
- Added responsive Arabic navigation anchors and local browser-persisted default profile/quality preferences; CI run 47437499344 passed 32 tests.

## 2026-12-05 — Video backgrounds, crossfades and timeline controls
- Storyboard media picker supports uploaded videos as scene backgrounds with a per-scene timestamp.
- FFmpeg extracts a verified frame locally; previews and final renders use the same extracted frame.
- Portable project ZIP preserves referenced video assets and timestamps.
- Added real FFmpeg crossfade transitions between scenes while preserving hard cuts and legacy fade project values.
- Added draggable and keyboard-operable timeline reordering connected to the persistent scene reorder API.
- Added integration tests for video upload/preview/project roundtrip/final MP4 and crossfade timing.

## Autonomous implementation — local production foundation
- Added SQLite persistence for projects/jobs and interrupted-job recovery.
- Added Arabic dashboard, project CRUD, script editor, content brief, research notes and source references.
- Added interactive storyboard, duration-weighted timeline, scene previews and editable subtitles.
- Added media upload, content validation, preview, attribution and atomic replacement.
- Added deterministic Arabic scripts, descriptions, hashtags and factual-reference warnings.
- Added Arabic font discovery, shaping and wrapping.
- Added original Pillow scene artwork, camera movement and burned-in subtitle panels.
- Added FFmpeg H.264 MP4 profiles for 9:16, 16:9 and 1:1 with quality presets.
- Added SRT generation and ffprobe quality reports.
- Added user narration/music upload, synchronization, trimming, fades, ducking, normalization and AAC verification.
- Added persistent render progress, cooperative cancellation and retry.
- Added offline system health checks and Termux start/test scripts.
- Added standalone render CLI and manual GitHub Actions artifact workflow.
- Added automated persistence, API, media, subtitle, rendering, audio, CLI and health tests.

## Remaining limitations
Human Android subtitle/browser review, parallax, SVG authoring, advanced kinetic typography, subtitle font-family/shadow controls, device-level resource/restart testing, public authentication and broader storage retention remain incomplete. Local eSpeak NG synthesis is available only when the optional binary and Arabic voice are installed.
