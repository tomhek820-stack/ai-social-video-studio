# Troubleshooting

## FFmpeg or ffprobe missing
Install FFmpeg using the platform package manager. The ffmpeg package normally includes ffprobe. Restart the app after installation.

## Arabic text appears disconnected or as boxes
Install Noto Naskh Arabic or Noto Sans Arabic, set STUDIO_FONT to its TTF path and reinstall requirements.txt so arabic-reshaper/python-bidi are available. Device-specific typography still requires visual review.

## Upload rejected
Use PNG/JPEG/WebP for images, MP4/MOV for video, and WAV/MP3/M4A/OGG for audio. The extension, file signature and actual content must agree. Maximum request size is 250MB.

## Job interrupted after app restart
Queued/running jobs are marked interrupted instead of falsely completed. Open the project and retry the failed job. Project and media files are preserved.

## Rendering is slow or the device runs out of memory
Use draft quality, shorter duration and fewer scenes. Close other apps and ensure enough free storage. Rendering is CPU-intensive; no hardware encoder is assumed.

## Audio mix fails
Check that the narration file is valid and contains an audio stream. Keep trim end after trim start. If music is used, upload a supported audio format. Review the returned FFmpeg diagnostic and test again with ducking/normalization disabled to isolate a filter issue.

## Output download unavailable
Only completed jobs expose downloads. Confirm the job status is done and the requested file is one of the allowed artifact names.
