# Development Roadmap

## Implemented foundation
- [x] SQLite persistence for projects and render jobs.
- [x] Project create/edit/duplicate/delete API and UI.
- [x] Interactive storyboard scene add/edit/reorder/duplicate/delete.
- [x] Interrupted-job recovery.
- [x] Render progress, cooperative cancellation and retry.
- [x] Media uploads, validated previews, attribution metadata and replacement.
- [x] Deterministic Arabic content templates with varied scene roles.
- [x] Arabic font discovery, glyph shaping and text wrapping.
- [x] Vertical, landscape and square render profiles.
- [x] Draft, standard and high encoding profiles.
- [x] SRT generation and ffprobe quality report.
- [x] Local audio discovery and manual narration/music mixing.
- [x] CI with real MP4, profile and audio integration tests.

## Remaining product work
- [ ] Burn-in subtitles with verified Arabic shaping and visual regression screenshots.
- [ ] Local Arabic TTS synthesis only if a redistributable voice can be verified on Termux/Linux.
- [ ] Audio trim, fades, normalization and ducking controls.
- [ ] Scene-specific transitions, layered motion graphics and animated lower thirds.
- [ ] Download history and project export/import package.
- [ ] Preview render, resource monitoring and storage cleanup controls.
- [ ] More robust queue worker process and cancellation during an active FFmpeg encode.
- [ ] End-to-end restart test with a running app and browser.
- [ ] Android/Termux device verification.
- [ ] Authentication if exposing beyond localhost.

Photorealistic hosted AI generation and cloud rendering remain outside the zero-external-API scope.
