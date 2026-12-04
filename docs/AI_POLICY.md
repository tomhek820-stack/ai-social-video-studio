# AI and Zero API Policy

The deployed application uses deterministic local templates and open-source media tools. It does not call a hosted LLM, image, video, speech or transcription API and requires no API key.

Codex is used only as the development assistant. The application does not assume it can invoke Codex inference at runtime.

Allowed local components include Python, Flask, Pillow, arabic-reshaper, python-bidi, FFmpeg, ffprobe, and optional local TTS binaries. Local TTS is reported only when an executable and Arabic voice are actually detected. No hosted AI API is used.

External media must be user-provided or have verified rights. Uploaded assets retain a user-supplied license/source note. Publicly accessible does not mean redistributable.
