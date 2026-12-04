# Installation and Usage

## Android / Termux

Install packages:

```bash
pkg update -y
pkg install python ffmpeg git -y
```

Clone the project:

```bash
git clone https://github.com/tomhek820-stack/ai-social-video-studio.git
cd ai-social-video-studio
```

Install Python dependencies:

```bash
pip install -r requirements.txt
```

Run syntax validation:

```bash
python -m compileall -q engine app
```

Start the application:

```bash
python app/server.py
```

Open the following address in the phone browser:

http://127.0.0.1:8080

Keep Termux running while using the application.

## Stop the server
Press CTRL+C in Termux.

## GitHub updates

```bash
git pull origin main
```

## Upload changes

```bash
git add .
git commit -m "Describe your changes"
git push origin main
```

## Troubleshooting

### FFmpeg not found
```bash
pkg install ffmpeg
ffmpeg -version
```

### Python dependencies missing
```bash
pip install -r requirements.txt
```

### Port already in use
Stop the previous server or select another port:

```bash
PORT=8081 python app/server.py
```

Then visit:

http://127.0.0.1:8081
