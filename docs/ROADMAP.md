# Development Roadmap

## Implemented foundation
- [x] SQLite projects and persistent render jobs.
- [x] Project CRUD, content brief/research notes, script editor and interactive storyboard.
- [x] Scene add/edit/reorder/duplicate/delete, duration-weighted timeline and real previews.
- [x] Media upload, verification, preview, attribution and replacement.
- [x] Assign uploaded images as scene backgrounds.
- [x] Portable project ZIP export/import with referenced image assets.
- [x] Deterministic Arabic content templates and social metadata.
- [x] Arabic font discovery, glyph shaping and text wrapping.
- [x] Per-scene zoom, pan-left, pan-right and static camera movement.
- [x] Vertical, landscape and square MP4 profiles with quality presets.
- [x] Editable SRT and burned-in Arabic scene subtitle layer with position controls.
- [x] User narration/music upload, synchronization, trimming, fades, ducking and normalization.
- [x] Persistent render progress, cooperative cancellation and retry.
- [x] Standalone render CLI and manual GitHub Actions artifact workflow.
- [x] Offline system health checks and Termux start/test scripts.
- [x] CI with actual MP4, subtitle pixel-difference, aspect-ratio, audio and CLI package tests.

## Remaining product work
- [ ] Human visual QA of Arabic subtitle readability across Android fonts and screen sizes.
- [ ] Local Arabic TTS synthesis only if a redistributable voice can be verified on Termux/Linux.
- [ ] Video frame attachment and timeline drag-and-drop.
- [ ] Advanced transitions, animated lower thirds and layered motion graphics.
- [ ] Include all media-library assets in portable project export.
- [ ] Download history, preview/resource management and storage cleanup controls.
- [ ] Hard cancellation during an active FFmpeg encode.
- [ ] End-to-end restart test with a running app and browser.
- [ ] Android/Termux device verification.
- [ ] Authentication if exposing beyond localhost.

Photorealistic hosted AI generation and cloud rendering remain outside the zero-external-API scope.
