# Feature Implementation Status

Statuses are evidence-based. IMPLEMENTED means code exists; TESTED requires a passing CI/runtime record; PARTIAL means usable but incomplete; BLOCKED means no viable local path was found.

| Feature | Status | Evidence / limitation |
|---|---|---|
| Arabic RTL dashboard and responsive layout | IMPLEMENTED | Flask UI and mobile viewport; Android device review pending |
| Content brief, research notes and source references | IMPLEMENTED | User-supplied editable material |
| Deterministic Arabic content generation | TESTED | Style templates, scripts, scene roles and social metadata; not LLM inference |
| Factual content quality warning | TESTED | News/facts without references receive warnings |
| Project persistence / CRUD / duplication | TESTED | SQLite and API tests |
| Production history and download center | TESTED | Persistent job list, verified downloads, active-job resume/cancel and audio mixer re-openable after reload; CI run 47439858635 passed 37 tests |
| Script editor and storyboard | TESTED | Script editing, scene add/edit/reorder/duplicate/delete and save-then-rerender endpoint; actual MP4 rerender integration in CI run 47439499715 |
| Scene timeline, drag/drop and preview | TESTED | Duration-weighted timeline, drag/drop and keyboard reordering persist through the reorder API; mobile-viewport Chromium browser suite passed in run 47520367809; Android touch QA remains pending |
| Media library and image scene backgrounds | TESTED | Upload, preview, attribution, replacement and image assignment |
| Video scene backgrounds | TESTED | Timestamp-based FFmpeg frame extraction, preview, project ZIP roundtrip and actual MP4 render; CI run 47436591946 |
| Portable project ZIP export/import | TESTED | Project and referenced image/video roundtrip; optional complete media-library archive includes unreferenced assets and metadata; real browser ZIP download/re-import passed in run 47520367809 |
| Original graphic scenes and camera movement | TESTED | Pillow illustrations; zoom, pan-left, pan-right and static |
| Per-scene SVG vector overlays and parallax | TESTED | Safe primitive subset, preview pixels, final MP4 frame and independently moving foreground bounding boxes verified; CI run 47444026301 (46 tests) |
| Scene-to-scene crossfade | TESTED | FFmpeg xfade render and output-duration assertion; CI run 47436591946 |
| Animated titles and lower thirds | TESTED | Separate transparent title layer with slide-up/slide-right/fade/static/pop-in and Arabic RTL typewriter; real MP4 frame-motion tests, CI run 47519313831 (57 tests) |
| Vertical / landscape / square MP4 | TESTED | 1080x1920, 1920x1080 and 1080x1080 |
| Draft / standard / high encoding | TESTED | All three presets produced verified H.264 MP4 in CI run 47438771448 (36 tests) |
| MP4 quality assurance | TESTED | ffprobe stream, dimensions, codec and duration |
| SRT and burned-in subtitles | PARTIAL | SRT and FFmpeg burn-in tested; local font discovery/selection/fallback and browser save persistence passed (runs 47518750768 and 47520367809); human Android RTL readability/safe-area review remains open |
| Local Arabic TTS | TESTED | Optional eSpeak NG Arabic voice creates a real WAV, saves to media library and feeds the audio mixer; CI run 47441738432 passed 41 tests. Voice is synthetic; manual upload remains available |
| Manual narration/music production | TESTED | Sync, trim, volume, fades, ducking, normalization and AAC verification |
| Persistent jobs / progress / cancellation / retry | TESTED | SQLite history, progress, retry, active FFmpeg termination and full two-process restart recovery preserving project/media; CI run 47443052461 passed 44 tests |
| Standalone render CLI and Actions artifact | TESTED | MP4/script/SRT/quality package |
| System health / Termux scripts | TESTED | Offline module/binary/disk/RAM checks |
| Main navigation and local export preferences | IMPLEMENTED | Responsive Arabic section navigation and browser-local profile/quality preferences; profile/quality persistence after reload passed in mobile-viewport Chromium run 47520367809; Android navigation review remains pending |
| Rotating diagnostics and safe temporary cleanup | TESTED | Rotating file test and output-only cleanup preservation test; CI run 47438427758 passed 35 tests |
| Public hosting / authentication | BLOCKED | Localhost-only single-user app |

Do not upgrade a status to TESTED until the latest GitHub Actions run passes and evidence is recorded in docs/evidence/.
