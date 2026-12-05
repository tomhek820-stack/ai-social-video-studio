# User Guide

## 1. Start the studio
Follow docs/INSTALLATION.md, then open http://127.0.0.1:8080 in your mobile browser. Use the system health panel to inspect FFmpeg, ffprobe, SQLite, storage and available RAM.

## Navigation and preferences
Use the Arabic navigation bar to jump to project creation, saved projects, production history, settings and the media library. In settings, choose default aspect ratio and encoding quality; preferences are saved in this browser on this device and are not synchronized to another device.

## Production history
The history panel lists persistent jobs, status and progress. Completed jobs show download links only for artifacts that actually exist and are in the approved download list. Open “إضافة أو استبدال التعليق الصوتي والموسيقى” on any completed job to mix narration/music even after the browser has been reloaded. The settings panel also includes a confirmed cleanup action that removes only generated intermediate scene frames, title overlays, clip segments, parallax vector PNGs and concat lists from finished jobs. It preserves final MP4s, scripts, subtitles, quality reports, projects and uploaded media.

## 2. Create a project
Enter a topic, intended message/audience, verified research notes and references. Choose content type, duration, aspect ratio and encoding quality. The script generator is deterministic and template-based; it does not search the web or invent research.

For news and facts projects, attach sources. The quality report warns when factual content has no references.

## 3. Edit the script and storyboard
Open the saved project. Edit the full script and save it. The duration-weighted timeline summarizes scene lengths. Drag scene blocks to reorder on browsers that support HTML drag-and-drop, or use keyboard arrow keys and scene up/down buttons. Each scene supports narration, visual description, caption, optional lower-third text, title animation, subtitle text, subtitle placement, subtitle color (white/yellow/cyan), font size, background opacity, outline width, optional shadow blur, camera movement, transition and duration. Choose “عمق متوازي بطبقة SVG” to animate the background and a required SVG foreground independently; add an SVG overlay first. Choose the project export profile and quality, then use “حفظ كل التعديلات وإنتاج MP4 جديد” to persist the entire storyboard and render a new output. The studio prevents a second active render for the same project.

## 4. Add image or video backgrounds
Upload images or videos to the media library. In a scene, choose an asset from the background selector. For a video, set the frame timestamp in seconds. The studio validates the video with ffprobe, extracts one frame locally with FFmpeg and uses that image in both preview and final render. The original uploaded video remains in the media library and project ZIP export.

## 5. Vector SVG overlays
Each scene has an editable SVG overlay field. Use an SVG root with a bounded viewBox and primitive rect, circle, ellipse, line, polygon or polyline elements. Example: `<svg viewBox="0 0 1080 1920"><circle cx="540" cy="800" r="180" fill="#00e5ff"/></svg>`. The overlay is included in scene previews and final MP4 rendering. For safety and predictable local rendering, scripts, external links/images, CSS, filters, paths, transforms and SVG text are rejected; use the title/subtitle fields for text.

## 6. Titles and transitions
Choose slide-up, fade, spring-like pop-in, Arabic right-to-left typewriter reveal or static title animation. The title and lower-third kicker are rendered on an independent transparent layer, so camera movement does not move the title layer with the background. Choose a hard cut or crossfade into a scene. Crossfades overlap adjacent clips and shorten total output duration.

## 7. Manage media
Upload images, videos and audio. Files are checked by extension, signature and actual content; maximum request size is 250MB. Add a license/source note. Preview uploaded media and use Replace to atomically replace an asset with a validated file of the same extension.

Only upload media you own or have permission to use.

## 8. Render
Choose vertical, landscape or square output and draft, standard or high quality. Arabic subtitles are burned into scene artwork and also provided as SRT.

## 9. Add narration and music
After a render completes, use the audio panel to upload narration and optional music. Configure narration delay, trim start/end, fade-in/out, volume, music volume, ducking and loudness normalization. The app mixes AAC audio and checks the resulting stream with ffprobe.

To synthesize narration locally, install eSpeak NG with an Arabic voice, open “توليد تعليق عربي محلي”, enter the Arabic text, and generate a WAV. The generated file is saved in the media library, can be previewed/downloaded, and can be selected directly as narration in the audio mixer. Voice quality is synthetic and may sound robotic; if the engine or Arabic voice is unavailable, upload a human recording instead. No network request or API key is used.

## 10. Download and export
Download the final MP4, SRT, script JSON and quality JSON from the completed job links. Use “تصدير المشروع مع الوسائط المستخدمة (ZIP)” to preserve the project and only referenced scene assets. Use “تصدير المشروع مع مكتبة الوسائط كاملة (ZIP)” to include every validated media-library asset, including assets not currently assigned to a scene. The complete archive is limited to 100 entries and 250MB to match safe import limits; importing restores included media and metadata.

## 11. Logs and cleanup
Diagnostics are written to logs/studio.log and rotate locally. Use the cleanup control only when you want to free temporary render space; it does not delete final deliverables or original uploads.

## 12. Standalone rendering
Use scripts/render_video.py or the GitHub Actions workflow named Render Studio Video. The Actions artifact is temporary and is not permanent hosting.
