# AI Social Video Studio

Arabic-first mobile social video production studio.

## Project goals
Create videos for:
- Documentaries
- Stories
- Education
- Advertising
- Social media

## Core policy
- Codex is the only AI assistant for development.
- No external AI APIs, free or paid.
- No mandatory API keys.
- Open-source video processing.
- Mobile-first interface.

## Current technology
- Python
- Flask
- Pillow
- FFmpeg
- HTML/CSS/JavaScript
- GitHub Actions

## Current features
- Arabic RTL web interface.
- Basic topic-to-scene planning.
- Programmatically generated graphic scenes.
- Basic animated zoom and fade.
- FFmpeg MP4 assembly.
- SRT subtitle generation.
- Video and subtitle download routes.

## Important limitations
The current renderer does not generate photorealistic footage.
Arabic TTS, audio mixing, burned-in subtitles and persistent jobs are not yet implemented.
GitHub Actions currently runs syntax checks; it does not provide a permanent hosting service or video rendering pipeline.

## Termux installation

```bash
pkg update -y
pkg install python ffmpeg git -y
pip install -r requirements.txt
python app/server.py
```

Open:

http://127.0.0.1:8080

## Documentation

Start here:
- [Project Overview](docs/PROJECT_OVERVIEW.md)
- [Architecture](docs/ARCHITECTURE.md)
- [Installation](docs/INSTALLATION.md)
- [Video Engine](docs/VIDEO_ENGINE.md)
- [Zero API Policy](docs/AI_POLICY.md)
- [Features](docs/FEATURES.md)
- [Roadmap](docs/ROADMAP.md)
- [Testing](docs/TESTING.md)
- [Contributing](docs/CONTRIBUTING.md)
- [Changelog](docs/CHANGELOG.md)

## Coding agents

Read [AGENTS.md](AGENTS.md) before modifying the project.

Codex guidance is available in CODEX.md and the skill under .agents/skills/.

## License
MIT. Third-party assets and dependencies retain their own licenses.

## Codex development

The complete development specification is maintained in [CODEX_TASK.md](CODEX_TASK.md).

Coding agents should read:
- AGENTS.md
- CODEX.md
- CODEX_TASK.md
- .github/CODEX_INSTRUCTIONS.md

## Final engineering contracts

- [Master Mission](CODEX_MASTER_MISSION.md)
- [Completion Contract](COMPLETION_CONTRACT.md)
- [Quality Gates](QUALITY_GATES.md)
- [Feature Registry](FEATURE_REGISTRY.md)
- [Agent Autonomy](AGENT_AUTONOMY.md)
- [Release Criteria](RELEASE_CRITERIA.md)
- [Development Progress](docs/evidence/PROGRESS.md)

All coding agents must follow these requirements.
