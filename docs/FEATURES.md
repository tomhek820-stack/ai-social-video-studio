# Feature Implementation Status

Statuses are evidence-based: IMPLEMENTED means code exists; TESTED requires a passing CI/runtime record; PARTIAL means usable but incomplete; BLOCKED means dependency or environment prevents delivery.

| Feature | Status | Evidence / limitation |
|---|---|---|
| Arabic RTL responsive dashboard | IMPLEMENTED | Flask UI, mobile viewport, RTL |
| Local deterministic content generation | IMPLEMENTED | Distinct Arabic scene roles, hooks, script, description, hashtags; not LLM inference |
| Project persistence / CRUD / duplication | IMPLEMENTED | SQLite store and API |
| Storyboard editor | IMPLEMENTED | UI/API add, edit, reorder, duplicate and delete scenes |
| Media uploads and inventory | IMPLEMENTED | Image/video/audio validation, preview, metadata and attribution |
| Media replacement | IMPLEMENTED | Atomic replacement after signature and content verification |
| Original graphic scenes | IMPLEMENTED | Pillow-generated illustrations, not photorealistic footage |
| Camera movement and fades | IMPLEMENTED | FFmpeg zoompan and fades |
| Vertical / landscape / square exports | IMPLEMENTED | 1080x1920, 1920x1080 and 1080x1080 |
| Draft / standard / high encoding | IMPLEMENTED | Configurable FFmpeg preset and CRF |
| MP4 QA | IMPLEMENTED | ffprobe checks stream, dimensions, codec and duration |
| SRT subtitles | IMPLEMENTED | UTF-8 scene-timed SRT |
| Arabic shaping and font fallback | IMPLEMENTED | arabic-reshaper, python-bidi and font discovery; visual device review pending |
| Burned-in subtitles | BLOCKED | No verified Arabic visual regression for libass burn-in yet |
| Local TTS discovery | PARTIAL | Detects binaries and exposed Arabic voices; no bundled TTS synthesis |
| Manual narration / music mixing | IMPLEMENTED | UI upload, FFmpeg AAC mix, volume controls and stream verification |
| Audio trim / fades / ducking / normalization | PARTIAL | Not yet implemented in editor |
| Persistent render jobs | IMPLEMENTED | SQLite status, progress, errors and interrupted-job recovery |
| Cancellation and retry | IMPLEMENTED | Cooperative cancellation at scene boundaries and retry endpoint |
| Download history | PARTIAL | Completed job artifact links exist; separate history page pending |
| Public multi-user hosting / authentication | BLOCKED | Localhost-only single-user application |
| GitHub CI | IMPLEMENTED | Unit tests and real FFmpeg render/audio integration tests |

Do not upgrade a status to TESTED until the latest GitHub Actions run passes and evidence is recorded in docs/evidence/.
