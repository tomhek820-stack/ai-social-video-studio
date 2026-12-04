# Configuration

| Setting | Default | Purpose |
|---|---|---|
| PORT | 8080 | Local Flask port |
| STUDIO_DB | <repo>/studio.sqlite3 | SQLite database path |
| STUDIO_FONT | Auto-discovered | Optional Arabic TTF font path |
| output/ | <repo>/output | Render artifacts |
| uploads/ | <repo>/uploads | User-provided media |

The web server binds to 127.0.0.1. Upload requests are limited to 250MB. FFmpeg and ffprobe must be available on PATH. Arabic shaping uses arabic-reshaper and python-bidi; a readable Arabic font such as Noto Naskh Arabic or Noto Sans Arabic is recommended.

Run bash scripts/check_system.py to inspect installed Python modules, FFmpeg/ffprobe, free disk and available RAM. The /health endpoint reports readiness; /api/system/health provides detailed local resource data.

SQLite databases, output files, uploads and logs are excluded from Git. Back them up separately.
