# Development Roadmap

## Implemented foundation
- [x] SQLite projects and persistent render jobs.
- [x] Project create/edit/duplicate/delete and script editor.
- [x] Storyboard scene add/edit/reorder/duplicate/delete and duration controls.
- [x] Media uploads, verified previews, attribution and replacement.
- [x] Deterministic Arabic content templates with complete scene roles and social metadata.
- [x] Arabic font discovery, glyph shaping and text wrapping.
- [x] Per-scene zoom, pan-left, pan-right and static camera movement.
- [x] Vertical, landscape and square MP4 profiles and quality presets.
- [x] SRT generation and ffprobe quality report.
- [x] User narration/music mixing with AAC stream verification.
- [x] Persistent progress, cooperative cancellation and retry.
- [x] CI with real MP4 profile and audio integration tests.

## Remaining product work
- [ ] Burn-in subtitles with verified Arabic visual regression screenshots.
- [ ] Local Arabic TTS synthesis only if a redistributable voice can be verified on Termux/Linux.
- [ ] Audio trim, fades, normalization and ducking.
- [ ] Crossfade transitions, animated lower thirds and advanced layered motion graphics.
- [ ] Download history and project export/import package.
- [ ] Preview rendering, resource monitoring and storage cleanup controls.
- [ ] Hard cancellation during an active FFmpeg encode.
- [ ] End-to-end restart test with a running app and browser.
- [ ] Android/Termux device verification.
- [ ] Authentication if exposing beyond localhost.

Photorealistic hosted AI generation and cloud rendering remain outside the zero-external-API scope.
