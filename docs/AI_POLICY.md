# AI and Zero API Policy

## Fundamental rule

Codex is the only AI assistant authorized for project development and AI-assisted creative work.

The application must not depend on external AI APIs.

This restriction applies to both paid and free APIs.

## Prohibited dependencies

- Paid LLM APIs.
- Free LLM APIs.
- Hosted image-generation APIs.
- Hosted video-generation APIs.
- Hosted TTS APIs.
- Hosted transcription APIs.
- API keys required for core functionality.

## Permitted technologies

- Codex for coding and development assistance.
- Local Python processing.
- FFmpeg.
- Pillow.
- SVG, HTML and CSS animation.
- Local open-source TTS engines.
- Locally installed speech-processing models.
- Publicly accessible media with verified licenses.

## Important distinction

Using Codex during development does not mean the deployed application has access to Codex automatically.

The application must not pretend to invoke Codex as an inference service unless an explicitly supported and authorized integration is implemented.

## Free does not mean unlimited

GitHub Actions, hosted environments and other free-tier infrastructure can have usage restrictions.

The project must document such restrictions.

## Licensing

Every external image, video, sound and font must have documented usage rights.

Do not assume that every publicly accessible asset is free to redistribute.
