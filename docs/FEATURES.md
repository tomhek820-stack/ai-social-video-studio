# Feature Implementation Status

Statuses are evidence-based: IMPLEMENTED means code exists; TESTED requires a passing CI/runtime record; PARTIAL means usable but incomplete; BLOCKED means dependency or environment prevents delivery.

| Feature | Status | Evidence / limitation |
|---|---|---|
| Arabic RTL responsive dashboard | IMPLEMENTED | Flask UI, mobile viewport, RTL |
| Content brief and research notes | IMPLEMENTED | User-supplied editable brief, notes and references |
| Deterministic Arabic content generation | IMPLEMENTED | Style-specific hooks, scripts, scene roles, descriptions and hashtags; not LLM inference |
| Factual content quality warning | IMPLEMENTED | News/facts projects without references receive a warning |
| Project persistence / CRUD / duplication | IMPLEMENTED | SQLite store and API |
| Script editor and storyboard | IMPLEMENTED | Script panel and scene add/edit/reorder/duplicate/delete |
| Media library | IMPLEMENTED | Verified upload, preview, attribution and replacement |
| Original graphic scenes and camera motion | IMPLEMENTED | Pillow illustrations; zoom, pan-left, pan-right, static |
| Vertical / landscape / square exports | IMPLEMENTED | 1080x1920, 1920x1080 and 1080x1080 |
| Draft / standard / high encoding | IMPLEMENTED | Configurable FFmpeg preset and CRF |
| MP4 quality assurance | IMPLEMENTED | ffprobe stream, dimensions, codec and duration |
| SRT subtitles | IMPLEMENTED | UTF-8 scene-timed SRT |
| Arabic shaping and font fallback | IMPLEMENTED | arabic-reshaper, python-bidi; device visual review pending |
| Burned-in subtitles | BLOCKED | Arabic visual regression for libass burn-in not verified |
| Local TTS discovery | PARTIAL | Detects binaries and Arabic voices; no bundled synthesis |
| Manual narration/music production | IMPLEMENTED | Sync, trim, volume, fades, ducking, normalization and AAC verification |
| Persistent jobs / progress / cancellation / retry | IMPLEMENTED | SQLite and cooperative scene-boundary cancellation |
| Standalone render CLI | IMPLEMENTED | Complete MP4/script/SRT/quality package and source metadata |
| Manual GitHub Actions render artifact | IMPLEMENTED | No external AI API; artifact is temporary, not hosting |
| Public hosting / authentication | BLOCKED | Localhost-only single-user app |

Do not upgrade a status to TESTED until the latest GitHub Actions run passes and evidence is recorded in docs/evidence/.
