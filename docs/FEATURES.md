# Feature Implementation Status

Statuses are evidence-based: IMPLEMENTED means code exists; TESTED requires a passing CI/runtime record; PARTIAL means usable but incomplete; BLOCKED means dependency or environment prevents delivery.

| Feature | Status | Evidence / limitation |
|---|---|---|
| Arabic RTL responsive dashboard | IMPLEMENTED | Flask UI, mobile viewport, RTL |
| Content brief, research notes and source references | IMPLEMENTED | User-supplied editable material |
| Deterministic Arabic content generation | IMPLEMENTED | Style-specific hooks, scripts, scene roles, descriptions and hashtags; not LLM inference |
| Factual content quality warning | IMPLEMENTED | News/facts projects without references receive a warning |
| Project persistence / CRUD / duplication | IMPLEMENTED | SQLite store and API |
| Script editor and storyboard | IMPLEMENTED | Script panel, scene add/edit/reorder/duplicate/delete |
| Scene timeline and preview | IMPLEMENTED | Duration-weighted scene bar and real Pillow-generated JPEG preview |
| Media library and image scene backgrounds | IMPLEMENTED | Verified upload, preview, attribution, replacement and image-to-scene assignment |
| Portable project ZIP export/import | TESTED | Project and referenced image roundtrip in tests/test_api.py; unrelated library assets excluded |
| Original graphic scenes and camera motion | IMPLEMENTED | Pillow illustrations; zoom, pan-left, pan-right, static |
| Vertical / landscape / square exports | IMPLEMENTED | 1080x1920, 1920x1080 and 1080x1080 |
| Draft / standard / high encoding | IMPLEMENTED | Configurable FFmpeg preset and CRF |
| MP4 quality assurance | IMPLEMENTED | ffprobe stream, dimensions, codec and duration |
| SRT and burned-in subtitles | IMPLEMENTED | Editable scene text, Arabic shaping, background panel and upper/middle/lower positions; human visual review pending |
| Local TTS discovery | PARTIAL | Detects binaries and Arabic voices; no bundled synthesis |
| Manual narration/music production | IMPLEMENTED | Sync, trim, volume, fades, ducking, normalization and AAC verification |
| Persistent jobs / progress / cancellation / retry | IMPLEMENTED | SQLite and cooperative scene-boundary cancellation |
| Standalone render CLI and Actions artifact | IMPLEMENTED | Complete MP4/script/SRT/quality package |
| System health / Termux scripts | IMPLEMENTED | Offline module/binary/disk/RAM checks, health endpoint, start/test scripts |
| Public hosting / authentication | BLOCKED | Localhost-only single-user app |

Do not upgrade a status to TESTED until the latest GitHub Actions run passes and evidence is recorded in docs/evidence/.
