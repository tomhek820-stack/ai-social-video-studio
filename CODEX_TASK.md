# MASTER DEVELOPMENT TASK
# AI SOCIAL VIDEO STUDIO

You are the lead software architect and senior full-stack engineer.

Repository:
tomhek820-stack/ai-social-video-studio

Your task is to transform this existing repository into a complete, tested, professional Arabic-first social video production studio.

Do not merely create plans. Implement actual working features.

## 1. Mandatory restrictions

- No external AI APIs, paid or free.
- No API keys.
- Codex is the only AI coding assistant.
- Use local open-source software.
- Mobile-first Android-compatible interface.
- Arabic RTL as the primary language.
- Never claim an unimplemented feature works.
- Preserve existing user data.
- Respect software and media licenses.

## 2. Start by inspecting the repository

Read:
AGENTS.md
CODEX.md
README.md
docs/PROJECT_OVERVIEW.md
docs/ARCHITECTURE.md
docs/FEATURES.md
docs/ROADMAP.md
docs/AI_POLICY.md
docs/VIDEO_ENGINE.md
docs/TESTING.md
docs/INSTALLATION.md
.agents/skills/ai-social-video-studio/SKILL.md

Inspect every existing Python module, template, JavaScript file and workflow.

Identify bugs before modifying architecture.

## 3. Deliver a complete application

Implement:

### Dashboard
- Arabic RTL dashboard.
- Create and manage projects.
- Project history.
- Video production status.
- Download center.

### Content studio
Support:
- Documentary.
- Storytelling.
- Education.
- Advertising.
- News explainers.
- Facts.
- Motivational content.
- Shorts and Reels.

Generate:
- Titles.
- Hooks.
- Arabic scripts.
- Scene plans.
- Narration text.
- Subtitles.
- Descriptions.
- Hashtags.

Use deterministic local logic and templates.
Do not pretend an LLM is running locally.

### Video editor
- Scene editor.
- Scene previews.
- Scene reordering.
- User media uploads.
- Timeline.
- Duration controls.
- Typography.
- Animated titles.
- Transition settings.
- Render presets.

### Video renderer
Use Python, Pillow, SVG and FFmpeg.

Implement:
- Multiple original scenes.
- Camera zoom.
- Pan.
- Parallax where supported.
- Animated text.
- Crossfades.
- Fade effects.
- Cinematic gradients.
- Visual overlays.
- Opening and closing sequences.
- User-provided media.
- Licensed local assets.

### Arabic audio
Evaluate local engines including:
- Piper.
- eSpeak NG.
- Other open-source local Arabic TTS engines.

Verify Arabic voice availability before claiming support.

Implement:
- Voice discovery.
- Voice selection.
- WAV generation.
- Narration synchronization.
- Audio mixing.
- Volume controls.
- Background music upload.
- Fade.
- Audio ducking.

If local Arabic TTS is unavailable, provide manual narration upload.

### Arabic subtitles
Implement:
- SRT generation.
- Arabic RTL.
- Connected Arabic glyphs.
- Font discovery.
- Burned-in subtitles.
- Subtitle styling.
- Timing adjustments.
- Preview.

### Export
Support:
- 9:16, 1080x1920.
- 16:9, 1920x1080.
- 1:1, 1080x1080.
- MP4.
- H.264.
- 30 FPS.
- Quality presets.
- ffprobe validation.

### Project persistence
Use SQLite.

Implement:
- Persistent projects.
- Persistent render jobs.
- Progress.
- Cancellation.
- Error handling.
- Retry.
- Recovery after restart.
- Output management.

### Android compatibility
Provide:
- Termux installation.
- Start script.
- Health check.
- Test script.
- Low-memory presets.
- Storage checks.
- Clear error messages.

### Security
Implement:
- Input validation.
- Upload restrictions.
- Safe file paths.
- Download restrictions.
- File size limits.
- Secure subprocess handling.
- No arbitrary command execution from user input.

## 4. Testing

Create pytest tests for:
- Projects.
- Scripts.
- Scenes.
- Arabic text.
- Subtitles.
- Audio.
- Rendering.
- Video dimensions.
- ffprobe validation.
- Job persistence.
- Uploads.
- Downloads.
- Invalid input.

Create an integration test that renders a short real MP4 and verifies the resulting file.

## 5. GitHub Actions

Implement workflows for:
- Python syntax.
- Unit tests.
- Integration tests.
- FFmpeg validation.
- Build verification.

Do not claim GitHub Actions provides permanent hosting.

## 6. Documentation

Update all existing documentation.

Add documentation for every new subsystem.

Keep FEATURES.md accurate.
Keep ROADMAP.md accurate.
Update CHANGELOG.md.

Document installation, limitations and resource requirements.

## 7. Implementation strategy

Work in logical stages.

Stage 1: Stabilize the existing application.
Stage 2: Improve the interface and project management.
Stage 3: Implement the rendering engine.
Stage 4: Implement subtitles.
Stage 5: Implement audio.
Stage 6: Implement export presets.
Stage 7: Implement persistent jobs.
Stage 8: Implement tests and CI.
Stage 9: Complete documentation.

Do not stop after writing a plan.

Implement real code, run tests, fix errors and continue.

If the task is too large for one session, finish a coherent working stage, commit it and clearly document the remaining tasks.

Never overwrite existing work blindly.

## 8. Final delivery

Report:
- Features implemented.
- Files changed.
- Tests executed.
- Test results.
- Known limitations.
- Remaining roadmap.
- How to run the application on Android.
- Commit references.

Do not mark unfinished work complete.

Start now.

## Mandatory final requirements

Before considering the project complete, also read and implement:
CODEX_FINAL_REQUIREMENTS.md

This file extends the master development specification.
All its completion gates and testing requirements are mandatory.

## Final autonomous completion mandate

The following documents are mandatory:
- COMPLETION_CONTRACT.md
- QUALITY_GATES.md
- FEATURE_REGISTRY.md
- AGENT_AUTONOMY.md
- RELEASE_CRITERIA.md
- CODEX_MASTER_MISSION.md

Execute the master mission, not merely summarize it.

Continue across coherent development stages.
Verify real functionality and preserve progress between sessions.
