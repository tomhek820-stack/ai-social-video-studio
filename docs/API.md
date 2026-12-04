# Local HTTP API

The Flask app binds to 127.0.0.1 by default.

| Method | Route | Purpose |
|---|---|---|
| GET | /health | Readiness status |
| GET | /api/system/health | Local tools, database, storage and RAM |
| POST | /api/storage/cleanup | Remove only generated intermediate scene/title/clip/list files from finished jobs; preserve final deliverables and uploads |
| GET | /api/projects | List saved projects |
| POST | /api/projects | Create project and start render |
| GET/PUT/DELETE | /api/projects/{id} | Read, update or delete project |
| POST | /api/projects/{id}/duplicate | Duplicate project |
| POST | /api/projects/{id}/render | Save/render an edited project again; rejects duplicate active jobs |
| GET | /api/projects/{id}/export | Export project and all referenced scene images/videos as ZIP |
| POST | /api/projects/import | Import a validated project ZIP with referenced image/video assets |
| POST | /api/projects/{id}/scenes | Add storyboard scene |
| PUT/DELETE | /api/projects/{id}/scenes/{index} | Edit/delete scene |
| POST | /api/projects/{id}/scenes/reorder | Reorder scenes |
| POST | /api/projects/{id}/scenes/{index}/duplicate | Duplicate scene |
| GET | /api/projects/{id}/scenes/{index}/preview | Generate a JPEG scene preview; video backgrounds are extracted at media_timestamp |
| GET | /api/jobs | List persistent production history and only existing whitelisted downloads |
| GET | /api/jobs/{id} | Read persistent job status |
| POST | /api/jobs/{id}/cancel | Terminate active FFmpeg encoding/assembly or stop at the next render boundary |
| POST | /api/jobs/{id}/retry | Retry a failed/cancelled job |
| GET | /api/audio/capabilities | Discover local audio tools/voices |
| POST | /api/audio/synthesize | Generate a validated Arabic WAV locally with an installed eSpeak NG voice; save it to the media library |
| POST | /api/jobs/{id}/mix-audio | Mix narration/music with trim, sync, fades, ducking and normalization; replaces final.mp4 only after AAC verification |
| GET/POST | /api/media | List or upload media |
| PUT | /api/media/{filename} | Replace validated media |
| GET | /media/{filename} | Preview an uploaded media asset |
| GET | /download/{job_id}/{filename} | Download whitelisted completed-job artifacts |

For scene media, set scene.media_filename to a validated uploaded image or video. A scene may also include svg_overlay containing the supported safe SVG primitive subset; invalid or active SVG content is rejected by project quality validation. For video files, scene.media_timestamp is the frame position in seconds (default 0). Extraction requires local FFmpeg/ffprobe and a timestamp within the source duration.

Project endpoints use JSON except ZIP import/export. Media/audio endpoints use multipart/form-data. ZIP import rejects traversal paths, duplicate entries, symlinks and oversized archives. Download filenames are restricted to final.mp4, subtitles.srt, script.json and quality.json.

This is a local single-user API, not a public authenticated interface. Do not expose it directly to the internet.
