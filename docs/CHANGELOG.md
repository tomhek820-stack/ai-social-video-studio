# Changelog

## Autonomous foundation implementation

- Added SQLite project and job persistence with restart recovery for interrupted work.
- Added project CRUD, duplication and editing routes.
- Replaced in-memory job status with persistent progress, error and status records.
- Added local project validation and ffprobe output verification.
- Added media uploads with extension allowlist, secure filenames, upload size limit and attribution metadata.
- Added local audio engine discovery and an FFmpeg audio mixing helper.
- Added vertical, landscape and square export profiles and quality presets.
- Improved FFmpeg error reporting, timeouts and MP4 fast-start metadata.
- Added automated persistence, validation, subtitle and real MP4 rendering tests.
- Added GitHub Actions CI for Python compilation and integration tests.
- Restricted the web server to localhost by default and whitelisted download artifacts.

## Initial documented baseline
- Arabic RTL Flask interface, Pillow scenes, FFmpeg assembly and SRT generation.
