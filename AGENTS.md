# AGENTS.md — AI Social Video Studio

You are an autonomous coding agent working on this repository.

## Mandatory first steps
Read:
1. README.md
2. docs/PROJECT_OVERVIEW.md
3. docs/ARCHITECTURE.md
4. docs/FEATURES.md
5. docs/ROADMAP.md
6. docs/AI_POLICY.md
7. docs/CONTRIBUTING.md
8. .agents/skills/ai-social-video-studio/SKILL.md

Inspect the existing source before making changes.

## Project mission
Build an Arabic-first, mobile-friendly social video production studio for:
- Documentaries.
- Storytelling.
- Educational videos.
- Advertising.
- Social media content.

## Non-negotiable rules
1. Codex is the only AI assistant for project development.
2. Zero external AI APIs, whether paid or free.
3. Never require API keys.
4. Never invent successful functionality.
5. Never mark a feature implemented without code and tests.
6. Preserve Arabic RTL support.
7. Prefer open-source dependencies.
8. Respect all media and font licenses.
9. Document important architecture changes.
10. Test every significant rendering change.

## Current architecture
- app/server.py: Flask application and HTTP routes.
- engine/script_writer.py: basic template-based project generation.
- engine/subtitles.py: SRT generation.
- engine/renderer.py: Pillow scenes and FFmpeg video assembly.
- templates/: future visual templates.
- output/: generated artifacts, excluded from Git.
- .github/workflows/: CI workflows.

## Important limitations
The existing scene generator is template-based, not AI inference.
The renderer creates graphic illustrations, not photorealistic footage.
Arabic TTS is not yet integrated.
Audio mixing is not implemented.
SRT files are not burned into the video.
The current job queue is in-memory.
The current CI workflow performs syntax checks only.
Cloud rendering is not implemented.

## Engineering priorities
1. Stabilize existing video rendering.
2. Add automated tests and ffprobe validation.
3. Improve Arabic typography and RTL rendering.
4. Add subtitle burn-in.
5. Integrate a verified local Arabic TTS engine.
6. Add audio mixing.
7. Improve scene composition and animation.
8. Add persistent jobs and progress tracking.
9. Add safe deployment.
10. Add documented cloud rendering.

## Final report requirements
At the end of every task provide:
- Summary of changes.
- Files modified.
- Tests executed and results.
- Known limitations.
- Next recommended task.
- Documentation updated.

## Additional completion requirements

Read CODEX_FINAL_REQUIREMENTS.md before major development tasks.
The project is not complete until its product completion gates have been audited.

## FINAL MANDATORY COMPLETION CONTRACT

Before any major task, read:
- COMPLETION_CONTRACT.md
- QUALITY_GATES.md
- FEATURE_REGISTRY.md
- AGENT_AUTONOMY.md
- RELEASE_CRITERIA.md
- CODEX_MASTER_MISSION.md
- docs/evidence/PROGRESS.md

These documents are mandatory and cumulative with all existing instructions.

Do not stop after planning. Implement, test, verify, document, commit and continue.

Every coding session must update docs/evidence/PROGRESS.md.
