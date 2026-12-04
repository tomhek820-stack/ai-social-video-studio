# COMPLETE FEATURE REGISTRY

Every original mission item is retained below and assigned an evidence-based status. TESTED requires passing CI/runtime evidence.

## A. Application
- [TESTED] Arabic RTL — tests/test_api.py.
- [IMPLEMENTED] Responsive mobile interface — responsive CSS and viewport; Android device review pending.
- [TESTED] Dashboard — tests/test_api.py.
- [PARTIAL] Navigation — single-page section layout; dedicated navigation system pending.
- [PARTIAL] Settings — export and scene controls exist; global settings page pending.
- [PARTIAL] Project history — saved project list exists; completed-job history page pending.
- [TESTED] Error notifications — API errors and job errors surfaced in UI.
- [PARTIAL] First-run guidance — installation/user guide exists; in-app onboarding pending.

## B. Content
- [TESTED] Documentary, storytelling, education, advertising, news explainers, facts, motivation and short-form export templates.
- [TESTED] Script generation/editing, hooks, titles, descriptions and hashtags — tests/test_foundation.py and tests/test_api.py.
- [TESTED] Research notes and source references persist; factual content without sources warns users.

## C. Storyboard
- [TESTED] Scene planning, editing, ordering, duplication, deletion, duration, narration and visual descriptions.
- [PARTIAL] Transitions — fade in/out supported; scene-to-scene crossfade not yet implemented.
- [TESTED] Camera movement — slow zoom, pan-left, pan-right and static.
- [TESTED] Image backgrounds — uploaded image assigned to a scene and included in portable project export.
- [IN_PROGRESS] Video backgrounds — uploaded video frame extracted at a selected timestamp for scene preview/render; CI verification pending.

## D. Media
- [TESTED] Image upload, preview, library, license metadata, attribution and replacement.
- [IN_PROGRESS] Video upload/frame attachment — FFmpeg/ffprobe validation and timestamp-based frame extraction; CI verification pending.
- [TESTED] Audio upload and actual audio mix API.
- [TESTED] Portable project ZIP export/import for referenced image assets.
- [IN_PROGRESS] Portable project ZIP export/import for referenced video assets; integration test pending CI.

## E. Visual production
- [TESTED] Pillow graphic scenes and actual FFmpeg rendering.
- [NOT IMPLEMENTED] SVG scene authoring.
- [PARTIAL] Layered compositions and cinematic overlays; advanced compositing pending.
- [NOT IMPLEMENTED] Animated typography, parallax, crossfade transitions and dedicated animated lower thirds.
- [TESTED] Camera zoom/pan and scene fade in/out.
- [IMPLEMENTED] Opening/ending scene roles and title treatments.
- [IMPLEMENTED] Deterministic visual templates.

## F. Audio
- [TESTED] Local TTS engine discovery; Arabic synthesis not bundled.
- [PARTIAL] Arabic voice discovery only; no verified local Arabic voice synthesis.
- [TESTED] Manual narration, audio trimming, mixing, background music, volume, ducking, normalization and synchronization.

## G. Subtitles
- [TESTED] SRT, timing and burned-in subtitle pixel-difference.
- [IMPLEMENTED] Arabic shaping, RTL and font discovery; human Android visual review pending.
- [PARTIAL] Styling — background and position controls; font, outline and shadow controls remain limited.

## H. Export
- [TESTED] Vertical 9:16, landscape 16:9, square 1:1, H.264 MP4 and ffprobe verification.
- [IMPLEMENTED] Draft/standard/high profiles; full preset matrix pending.
- [TESTED] Audio stream verification for mixed audio output.

## I. Infrastructure
- [TESTED] SQLite projects/jobs, persistence, progress, restart recovery, retry and cooperative cancellation.
- [PARTIAL] Cancellation cannot interrupt an FFmpeg encode already running.
- [PARTIAL] Logging persists job errors; structured rotating log files pending.
- [TESTED] Health endpoint and local resource monitoring.

## J. Delivery
- [TESTED] Project ZIP export/import for referenced media.
- [IMPLEMENTED] MP4, SRT, script JSON and quality report download routes; browser download-history verification pending.
- [PARTIAL] Download history and cleanup controls pending.
- [TESTED] Social descriptions, hashtags and project metadata.

## K. Quality
- [TESTED] Automated tests and actual FFmpeg rendering.
- [IN_PROGRESS] Video background end-to-end integration — real generated source video, frame preview, project roundtrip and MP4 output test added; awaiting CI.
- [PARTIAL] Arabic visual QA on Android pending.
- [TESTED] Upload validation, download allowlist and project ZIP path security.
- [TESTED] GitHub Actions compile and integration workflow.
- [PARTIAL] Release verification — internal Alpha evidence only; Beta/RC/Stable gates remain open.

No feature is complete solely because a UI control or API route exists. All IN_PROGRESS, PARTIAL and NOT IMPLEMENTED items remain open.
