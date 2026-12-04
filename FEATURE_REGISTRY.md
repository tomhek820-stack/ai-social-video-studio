# COMPLETE FEATURE REGISTRY

Every item must be tracked and verified. Status values: IMPLEMENTED, TESTED, PARTIAL, BLOCKED, PLANNED.

## Current implementation and evidence map

| Registry area | Current status | Automated evidence |
|---|---|---|
| Arabic RTL dashboard and project workflow | IMPLEMENTED | tests/test_api.py |
| User brief, research notes and source references | IMPLEMENTED | tests/test_api.py and tests/test_foundation.py |
| Deterministic script, hooks, descriptions and hashtags | IMPLEMENTED | tests/test_foundation.py |
| Script editing and storyboard CRUD/reorder | IMPLEMENTED | tests/test_api.py |
| Duration-weighted timeline and actual scene preview | IMPLEMENTED | tests/test_api.py |
| Image/video/audio upload, verification, preview and replacement | IMPLEMENTED | tests/test_api.py |
| Pillow scenes, zoom/pan and aspect-ratio fitting | IMPLEMENTED | tests/test_foundation.py |
| Vertical, landscape and square MP4 | IMPLEMENTED | tests/test_foundation.py |
| SQLite projects/jobs and interrupted-job recovery | IMPLEMENTED | tests/test_foundation.py |
| ffprobe quality verification | IMPLEMENTED | tests/test_foundation.py |
| SRT and burned subtitle image layer | IMPLEMENTED; human visual review pending | tests/test_foundation.py pixel-difference test |
| Arabic shaping and font fallback | IMPLEMENTED; device review pending | renderer integration |
| Local audio discovery, trim, sync, fades, ducking and normalization | IMPLEMENTED | tests/test_audio.py and tests/test_api.py |
| Persistent progress, cancellation and retry | IMPLEMENTED | tests/test_api.py and tests/test_foundation.py |
| Standalone render CLI and Actions artifact workflow | IMPLEMENTED | tests/test_cli.py; workflow is manual |
| System health, storage/RAM check and Termux scripts | IMPLEMENTED | tests/test_api.py and tests/test_cli.py |
| Local Arabic TTS synthesis | PARTIAL | Voice discovery only; no verified synthesis |
| Public multi-user hosting/authentication | BLOCKED | Localhost-only scope |

Statuses above describe code presence, not release certification. Mark TESTED only after the latest GitHub Actions run passes and evidence is recorded in docs/evidence/.
