# COMPLETE FEATURE REGISTRY

Every item must be tracked and verified.

## A. Application
- Arabic RTL.
- Responsive mobile interface.
- Dashboard.
- Navigation.
- Settings.
- Project history.
- Error notifications.
- First-run guidance.

## B. Content
- Documentary.
- Storytelling.
- Education.
- Advertising.
- News explainers.
- Facts.
- Motivation.
- Social shorts.
- Script generation.
- Script editing.
- Hooks.
- Titles.
- Descriptions.
- Hashtags.

## C. Storyboard
- Scene planning.
- Scene editing.
- Scene ordering.
- Scene duplication.
- Scene deletion.
- Duration.
- Narration.
- Visual description.
- Transitions.
- Camera movement.

## D. Media
- Image upload.
- Video upload.
- Audio upload.
- Asset library.
- Asset preview.
- Licensing metadata.
- Attribution.
- Media replacement.

## E. Visual production
- Graphic generation.
- SVG scenes.
- Layered compositions.
- Animated text.
- Camera zoom.
- Pan.
- Parallax.
- Crossfade.
- Fade.
- Cinematic overlays.
- Opening sequences.
- Ending sequences.
- Lower thirds.
- Templates.

## F. Audio
- Local TTS discovery.
- Arabic voice discovery.
- Narration.
- Manual recordings.
- Audio trimming.
- Mixing.
- Background music.
- Volume.
- Ducking.
- Normalization.
- Synchronization.

## G. Subtitles
- SRT.
- Arabic shaping.
- RTL.
- Fonts.
- Styling.
- Timing.
- Burn-in.
- Preview.

## H. Export
- 9:16.
- 16:9.
- 1:1.
- H.264.
- MP4.
- Quality profiles.
- Compression.
- ffprobe.
- Audio verification.

## I. Infrastructure
- SQLite.
- Persistent projects.
- Persistent jobs.
- Progress.
- Cancellation.
- Retry.
- Recovery.
- Logging.
- Resource monitoring.

## J. Delivery
- Video download.
- Subtitle download.
- Script download.
- Project export.
- Social captions.
- Hashtags.
- Metadata.

## K. Quality
- Automated tests.
- Rendering tests.
- Arabic rendering tests.
- Security tests.
- CI.
- Documentation.
- Release verification.

Every item must have an implementation status and test reference.


## Current implementation and evidence map

| Registry area | Current status | Automated evidence |
|---|---|---|
| Arabic RTL dashboard and project workflow | IMPLEMENTED | tests/test_api.py |
| Content templates and script metadata | IMPLEMENTED (deterministic only) | tests/test_foundation.py |
| Storyboard create/edit/reorder/duplicate/delete | IMPLEMENTED | tests/test_api.py |
| Image/video/audio upload and attribution metadata | PARTIAL (validated upload; full replacement workflow pending) | tests/test_api.py |
| Original Pillow scenes and camera motion | IMPLEMENTED | tests/test_foundation.py |
| Vertical, landscape and square MP4 profiles | IMPLEMENTED | tests/test_foundation.py |
| SQLite project/job persistence and interrupted-job recovery | IMPLEMENTED | tests/test_foundation.py |
| ffprobe media QA and downloadable quality report | IMPLEMENTED | tests/test_foundation.py |
| SRT timing | IMPLEMENTED | tests/test_foundation.py |
| Arabic glyph shaping and font fallback | IMPLEMENTED (visual regression still pending) | render integration; device visual review pending |
| Local audio discovery and supplied-track mixing | IMPLEMENTED (no TTS claim) | tests/test_audio.py |
| Burned-in subtitles, verified Arabic TTS, cancellation/retry | PLANNED / PARTIAL | Not yet covered |
| Public multi-user hosting and authentication | BLOCKED | Localhost-only single-user scope |

Statuses above describe implementation presence, not a release certification. A feature is TESTED only after the latest GitHub Actions run passes and its evidence is recorded in docs/evidence/.
