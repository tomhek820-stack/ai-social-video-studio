# User Guide

## 1. Start the studio
Follow docs/INSTALLATION.md, then open http://127.0.0.1:8080 in your mobile browser. Use the system health panel to inspect FFmpeg, ffprobe, SQLite, storage and available RAM.

## 2. Create a project
Enter a topic, intended message/audience, verified research notes and references. Choose content type, duration, aspect ratio and encoding quality. The script generator is deterministic and template-based; it does not search the web or invent research.

For news and facts projects, attach sources. The quality report warns when factual content has no references.

## 3. Edit the script and storyboard
Open the saved project. Edit the full script and save it. The duration-weighted timeline summarizes scene lengths. Each scene supports narration, visual description, caption, subtitle text and placement, camera movement, duration and an optional uploaded image background. Generate a real scene-art preview before rendering. Save a scene, move it up/down, duplicate it, delete it or add a new scene. Scene changes persist in SQLite.

## 4. Manage media
Upload images, videos and audio. Files are checked by extension, signature and actual content; maximum request size is 250MB. Add a license/source note. Preview uploaded media and use Replace to atomically replace an asset with a validated file of the same extension. Uploaded images can be selected as scene backgrounds; video backgrounds are not yet supported.

Only upload media you own or have permission to use.

## 5. Render
Choose vertical, landscape or square output and draft, standard or high quality. Rendering is local using Pillow and FFmpeg. Arabic subtitles are burned into the scene artwork and also provided as SRT. The application writes MP4, script JSON, SRT and quality JSON.

Cancel stops at a scene boundary, not during an FFmpeg encode. Failed or cancelled jobs can be retried.

## 6. Add narration and music
After a render completes, use the audio panel to upload narration and optional music. Configure narration delay, trim start/end, volume, fade-in/out, music volume, ducking and loudness normalization. The app mixes AAC audio and checks the resulting stream with ffprobe.

No TTS voice is bundled. The local capabilities panel reports installed binaries and discovered Arabic voices only.

## 7. Export and import projects
Open a project and select Export project to create a ZIP containing its project data and referenced image backgrounds. Use the Import project form to restore that ZIP on another installation. Only referenced scene images are packaged; unrelated media-library assets are not included.

## 8. Download
Download the final MP4, SRT, script JSON and quality report from the completed job links.

## 9. Standalone rendering
Use scripts/render_video.py or the GitHub Actions workflow named Render Studio Video. The Actions artifact is temporary and is not permanent hosting.
