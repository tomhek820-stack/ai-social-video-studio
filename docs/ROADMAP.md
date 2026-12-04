# Development Roadmap

## Completed implementation stages (verification tracked separately)
- [x] SQLite persistence for projects and jobs.
- [x] CRUD, duplicate and autosave-on-edit API routes.
- [x] Interrupted-job recovery with honest error state.
- [x] Local project validation and ffprobe media inspection.
- [x] Real FFmpeg integration test.
- [x] Image/video/audio upload endpoint with size/type restrictions and license metadata.
- [x] Vertical, landscape and square renderer profiles.
- [x] Draft, standard and high encoding presets.
- [x] Local audio engine and Arabic voice discovery.
- [x] CI workflow running unit and real-render tests.

## Next engineering stages
- [ ] Dedicated storyboard editor: reorder, duplicate/delete scenes, durations, transitions and media association.
- [ ] Asset library with previews, replace, delete confirmation and attribution display.
- [ ] Burn-in subtitles with verified Arabic shaping and visual regression test.
- [ ] Narration workflow: upload, trim, synchronization, volume, fades and optional music ducking.
- [ ] Verify local Arabic TTS binaries and voice licenses on supported Termux/Linux targets; otherwise retain manual narration.
- [ ] Render cancellation, retry and accurate live progress.
- [ ] Preview rendering and resource-aware encoding / storage monitoring.
- [ ] End-to-end restart and download tests.
- [ ] Authentication if exposing beyond localhost.
- [ ] Termux device verification and reproducible release package.

Photorealistic AI generation and hosted/cloud rendering remain outside the zero-external-API scope unless a verified local open-source solution is supplied.
