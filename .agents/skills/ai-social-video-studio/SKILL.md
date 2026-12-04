---
name: ai-social-video-studio
description: Develop and operate an Arabic-first social video production studio with Codex and open-source tools without external AI APIs.
---

# AI Social Video Studio Skill

## Mandatory reading
Before any significant work, read:
- AGENTS.md
- docs/PROJECT_OVERVIEW.md
- docs/ARCHITECTURE.md
- docs/FEATURES.md
- docs/AI_POLICY.md
- docs/ROADMAP.md

## Mission
Build a professional Arabic social video production system.

## Supported content
- Documentary
- Storytelling
- Education
- Advertising
- Social media

## Zero API policy
No external AI APIs, paid or free.
No mandatory API keys.
Codex is the only AI assistant for development.

## Production pipeline
1. Understand the topic.
2. Research factual material when research tools are available.
3. Write a natural Arabic script.
4. Build a scene-by-scene storyboard.
5. Generate original graphics and animation.
6. Use appropriately licensed external media where permitted.
7. Generate Arabic narration only through verified local tools.
8. Generate synchronized Arabic subtitles.
9. Render using FFmpeg.
10. Validate the actual output.
11. Prepare social-media metadata.

## Engineering requirements
- Arabic RTL.
- Mobile-first.
- Modular Python architecture.
- Reproducible rendering.
- Explicit error handling.
- No false feature claims.
- Document every important architectural change.

## Output deliverables
- MP4 video.
- Arabic script.
- Storyboard.
- SRT subtitles.
- Asset attribution.
- Social caption and hashtags.

## Honest limitations
Do not describe graphic illustrations as realistic AI video.
Do not claim audio exists unless an audio stream is verified.
Do not claim subtitles are embedded unless they are actually rendered into the video.
Do not claim cloud rendering is available until a working deployment exists.

## Completion report
Always report changes, tests, limitations and next steps.

## Mandatory completion and evidence rules

Before development, read the root-level:
- COMPLETION_CONTRACT.md
- QUALITY_GATES.md
- FEATURE_REGISTRY.md
- AGENT_AUTONOMY.md
- RELEASE_CRITERIA.md
- CODEX_MASTER_MISSION.md

Never report a feature complete without real verification.

Update docs/evidence/PROGRESS.md after each development session.

Continue with independent tasks when another task is blocked.
