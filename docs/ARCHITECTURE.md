# System Architecture

## Runtime
- Flask serves the Arabic RTL local-first UI and JSON API.
- SQLite (WAL) persists editable projects and render jobs.
- Background threads execute jobs through a serialized Pillow/FFmpeg renderer.
- Cooperative cancellation is checked between scene encodes; progress callbacks persist scene progress.
- Uploads live under uploads/ with sidecar attribution metadata.
- Output artifacts are isolated under output/<job-id>/.
- scripts/render_video.py provides a standalone, reproducible render package command.
- .github/workflows/render-video.yml runs the standalone renderer manually and publishes a short-lived artifact.

## Modules
- app/server.py: UI, project/storyboard CRUD, media upload/list/replace, audio mix, job control and restricted downloads.
- engine/store.py: SQLite schema, persistence and interrupted-job recovery.
- engine/script_writer.py: deterministic Arabic content and storyboard templates.
- engine/subtitles.py: UTF-8 scene-timed SRT.
- engine/renderer.py: Pillow illustration, Arabic typography, aspect-ratio fitting and FFmpeg encoding.
- engine/quality.py: project validation and ffprobe inspection.
- engine/audio.py: local engine discovery and user-supplied narration/music processing.
- scripts/render_video.py: CLI pipeline that writes a complete verified export package.

## Security
The app binds to 127.0.0.1 by default. Uploads are limited to 250MB and checked by extension, signature and actual image/audio/video parsing. Filenames are replaced with random identifiers. Downloads expose only known generated artifact names from completed jobs. This remains a local single-user tool, not a public authenticated service.

## Recovery
On startup, jobs left queued/running are marked interrupted with an explicit error. They are not silently completed or resumed. Retry creates a new job using the persisted project. User projects and uploaded media are not deleted during recovery.
