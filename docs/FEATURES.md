# Feature Implementation Status

Statuses are evidence-based: IMPLEMENTED means code exists; TESTED requires a passing CI/runtime record; PARTIAL means usable but incomplete; BLOCKED means dependency or environment prevents delivery.

| Feature | Status | Evidence / limitation |
|---|---|---|
| Arabic RTL responsive dashboard | IMPLEMENTED | Flask UI, mobile viewport, RTL |
| Deterministic Arabic content generation | IMPLEMENTED | Style-specific hooks, script, scene roles, description and hashtags; not LLM inference |
| Project persistence / CRUD / duplication | IMPLEMENTED | SQLite store and API |
| Script editor | IMPLEMENTED | Editable full-script panel |
| Storyboard editor | IMPLEMENTED | Add/edit/reorder/duplicate/delete scenes and durations |
| Media uploads / preview / attribution / replacement | IMPLEMENTED | Image/video/audio verification, library and atomic replacement |
| Original graphic scenes | IMPLEMENTED | Pillow illustrations, not photorealistic footage |
| Camera movement and fades | IMPLEMENTED | Per-scene zoom, pan-left, pan-right, static and fades |
| Vertical / landscape / square exports | IMPLEMENTED | 1080x1920, 1920x1080 and 1080x1080 |
| Draft / standard / high encoding | IMPLEMENTED | Configurable FFmpeg preset and CRF |
| MP4 quality assurance | IMPLEMENTED | ffprobe checks stream, dimensions, codec and duration |
| SRT subtitles | IMPLEMENTED | UTF-8 scene-timed SRT |
| Arabic shaping and font fallback | IMPLEMENTED | arabic-reshaper, python-bidi and font discovery; device visual review pending |
| Burned-in subtitles | BLOCKED | Arabic visual regression for libass burn-in not yet verified |
| Local TTS discovery | PARTIAL | Detects local binaries and exposed Arabic voices; no bundled synthesis |
| Manual narration / music mixing | IMPLEMENTED | UI upload, volume controls, FFmpeg AAC mix and audio-stream verification |
| Audio trim / fades / ducking / normalization | PARTIAL | Not yet implemented |
| Persistent jobs / progress / cancellation / retry | IMPLEMENTED | SQLite and cooperative scene-boundary cancellation |
| Download history | PARTIAL | Completed job links; separate history page pending |
| Public hosting / authentication | BLOCKED | Localhost-only single-user app |
| GitHub CI | IMPLEMENTED | Unit and real FFmpeg render/audio integration tests |

Do not upgrade a status to TESTED until the latest GitHub Actions run passes and evidence is recorded in docs/evidence/.
