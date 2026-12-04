# System Architecture

## Overview

User
  |
  v
Flask mobile web interface
  |
  v
/api/create
  |
  v
Background job worker
  |
  +--> script_writer.py
  |
  +--> subtitles.py
  |
  +--> renderer.py
  |
  v
FFmpeg
  |
  v
output/JOB_ID/
  |
  +--> final.mp4
  +--> subtitles.srt
  +--> script.json

## Components

### app/server.py
Responsibilities:
- Serve the web interface.
- Accept project requests.
- Create job identifiers.
- Start background rendering.
- Report job status.
- Serve downloadable output files.

### engine/script_writer.py
Creates a structured project from:
- Topic
- Duration
- Content style

Current behavior is deterministic and template-based.

### engine/subtitles.py
Creates SRT subtitles from scene narration and scene durations.

### engine/renderer.py
Responsibilities:
- Generate graphic scene images.
- Select a visual theme using topic keywords.
- Apply camera zoom animation.
- Encode individual scenes.
- Concatenate scenes into MP4.

### output/
Contains generated project artifacts.
This directory is excluded from Git.

## Data flow
1. User submits a topic.
2. Flask validates the input.
3. A background job is created.
4. The script generator builds a scene plan.
5. The scene plan is saved as JSON.
6. SRT subtitles are generated.
7. The renderer creates scene images.
8. FFmpeg creates scene video clips.
9. FFmpeg concatenates the clips.
10. Flask exposes download URLs.

## Current job model
Jobs are held in an in-memory Python dictionary.

Limitations:
- No persistence.
- No multi-process coordination.
- No job recovery after restart.
- No reliable queue.

Recommended future improvement:
SQLite-based job persistence and a controlled worker queue.

## Security considerations
Before public deployment:
- Add authentication.
- Validate all input fields.
- Restrict output paths.
- Prevent arbitrary file access.
- Add file-size and duration limits.
- Add rate limiting.
- Do not expose Flask development server publicly.
- Keep secrets outside Git.
