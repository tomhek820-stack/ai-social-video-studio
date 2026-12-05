# Development Roadmap

## Implemented foundation
- [x] SQLite projects and persistent render jobs.
- [x] Project CRUD, content brief/research notes, script editor and interactive storyboard.
- [x] Scene add/edit/reorder/duplicate/delete, duration timeline and real previews.
- [x] Save edits and rerender the same project; integration test renders a real MP4 and verifies duplicate-job protection.
- [x] Persistent production history and download center with verified artifact availability.
- [x] Audio mixer reopening and active-job resume/cancel from persistent history cards; CI run 47439858635 passed 37 tests.
- [x] Responsive Arabic navigation and local persistent default export preferences.
- [x] Timeline drag/drop and keyboard reorder controls connected to the scene reorder API; persisted browser interactions passed in mobile-viewport Chromium run 47520367809 (Android touch QA pending).
- [x] Media upload, verification, preview, attribution and replacement.
- [x] Assign uploaded images as scene backgrounds.
- [x] Extract a frame from an uploaded video at a selected timestamp for scene preview and final render.
- [x] Portable project ZIP export/import with referenced image and video assets.
- [x] Deterministic Arabic content templates and social metadata.
- [x] Arabic font discovery, shaping, text wrapping and per-scene local font-family selection with automatic fallback; preview rendering and local font inventory tests passed (CI run 47518750768).
- [x] Per-scene zoom, pan-left, pan-right, static and SVG-backed parallax camera movement.
- [x] Per-scene cut/crossfade transitions rendered by FFmpeg xfade.
- [x] Independent animated title/lower-third overlay with slide-up, slide-right, fade, static, pop-in and Arabic right-to-left typewriter modes; real FFmpeg frame-motion and ffprobe tests passed (run 47519313831).
- [x] Safe per-scene SVG vector overlays with primitive shapes, input validation, preview and actual MP4 frame verification.
- [x] Vertical, landscape and square MP4 profiles with quality presets.
- [x] Real MP4 verification for draft, standard and high encoding presets.
- [x] Editable SRT and burned-in Arabic subtitle layer with position controls.
- [x] User narration/music upload, synchronization, trimming, fades, ducking and normalization.
- [x] Persistent render progress, active FFmpeg process cancellation, retry and restart recovery.
- [x] Standalone render CLI and manual GitHub Actions artifact workflow.
- [x] Offline system health checks and Termux start/test scripts.

## Remaining product work
- [ ] Human Android verification of Arabic subtitle shaping/readability/safe areas and device-level interaction; browser automation is being added for drag/drop, settings persistence, font selection and ZIP downloads.
- [ ] Further advanced kinetic typography presets and richer layered motion graphics beyond the tested slide-up, slide-right, fade, pop-in and RTL typewriter modes.
- [x] SVG-backed two-layer parallax with independent foreground motion, tested in a real MP4 by comparing extracted frame bounding boxes.
- [x] Optional local Arabic WAV synthesis through an installed eSpeak NG Arabic voice; no network/API dependency, with manual recording fallback.
- [ ] Dedicated first-run onboarding and global preferences sync across devices (current settings remain browser-local).
- [x] Optional complete media-library inclusion in portable project ZIP export, including unreferenced assets and sidecar metadata; import roundtrip tested with 100-entry/250MB bounds.
- [ ] Download retention policies, preview/resource management and broader storage cleanup beyond generated intermediates.
- [x] Hard cancellation during an active FFmpeg encode; subprocess termination test passed.
- [x] Bounded local rotating logs and non-destructive temporary output cleanup with automated preservation tests.
- [x] Complete end-to-end process restart test using independent Python processes; project and uploaded media survive, active job becomes an explicit recovery error.
- [ ] Android/Termux device performance validation.
- [ ] Authentication if exposing beyond localhost.

Photorealistic hosted AI generation and cloud rendering remain outside the zero-external-API scope.
