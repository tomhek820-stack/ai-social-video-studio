# COMPLETE FEATURE REGISTRY

Every original mission item is retained below and assigned an evidence-based status. TESTED requires passing CI/runtime evidence.

## A. Application
- [TESTED] Arabic RTL — tests/test_api.py.
- [IMPLEMENTED] Responsive mobile interface — responsive CSS and viewport; Android device review pending.
- [TESTED] Dashboard — tests/test_api.py.
- [IMPLEMENTED] Navigation — responsive Arabic anchor navigation connected to creation, projects, history, settings and media sections; real browser interaction review pending.
- [TESTED] Settings — local browser-persisted default export profile and quality settings; mobile-viewport Chromium reload persistence passed in browser CI run 47520367809. Android device persistence remains unverified.
- [TESTED] Project history/download center — persistent job history, status, timestamps and only existing whitelisted artifact links; CI run 47437346146.
- [TESTED] Resume/cancel active jobs and reopen narration/music mixer from completed history cards after reload; CI run 47439858635 passed 37 tests.
- [TESTED] Error notifications — API errors and job errors surfaced in UI.
- [IMPLEMENTED] First-run guidance — workflow hint and empty-project call to action are wired; browser walkthrough pending.

## B. Content
- [TESTED] Documentary, storytelling, education, advertising, news explainers, facts, motivation and short-form export templates.
- [TESTED] Script generation/editing, hooks, titles, descriptions and hashtags — tests/test_foundation.py and tests/test_api.py.
- [TESTED] Research notes and source references persist; factual content without sources warns users.

## C. Storyboard
- [TESTED] Scene planning, editing, ordering, duplication, deletion, duration, narration and visual descriptions.
- [TESTED] Save edited storyboard and render a new MP4 from the same project; actual MP4, persistence and duplicate-job guard passed in CI run 47439499715.
- [TESTED] Scene-to-scene crossfade — FFmpeg xfade render and duration integration test.
- [TESTED] Camera movement — slow zoom, pan-left, pan-right, static and SVG-backed two-layer parallax.
- [TESTED] Image backgrounds — uploaded image assigned to a scene and included in portable project export.
- [TESTED] Video backgrounds — uploaded video frame extracted at selected timestamp for scene preview and final MP4; project ZIP roundtrip tested.
- [TESTED] Drag-and-drop timeline — browser drag/drop and keyboard reordering persist through the reorder API; mobile-viewport Chromium tests passed in run 47520367809. Android touch-specific verification remains pending.

## D. Media
- [TESTED] Image upload, preview, library, license metadata, attribution and replacement.
- [TESTED] Video upload/frame attachment — FFmpeg/ffprobe validation and timestamp-based extraction.
- [TESTED] Audio upload and actual audio mix API.
- [TESTED] Portable project ZIP export/import for referenced image/video assets and optional full media-library inclusion, including unreferenced assets and metadata; API roundtrip passed in CI run 47517808087 and real browser download/re-upload/restore passed in browser run 47520367809.

## E. Visual production
- [TESTED] Pillow graphic scenes and actual FFmpeg rendering.
- [TESTED] Safe per-scene SVG primitive overlays — editable scene field, bounded viewBox, rect/circle/ellipse/line/polygon/polyline, script/external-resource rejection, preview pixels and real FFmpeg MP4 frame verification; CI run 47443052461.
- [PARTIAL] Layered compositions and cinematic overlays; advanced compositing pending.
- [TESTED] Animated titles and lower thirds — separate transparent Pillow overlay, slide-up, slide-right, fade, static, pop-in and Arabic right-to-left typewriter modes with editable kicker text; real MP4 frame-motion tests passed in CI run 47519313831 (57 tests).
- [TESTED] Two-layer SVG parallax — background slow zoom and independently moving transparent SVG foreground, verified by two extracted MP4 frames and bounding-box displacement in CI run 47444026301.
- [TESTED] Camera zoom/pan, scene fade in/out and crossfade transitions.
- [IMPLEMENTED] Opening/ending scene roles and title treatments.
- [IMPLEMENTED] Deterministic visual templates.

## F. Audio
- [TESTED] Local TTS engine discovery and optional eSpeak NG Arabic WAV synthesis; verified by actual WAV-to-MP4 integration tests.
- [TESTED] Optional local Arabic WAV synthesis with eSpeak NG; actual voice generation, ffprobe validation, media-library storage and final MP4 audio mixing passed CI run 47441738432 (41 tests). Synthetic voice quality is limited; manual recording remains supported.
- [TESTED] Manual narration, audio trimming, mixing, background music, volume, ducking, normalization and synchronization.

## G. Subtitles
- [TESTED] SRT timing and burned-in subtitle rendering; actual preview pixels and final MP4 are covered by FFmpeg integration tests.
- [TESTED] Local Arabic font discovery and per-scene font-family selection — `/api/fonts` exposes only installed local families, the editor saves the selected family, missing/unreadable selections fall back to the local automatic font, preview pixels change when the selected font is present, and browser persistence passed in runs 47518750768 (54 tests) and 47520367809 (4 browser tests).
- [PARTIAL] Arabic shaping/RTL and subtitle styling — per-scene color, font size, background opacity, outline, shadow blur and position are implemented and tested; human Android visual review of shaping, readability and safe areas remains open.

## H. Export
- [TESTED] Vertical 9:16, landscape 16:9, square 1:1, H.264 MP4 and ffprobe verification.
- [TESTED] Draft/standard/high profiles; all three generated verified H.264 MP4 in CI run 47438771448.
- [TESTED] Audio stream verification for mixed audio output.

## I. Infrastructure
- [TESTED] SQLite projects/jobs, persistence, progress, retry and restart recovery; two-process app restart test verifies project and upload preservation and explicit in-flight-job recovery (CI run 47443052461).
- [TESTED] Active FFmpeg cancellation — subprocess termination and timeout handling; test run 47437890475 passed.
- [TESTED] Active encode cancellation terminates a real long-running subprocess; automated test run 47437890475 passed.
- [TESTED] Structured rotating logs — bounded local RotatingFileHandler and failure diagnostics; rotation test passed in CI run 47438427758.
- [TESTED] Health endpoint and local resource monitoring.

## J. Delivery
- [TESTED] Project ZIP export/import for referenced media, including real browser download and re-import roundtrip (browser CI run 47520367809).
- [TESTED] Project ZIP download and re-import execute successfully in Chromium; MP4/SRT/script/quality download execution from production history remains pending browser verification.
- [TESTED] Persistent production history, resumable active jobs, completed-job audio mixer and whitelisted artifact links.
- [PARTIAL] Retention policies, MP4/SRT production-history download execution QA and broader storage management remain pending.
- [TESTED] Social descriptions, hashtags and project metadata.

## K. Quality
- [TESTED] Automated tests and actual FFmpeg rendering.
- [TESTED] Video background integration — generated source MP4, upload, timestamped preview, project roundtrip and final MP4.
- [TESTED] Crossfade integration — actual xfade MP4 and duration verification.
- [TESTED] Animated title integration — actual FFmpeg filter pipeline, pop-in and RTL typewriter frame-motion tests passed in CI run 47517808087.
- [TESTED] Drag/drop and keyboard timeline reordering persist in the mobile-viewport Chromium browser suite; run 47520367809 passed.
- [TESTED] SVG overlay integration and full process-restart recovery test; CI run 47443052461 passed 44 tests.
- [TESTED] Mobile-viewport Chromium browser suite — 4 tests passed in 5.003 seconds in run 47520367809; actual Android device visual/touch QA remains pending.
- [TESTED] Upload validation, download allowlist and project ZIP path security.
- [TESTED] GitHub Actions compile and integration workflow.
- [PARTIAL] Release verification — internal Alpha evidence only; Beta/RC/Stable gates remain open.

No feature is complete solely because a UI control or API route exists. All IMPLEMENTED, IN_PROGRESS, PARTIAL and NOT IMPLEMENTED items still require their remaining acceptance evidence.
