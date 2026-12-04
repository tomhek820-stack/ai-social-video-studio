# AI Social Video Studio — Project Overview

## 1. Purpose
An Arabic-first, mobile-friendly social video production studio.

The project aims to turn a simple topic into a complete social-media video using Codex for development and creative assistance, and open-source software for rendering.

## 2. Core requirements
- Arabic-first interface and content.
- Documentary, storytelling, educational and advertising content.
- Mobile-first user experience.
- Vertical, horizontal and square export targets.
- No external AI APIs, paid or free.
- No mandatory API keys.
- Open-source rendering tools.
- Reproducible video production.
- Honest reporting of unsupported features.

## 3. Target users
Users who manage video production from smartphones, especially Android and Termux users.

## 4. Technology stack
- Python
- Flask
- Pillow
- FFmpeg
- HTML/CSS/JavaScript
- Git and GitHub
- GitHub Actions
- Codex as the coding and creative AI assistant.

## 5. Current implementation
The current application provides:
- Arabic RTL web interface.
- Video project creation form.
- Basic topic-based scene planning.
- Programmatic graphic scene generation.
- FFmpeg-based MP4 rendering.
- Basic zoom and fade effects.
- SRT subtitle generation.
- Background rendering jobs within the Flask process.
- Download endpoints for generated video and subtitles.

## 6. Current limitations
- The script generator uses templates, not an LLM inference engine.
- Scene visuals are programmatically generated illustrations.
- No realistic AI video generation is implemented.
- No actual Arabic TTS integration is implemented in the renderer.
- Background music is not yet implemented.
- SRT files are generated but not burned into the video.
- Scene transitions are currently basic fade effects.
- Jobs are stored in memory and are lost when the server restarts.
- The current web server is not a production deployment.
- The mobile interface currently requires a running server.

## 7. Definition of success
A successful release must create a valid MP4 file, verify its streams and dimensions, provide Arabic subtitles, and accurately report which production features were used.
