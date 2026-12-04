# COMPLETE FEATURE REGISTRY

Every original mission item is retained below and assigned an evidence-based status. Statuses describe this branch, not a release certification.

## A. Application
- [TESTED] Arabic RTL — tests/test_api.py (dashboard HTML smoke).
- [IMPLEMENTED] Responsive mobile interface — viewport meta and responsive layout; Android device review pending.
- [TESTED] Dashboard — tests/test_api.py.
- [PARTIAL] Navigation — single-page section layout; no dedicated navigation system.
- [PARTIAL] Settings — export and scene controls exist; global settings page is not implemented.
- [PARTIAL] Project history — saved project list exists; completed-job history page is pending.
- [IMPLEMENTED] Error notifications — API errors surfaced in the UI and job state.
- [PARTIAL] First-run guidance — installation/user guide exists; in-app onboarding is not implemented.

## B. Content
- [IMPLEMENTED] Documentary — deterministic local style template.
- [IMPLEMENTED] Storytelling — deterministic local style template.
- [IMPLEMENTED] Education — deterministic local style template.
- [IMPLEMENTED] Advertising — deterministic local style template.
- [IMPLEMENTED] News explainers — deterministic template; factual claims need user references.
- [IMPLEMENTED] Facts — deterministic template; quality warning when references are absent.
- [IMPLEMENTED] Motivation — deterministic local style template.
- [IMPLEMENTED] Social shorts — duration and vertical export profiles support short-form output.
- [TESTED] Script generation — tests/test_foundation.py.
- [TESTED] Script editing — tests/test_api.py and script editor UI.
- [IMPLEMENTED] Hooks — generated from local style templates.
- [IMPLEMENTED] Titles — generated project title and scene captions.
- [IMPLEMENTED] Descriptions — generated content description.
- [IMPLEMENTED] Hashtags — generated local hashtag list.

## C. Storyboard
- [TESTED] Scene planning — tests/test_foundation.py.
- [TESTED] Scene editing — tests/test_api.py.
- [TESTED] Scene ordering — tests/test_api.py.
- [TESTED] Scene duplication — tests/test_api.py.
- [TESTED] Scene deletion — tests/test_api.py.
- [TESTED] Duration — API/editor and SRT timing tests.
- [TESTED] Narration — scene script and audio pipeline tests.
- [TESTED] Visual description — storyboard API and scene renderer tests.
- [PARTIAL] Transitions — fade in/out supported; crossfade transitions between scenes are not implemented.
- [TESTED] Camera movement — slow zoom, pan-left, pan-right and static are covered by render integration tests.

## D. Media
- [TESTED] Image upload — tests/test_api.py.
- [IMPLEMENTED] Video upload — signature and ffprobe content verification; dedicated valid-video upload test pending.
- [IMPLEMENTED] Audio upload — verified by audio mix API and ffprobe tests.
- [TESTED] Asset library — tests/test_api.py.
- [TESTED] Asset preview — media preview UI/API.
- [TESTED] Licensing metadata — tests/test_api.py.
- [TESTED] Attribution — sidecar metadata and replacement tests.
- [TESTED] Media replacement — tests/test_api.py.
- [TESTED] Image-to-scene attachment — uploaded image background assignment is covered by tests/test_api.py; video frame attachment is pending.

## E. Visual production
- [TESTED] Graphic generation — real Pillow/FFmpeg render integration.
- [NOT IMPLEMENTED] SVG scenes — current renderer uses Pillow, not SVG.
- [PARTIAL] Layered compositions — original graphic layers and subtitle overlays; advanced compositing is pending.
- [NOT IMPLEMENTED] Animated text — scene text is static; no kinetic typography engine.
- [TESTED] Camera zoom — render integration.
- [TESTED] Pan — render integration.
- [NOT IMPLEMENTED] Parallax — no multi-plane depth animation.
- [NOT IMPLEMENTED] Crossfade — scene transitions are not crossfaded.
- [TESTED] Fade — scene fade-in/fade-out.
- [PARTIAL] Cinematic overlays — graphic/subtitle overlays exist; advanced effects are pending.
- [IMPLEMENTED] Opening sequences — opening scene role and title treatment.
- [IMPLEMENTED] Ending sequences — ending scene role and closing treatment.
- [NOT IMPLEMENTED] Lower thirds — dedicated lower-third animation is pending.
- [IMPLEMENTED] Templates — deterministic content style templates.

## F. Audio
- [TESTED] Local TTS discovery — tests/test_audio.py.
- [PARTIAL] Arabic voice discovery — local binary/voice discovery only; no synthesis engine bundled.
- [TESTED] Narration — uploaded narration and AAC output tests.
- [TESTED] Manual recordings — upload and audio mixing workflow.
- [TESTED] Audio trimming — tests/test_audio.py.
- [TESTED] Mixing — tests/test_audio.py and tests/test_api.py.
- [TESTED] Background music — integration test with second audio stream.
- [TESTED] Volume — integration test.
- [TESTED] Ducking — sidechain-compression integration test.
- [TESTED] Normalization — loudnorm integration test.
- [TESTED] Synchronization — narration offset integration test.

## G. Subtitles
- [TESTED] SRT — tests/test_foundation.py.
- [IMPLEMENTED] Arabic shaping — arabic-reshaper/python-bidi path; device review pending.
- [IMPLEMENTED] RTL — renderer uses RTL text shaping and alignment.
- [IMPLEMENTED] Fonts — Noto discovery and STUDIO_FONT override.
- [PARTIAL] Styling — dark panel and upper/middle/lower placement; font/style controls are limited.
- [TESTED] Timing — scene duration and numeric-string tests.
- [TESTED] Burn-in — actual Pillow subtitle layer and pixel-difference test; human visual review pending.
- [TESTED] Preview — scene preview endpoint renders the same subtitle layer.

## H. Export
- [TESTED] 9:16 — render integration.
- [TESTED] 16:9 — render integration.
- [TESTED] 1:1 — render integration.
- [TESTED] H.264 — ffprobe codec assertions.
- [TESTED] MP4 — real FFmpeg output tests.
- [IMPLEMENTED] Quality profiles — draft/standard/high FFmpeg settings; full profile matrix test pending.
- [IMPLEMENTED] Compression — CRF/preset selection.
- [TESTED] ffprobe — real output validation tests.
- [TESTED] Audio verification — AAC stream inspection.

## I. Infrastructure
- [TESTED] SQLite — tests/test_foundation.py.
- [TESTED] Persistent projects — store reopen test.
- [TESTED] Persistent jobs — store and recovery tests.
- [TESTED] Progress — job progress persistence test.
- [TESTED] Cancellation — cooperative scene-boundary cancellation tests; cannot interrupt an active FFmpeg encode.
- [TESTED] Retry — tests/test_api.py.
- [TESTED] Recovery — interrupted-job recovery test.
- [PARTIAL] Logging — job errors are persisted; structured rotating log files are not implemented.
- [TESTED] Resource monitoring — health endpoint and offline system-check tests.

## J. Delivery
- [IMPLEMENTED] Video download — completed-job download route and UI link; successful browser download test pending.
- [IMPLEMENTED] Subtitle download — SRT artifact link.
- [IMPLEMENTED] Script download — JSON artifact link.
- [TESTED] Project export — ZIP export/import including referenced image backgrounds is covered by tests/test_api.py; unrelated media-library assets are excluded.
- [IMPLEMENTED] Social captions — project description and script output.
- [IMPLEMENTED] Hashtags — deterministic metadata.
- [IMPLEMENTED] Metadata — project script, description, references and quality report.

## K. Quality
- [TESTED] Automated tests — current green baseline run 47433386847, 25 tests.
- [TESTED] Rendering tests — actual FFmpeg exports and ffprobe checks.
- [PARTIAL] Arabic rendering tests — pixel-difference test passes; human Android readability review pending.
- [TESTED] Security tests — upload spoof rejection and download allowlist test.
- [TESTED] CI — GitHub Actions compile and integration workflow.
- [IMPLEMENTED] Documentation — install, API, user guide, configuration, troubleshooting, architecture, engine, policies, roadmap and evidence.
- [PARTIAL] Release verification — internal Alpha evidence exists; Beta/RC/Stable criteria are not met.

## Evidence and handoff
- Last green code baseline: commit 0ebeb69b60ff346d735fb208b9d97c343c0e5096.
- GitHub Actions run: 47433386847 — 25 tests passed.
- Exact remaining work: docs/evidence/PROGRESS.md.
- Release blockers: docs/evidence/QUALITY_GATES.md and docs/evidence/RELEASE_REPORT.md.

No feature is marked complete solely because a UI control or API route exists. Items marked PARTIAL or NOT IMPLEMENTED remain open.
