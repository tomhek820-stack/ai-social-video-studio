# System Architecture

## Runtime
- Flask serves the Arabic RTL local-first UI and JSON API.
- SQLite (WAL) persists editable projects and render jobs.
- Background threads execute jobs through a serialized Pillow/FFmpeg renderer.
- Active FFmpeg scene encoding and final assembly use monitored Popen processes; cancellation terminates the active process and escalates to kill after five seconds.
- Uploaded image/video media live under uploads/ with sidecar attribution metadata. Video backgrounds are extracted to operation-scoped temporary stills using ffmpeg/ffprobe.
- Output artifacts are isolated under output/<job-id>/; a safe cleanup endpoint removes only generated scene/title/clip/vector/list intermediates and preserves final deliverables.
- Persistent job history exposes only existing whitelisted downloads.
- Local rotating logs are written to logs/studio.log with a 2MB file limit and three backups; no telemetry is sent.
- scripts/render_video.py provides a standalone, reproducible render package command.
- .github/workflows/render-video.yml runs the standalone renderer manually and publishes a short-lived artifact.

## Modules
- app/server.py: UI, project/storyboard CRUD, video/image media resolution, upload/list/replace, local font inventory, audio mix, job control, history, safe cleanup, restricted downloads and portable ZIP export/import with optional full media-library inclusion.
- engine/store.py: SQLite schema, project/job persistence, history queries and interrupted-job recovery.
- engine/script_writer.py: deterministic Arabic content and storyboard templates.
- engine/subtitles.py: UTF-8 scene-timed SRT.
- engine/renderer.py: Pillow scene artwork, SVG vector overlay composition, independent animated parallax foreground, separate animated title/lower-third overlay (slide-up, slide-right, fade, pop-in and RTL typewriter), Arabic typography/subtitle shadow, aspect-ratio fitting, camera motion, FFmpeg crossfade and cancellable encoding.
- engine/svg_overlay.py: dependency-free, allowlisted SVG primitive parser/rasterizer; rejects scripts, external resources, unsupported tags and unsafe geometry.
- engine/quality.py: project/media/transition validation and ffprobe inspection.
- engine/audio.py: local engine/Arabic voice discovery, optional eSpeak WAV synthesis, and user-supplied narration/music processing.
- engine/logging_setup.py: bounded local rotating diagnostics.
- scripts/render_video.py: CLI pipeline that writes a complete verified export package.

## Security
The app binds to 127.0.0.1 by default. Uploads are limited to 250MB and checked by extension, signature and actual image/audio/video parsing. Filenames are replaced with random identifiers. Downloads expose only known generated artifact names from completed jobs. Cleanup only removes exact generated intermediate filenames under verified output roots; it never removes uploads, project databases or final exports. This remains a local single-user tool, not a public authenticated service.

## Recovery
On startup, jobs left queued/running are marked interrupted with an explicit error. They are not silently completed or resumed. Retry creates a new job using the persisted project. User projects and uploaded media are not deleted during recovery.
