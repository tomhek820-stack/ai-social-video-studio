# Installation and Usage

## Android / Termux
```bash
pkg update -y
pkg install python ffmpeg git -y
# Optional local Arabic narration synthesis:
pkg install espeak-ng
git clone https://github.com/tomhek820-stack/ai-social-video-studio.git
cd ai-social-video-studio
pip install -r requirements.txt
python scripts/check_system.py
bash scripts/run_tests.sh
bash scripts/start.sh
```
Open http://127.0.0.1:8080 in the phone browser. Keep Termux running.

## Command-line render
```bash
python scripts/render_video.py --topic "موضوع الفيديو" --duration 20 --style documentary --profile vertical --quality draft
```
The command writes final.mp4, script.json, subtitles.srt and quality.json under output/render-<id>/.

## GitHub Actions render
Open the repository Actions tab, select Render Studio Video, choose topic, duration, style, aspect ratio and quality, then run the workflow. The verified output package is uploaded as a short-lived Actions artifact. This is not permanent hosting.

## Health and resources
Run bash scripts/check_system.py before starting. The dashboard also exposes /health and a system panel showing FFmpeg/ffprobe, SQLite, free storage and available RAM. The app flags low available memory; choose draft quality and shorter projects on constrained devices.

## Fonts and media
The app creates studio.sqlite3, output/ and uploads/. Back these up before reinstalling. Optional STUDIO_DB, STUDIO_OUT and STUDIO_UPLOADS environment variables can point to isolated local storage roots. Noto Naskh Arabic or Noto Sans Arabic is preferred; set STUDIO_FONT to a readable Arabic TTF path if discovery fails.

FFmpeg and ffprobe are required for rendering, media verification and audio production. eSpeak NG is optional; when installed with an Arabic voice, the studio can synthesize WAV narration locally without network access. If unavailable, upload a recorded narration. Jobs left running at restart are marked interrupted and can be retried.
