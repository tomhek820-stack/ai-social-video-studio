# Feature Implementation Status

Statuses are evidence-based. IMPLEMENTED means code exists; TESTED requires a passing CI/runtime record; PARTIAL means usable but incomplete; BLOCKED means no viable local path was found.

| Feature | Status | Evidence / limitation |
|---|---|---|
| Arabic RTL dashboard and responsive layout | IMPLEMENTED | Flask UI and mobile viewport; Android device review pending |
| Content brief, research notes and source references | IMPLEMENTED | User-supplied editable material |
| Deterministic Arabic content generation | TESTED | Style templates, scripts, scene roles and social metadata; not LLM inference |
| Factual content quality warning | TESTED | News/facts without references receive warnings |
| Project persistence / CRUD / duplication | TESTED | SQLite and API tests |
| Script editor and storyboard | TESTED | Script editing, scene add/edit/reorder/duplicate/delete |
| Scene timeline and preview | TESTED | Duration-weighted timeline and actual Pillow JPEG preview |
| Media library and image scene backgrounds | TESTED | Upload, preview, attribution, replacement and image assignment |
| Video scene backgrounds | IN_PROGRESS | Video upload already validated; scene frame extraction at a chosen timestamp, preview and render implemented; CI verification pending |
| Portable project ZIP export/import | TESTED | Project and referenced media roundtrip |
| Original graphic scenes and camera movement | TESTED | Pillow illustrations; zoom, pan-left, pan-right and static |
| Vertical / landscape / square MP4 | TESTED | 1080x1920, 1920x1080 and 1080x1080 |
| Draft / standard / high encoding | IMPLEMENTED | Configurable FFmpeg preset and CRF; full profile matrix pending |
| MP4 quality assurance | TESTED | ffprobe stream, dimensions, codec and duration |
| SRT and burned-in subtitles | IMPLEMENTED | Editable Arabic text, shaping, background panel and positions; human visual review pending |
| Local TTS discovery | PARTIAL | Detects local binaries/voices; no bundled synthesis |
| Manual narration/music production | TESTED | Sync, trim, volume, fades, ducking, normalization and AAC verification |
| Persistent jobs / progress / cancellation / retry | TESTED | SQLite and cooperative scene-boundary cancellation |
| Standalone render CLI and Actions artifact | TESTED | MP4/script/SRT/quality package |
| System health / Termux scripts | TESTED | Offline module/binary/disk/RAM checks |
| Public hosting / authentication | BLOCKED | Localhost-only single-user app |

Do not upgrade a status to TESTED until the latest GitHub Actions run passes and evidence is recorded in docs/evidence/.
