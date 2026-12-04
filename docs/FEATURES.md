# Feature Implementation Status

Statuses are evidence-based: IMPLEMENTED means code exists; TESTED requires a passing automated/runtime record; PARTIAL means usable but incomplete; BLOCKED means dependency or environment prevents delivery.

| Feature | Status | Evidence / limitation |
|---|---|---|
| Arabic RTL responsive interface | IMPLEMENTED | Flask page, mobile viewport and RTL |
| Topic-to-script generation | PARTIAL | Deterministic templates; no LLM inference |
| Content styles | PARTIAL | Documentary, story, education, advertising, news, facts and motivation identifiers; templates remain generic |
| SQLite projects | IMPLEMENTED | engine/store.py; CRUD and duplication routes |
| Persistent render jobs | IMPLEMENTED | SQLite status/progress/error; interrupted jobs recovered as errors |
| Scene planning and validation | IMPLEMENTED | engine/quality.py validates scene content and duration |
| Scene editing | PARTIAL | Project JSON can be edited and saved; no dedicated visual scene timeline yet |
| Media uploads | IMPLEMENTED | Images/video/audio; extension allowlist, secure names, 250MB cap, attribution metadata |
| Media library browsing/replacement | PARTIAL | Upload and direct preview path exist; rich library management/replacement UI remains |
| Original graphic scenes | IMPLEMENTED | Pillow-generated illustrations, not photorealistic footage |
| Camera zoom and fades | IMPLEMENTED | FFmpeg zoompan and fades |
| Landscape / vertical / square output | IMPLEMENTED | Renderer profiles 16:9, 9:16 and 1:1 |
| Draft / standard / high encoding | IMPLEMENTED | FFmpeg preset and CRF selection |
| MP4 stream validation | IMPLEMENTED | ffprobe quality probe; test evidence pending CI |
| SRT generation | IMPLEMENTED | UTF-8 scene-timed SRT |
| Burned-in Arabic subtitles | BLOCKED | Requires verified libass/font shaping and visual regression evidence |
| Arabic TTS | PARTIAL | Local engine/voice discovery only; no verified bundled Arabic voice or synthesis path |
| Manual narration upload | PARTIAL | Audio files can be uploaded; editor synchronization/mix UI is not yet connected |
| Audio mixing / ducking / normalization | PARTIAL | Local mixing helper exists; end-user workflow and full audio QA remain |
| Persistent jobs after restart | IMPLEMENTED | In-flight jobs are explicitly marked interrupted, not falsely resumed |
| Cancellation / retry | PLANNED | Not yet exposed |
| Quality report | IMPLEMENTED | JSON validation report accompanies verified renders |
| Download restrictions | IMPLEMENTED | Whitelisted artifact names and completed-job check |
| Authentication / public deployment | BLOCKED | Localhost-only server; no multi-user security/authentication |
| GitHub CI | IMPLEMENTED | Unit + FFmpeg integration workflow added; result tracked in evidence ledger |
| Cloud rendering / hosting | PLANNED | No hosted service; CI is not permanent hosting |

Do not upgrade a status to TESTED until its corresponding CI/runtime evidence is recorded.
