# Development Roadmap

## Implemented foundation
- [x] SQLite projects and persistent render jobs.
- [x] Project CRUD, content brief/research notes, script editor and storyboard.
- [x] Scene add/edit/reorder/duplicate/delete, duration-weighted timeline and real previews.
- [x] Media upload, verification, preview, attribution and replacement.
- [x] Deterministic Arabic content templates and social metadata.
- [x] Arabic font discovery, glyph shaping and text wrapping.
- [x] Per-scene zoom, pan-left, pan-right and static camera movement.
- [x] Vertical, landscape and square MP4 profiles with quality presets.
- [x] Editable SRT generation and ffprobe quality report.
- [x] User narration/music upload, synchronization, trimming, fades, ducking and normalization.
- [x] Persistent render progress, cooperative cancellation and retry.
- [x] Standalone render CLI and manual GitHub Actions artifact workflow.
- [x] CI with actual MP4, aspect-ratio, audio and CLI package tests.

## Remaining product work
- [ ] Burn-in subtitles with verified Arabic visual regression screenshots and style settings.
- [ ] Local Arabic TTS synthesis only if a redistributable voice can be verified on Termux/Linux.
- [ ] Media-to-scene attachment and timeline drag-and-drop.
- [ ] Advanced transitions, animated lower thirds and layered motion graphics.
- [ ] Download history and project export/import package.
- [ ] Preview rendering, resource monitoring and storage cleanup controls.
- [ ] Hard cancellation during an active FFmpeg encode.
- [ ] End-to-end restart test with a running app and browser.
- [ ] Android/Termux device verification.
- [ ] Authentication if exposing beyond localhost.

Photorealistic hosted AI generation and cloud rendering remain outside the zero-external-API scope.
