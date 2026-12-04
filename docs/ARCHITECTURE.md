# System Architecture

## Runtime
- Flask serves an Arabic RTL local-first interface and JSON API.
- SQLite (WAL) stores editable projects and render jobs.
- A background thread renders one job at a time through the serialized Pillow/FFmpeg renderer.
- Uploads are stored under uploads/ with sidecar JSON attribution metadata.
- Output artifacts are isolated under output/<job-id>/.

## Modules
- app/server.py: UI, validation, CRUD, uploads, job status and restricted downloads.
- engine/store.py: SQLite schema and persistence/recovery.
- engine/script_writer.py: deterministic Arabic template-based project generation.
- engine/subtitles.py: scene-timed UTF-8 SRT.
- engine/renderer.py: Pillow scene illustration and FFmpeg encoding for 9:16, 16:9 and 1:1.
- engine/quality.py: project checks and ffprobe media verification.
- engine/audio.py: local engine discovery and supplied-track FFmpeg mixing helper.

## Security boundary
The app binds to 127.0.0.1 by default. Uploads are limited to 250MB and an extension allowlist; filenames are replaced with random identifiers. Downloads only expose known generated artifact names for completed jobs. This is a local single-user tool, not an authenticated public deployment.

## Job recovery
Jobs persisted as queued/running when the process restarts are marked error with a clear interruption message. They are not silently marked complete or automatically resumed because safe resume checkpoints are not yet implemented.
