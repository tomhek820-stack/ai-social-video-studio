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

SQLite database is created as studio.sqlite3; generated files are in output/ and uploaded media in uploads/. Back up these directories before moving or reinstalling. The server binds to localhost and is not intended for public exposure.

## FFmpeg
Install FFmpeg with the Termux package manager. ffprobe is normally provided by the same package and is required for verified render reports.

## Stop
Press CTRL+C in Termux. In-flight jobs are marked interrupted on next startup rather than reported as completed.
