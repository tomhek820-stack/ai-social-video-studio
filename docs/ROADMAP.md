# Development Roadmap

## Implemented foundation
- [x] SQLite projects and persistent render jobs.
- [x] Project CRUD, content brief/research notes, script editor and interactive storyboard.
- [x] Scene add/edit/reorder/duplicate/delete, duration timeline and real previews.
- [x] Media upload, verification, preview, attribution and replacement.
- [x] Assign uploaded images as scene backgrounds.
- [x] Extract a frame from an uploaded video at a selected timestamp for scene preview/render (implementation added; CI pending).
- [x] Portable project ZIP export/import with referenced image assets; video roundtrip test added (CI pending).
- [x] Deterministic Arabic content templates and social metadata.
- [x] Arabic font discovery, shaping and text wrapping.
- [x] Per-scene zoom, pan-left, pan-right and static camera movement.
- [x] Vertical, landscape and square MP4 profiles with quality presets.
- [x] Editable SRT and burned-in Arabic subtitle layer with position controls.
- [x] User narration/music upload, synchronization, trimming, fades, ducking and normalization.
- [x] Persistent render progress, cooperative cancellation and retry.
- [x] Standalone render CLI and manual GitHub Actions artifact workflow.
- [x] Offline system health checks and Termux start/test scripts.

## Remaining product work
- [ ] Crossfade transitions between adjacent scenes.
- [ ] Kinetic typography, animated lower thirds, layered motion graphics and parallax.
- [ ] Drag-and-drop timeline editing.
- [ ] Local Arabic TTS synthesis only if a redistributable voice is verified on Termux/Linux.
- [ ] Include all unrelated media-library assets in portable project export.
- [ ] Download history, preview/resource management and safe storage cleanup.
- [ ] Hard cancellation during an active FFmpeg encode.
- [ ] Structured rotating logs and end-to-end process restart test.
- [ ] Android/Termux device verification and human Arabic subtitle visual QA.
- [ ] Authentication if exposing beyond localhost.

Photorealistic hosted AI generation and cloud rendering remain outside the zero-external-API scope.
