# Installation and Usage

## Android / Termux
```bash
pkg update -y
pkg install python ffmpeg git -y
git clone https://github.com/tomhek820-stack/ai-social-video-studio.git
cd ai-social-video-studio
pip install -r requirements.txt
python -m compileall -q engine app tests
python -m unittest discover -s tests -v
python app/server.py
```
Open http://127.0.0.1:8080 in the phone browser. Keep Termux running.

The app creates studio.sqlite3, output/ and uploads/. Back up these folders before reinstalling or moving devices. They are excluded from Git.

## Optional Arabic fonts
Noto Naskh Arabic or Noto Sans Arabic is preferred. Set STUDIO_FONT to a readable Arabic TTF path if automatic discovery does not find a suitable font. arabic-reshaper and python-bidi are installed from requirements.txt.

## FFmpeg
FFmpeg and ffprobe are required for rendering, validating uploaded audio/video and mixing narration.

## Stop
Press CTRL+C in Termux. Jobs left running at restart are marked interrupted and can be retried from the UI.
