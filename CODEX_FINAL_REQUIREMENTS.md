# FINAL PRODUCT COMPLETION REQUIREMENTS

This file extends CODEX_TASK.md.
It does not replace any previous requirement.

The objective is to deliver a genuinely usable social video production studio, not a demonstration interface.

## 1. Professional content pipeline

Implement a complete pipeline:

Topic
→ Content brief
→ Research notes
→ Script
→ Storyboard
→ Scene descriptions
→ Media selection
→ Narration
→ Subtitles
→ Timeline
→ Rendering
→ Quality assurance
→ Export package

Every stage must produce persistent, editable data.

## 2. Storyboard system

Each scene must have:
- Scene number.
- Narration.
- Visual description.
- Media source.
- Duration.
- Camera movement.
- Transition.
- Subtitle.
- Background audio settings.

Allow editing, deleting, duplicating and reordering scenes.

## 3. Media management

Support:
- User image uploads.
- User video uploads.
- Local audio uploads.
- Asset previews.
- Asset metadata.
- License information.
- Source attribution.
- Media replacement.

Never use unlicensed assets.

## 4. Actual video editing

Implement a functional timeline.

Allow:
- Changing scene duration.
- Reordering scenes.
- Adding transitions.
- Adjusting text.
- Adjusting audio.
- Changing subtitle timing.
- Selecting aspect ratio.
- Previewing the edited result.

Do not create controls that do nothing.

## 5. Professional motion graphics

Implement:
- Animated opening.
- Animated ending.
- Scene transitions.
- Camera movement.
- Layered compositions.
- Animated typography.
- Lower thirds.
- Section titles.
- Background animation.
- Cinematic overlays.

Provide configurable templates.

## 6. Audio production

Implement a local audio subsystem.

Detect available TTS engines and Arabic voices.

Support manual voice recordings if no suitable Arabic TTS exists.

Implement:
- Audio trimming.
- Narration synchronization.
- Background music.
- Volume mixing.
- Fade in/out.
- Audio ducking.
- Audio normalization.
- Audio stream verification.

Never claim an Arabic voice exists without testing it.

## 7. Subtitle editor

Implement:
- Arabic connected glyphs.
- RTL.
- Font selection.
- Positioning.
- Timing.
- Line wrapping.
- Background.
- Outline.
- Shadow.
- Burn-in rendering.
- SRT download.

Test Arabic rendering visually.

## 8. Content quality assurance

Implement local validation for:
- Empty scenes.
- Repeated scene content.
- Missing narration.
- Subtitle timing.
- Excessive text.
- Invalid duration.
- Missing media.
- Missing audio.
- Invalid aspect ratio.

Generate a project quality report.

For factual content, distinguish verified references from generated script text.
Never fabricate citations.

## 9. Export profiles

Implement:
- TikTok vertical.
- Instagram Reels vertical.
- YouTube Shorts vertical.
- YouTube landscape.
- Square social video.

Use configurable encoding profiles.

Verify:
- Resolution.
- Frame rate.
- Video codec.
- Audio codec.
- Duration.
- File integrity.

## 10. Reliability

Implement:
- Autosave.
- Project recovery.
- Persistent jobs.
- Rendering progress.
- Cancellation.
- Retry.
- Error logs.
- Storage checks.
- Resource checks.
- Cleanup controls.

Never delete user projects during cleanup.

## 11. User experience

Add:
- First-run setup.
- Helpful empty states.
- Progress indicators.
- Error messages in Arabic.
- Confirmation before destructive actions.
- Responsive editor.
- Download history.
- Project duplication.

## 12. Testing

Create an end-to-end test:

1. Create project.
2. Generate script.
3. Generate storyboard.
4. Create multiple scenes.
5. Generate subtitles.
6. Render a real MP4.
7. Validate video with ffprobe.
8. Verify subtitles.
9. Verify audio when enabled.
10. Verify downloadable output.
11. Restart application.
12. Verify project persistence.

Tests must not require external AI APIs.

## 13. Performance

Account for Android hardware limitations.

Provide:
- Draft quality.
- Standard quality.
- High quality.
- Preview rendering.
- Final rendering.
- Memory-aware processing.
- Storage monitoring.
- Render progress.

Avoid loading all video frames into memory.

## 14. Product completion gate

A feature is complete only when:
- It has working implementation.
- Its UI is connected.
- Errors are handled.
- Automated tests exist where applicable.
- Documentation is updated.

Maintain separate statuses:
IMPLEMENTED
TESTED
PARTIAL
BLOCKED
PLANNED

Do not mark BLOCKED features as complete.

## 15. Final audit

Before declaring completion:
- Review every roadmap item.
- Review every UI control.
- Review every API route.
- Review every dependency.
- Review all tests.
- Review security.
- Review mobile compatibility.
- Review zero-API compliance.
- Review documentation.

Create a final completion report.

If full completion is impossible in the current environment, commit the completed work and explicitly list every remaining item.

Do not stop after writing another plan.
Continue implementing actual code.

## Final completion contract

Also follow:
- COMPLETION_CONTRACT.md
- QUALITY_GATES.md
- FEATURE_REGISTRY.md
- AGENT_AUTONOMY.md
- RELEASE_CRITERIA.md
- CODEX_MASTER_MISSION.md

These are mandatory acceptance requirements.
