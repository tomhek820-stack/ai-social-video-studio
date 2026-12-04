# Local HTTP API

The Flask app binds to 127.0.0.1 by default.

| Method | Route | Purpose |
|---|---|---|
| GET | /health | Readiness status |
| GET | /api/system/health | Local tools, database, storage and RAM |
| GET | /api/projects | List saved projects |
| POST | /api/projects | Create project and start render |
| GET/PUT/DELETE | /api/projects/{id} | Read, update or delete project |
| POST | /api/projects/{id}/duplicate | Duplicate project |
| GET | /api/projects/{id}/export | Export project and referenced scene images as ZIP |
| POST | /api/projects/import | Import a validated project ZIP |
| POST | /api/projects/{id}/scenes | Add storyboard scene |
| PUT/DELETE | /api/projects/{id}/scenes/{index} | Edit/delete scene |
| POST | /api/projects/{id}/scenes/reorder | Reorder scenes |
| POST | /api/projects/{id}/scenes/{index}/duplicate | Duplicate scene |
| GET | /api/projects/{id}/scenes/{index}/preview | Generate actual Pillow scene preview JPEG |
| GET | /api/jobs/{id} | Read persistent job status |
| POST | /api/jobs/{id}/cancel | Request cooperative cancellation |
| POST | /api/jobs/{id}/retry | Retry a failed/cancelled job |
| GET | /api/audio/capabilities | Discover local audio tools/voices |
| POST | /api/jobs/{id}/mix-audio | Mix narration/music with trim, sync, fades, ducking and normalization |
| GET/POST | /api/media | List or upload media |
| PUT | /api/media/{filename} | Replace validated media |
| GET | /media/{filename} | Preview an uploaded media asset |
| GET | /download/{job_id}/{filename} | Download whitelisted completed-job artifacts |

Project endpoints use JSON except ZIP import/export. Media/audio endpoints use multipart/form-data. ZIP import rejects traversal paths, duplicate entries, symlinks and oversized archives. Download filenames are restricted to final.mp4, subtitles.srt, script.json and quality.json.

This is a local single-user API, not a public authenticated interface. Do not expose it directly to the internet.
