# QUALITY GATES

No release can be declared complete until all applicable gates pass.

## GATE 1 — APPLICATION
- Application starts.
- Dashboard loads.
- Arabic RTL works.
- Mobile layout works.
- Navigation works.
- All visible controls perform real actions.
- Errors are displayed clearly.

## GATE 2 — PROJECT MANAGEMENT
- Create project.
- Edit project.
- Duplicate project.
- Delete project with confirmation.
- Save automatically.
- Restore after restart.
- Preserve user media.

## GATE 3 — CONTENT PRODUCTION
- Topic input.
- Content type selection.
- Arabic title.
- Opening hook.
- Full script.
- Scene planning.
- Narration text.
- Video description.
- Hashtags.
- Script editing.

Content generation must be honest about its template-based or local algorithmic nature.

## GATE 4 — STORYBOARD
- Multiple scenes.
- Different scene descriptions.
- Reordering.
- Duplication.
- Deletion.
- Duration editing.
- Visual descriptions.
- Narration synchronization.
- Persistent storage.

## GATE 5 — MEDIA
- Upload images.
- Upload video.
- Upload audio.
- Preview assets.
- Replace assets.
- Validate file types.
- Validate file sizes.
- Prevent unsafe file access.
- Track licensing and attribution.

## GATE 6 — VIDEO RENDERING
- Real MP4 output.
- Multiple scenes.
- Actual moving frames.
- Camera movement.
- Transitions.
- Animated titles.
- Proper aspect ratio.
- No accidental black frames.
- No missing scene clips.
- No corrupt output.

Test real rendering using FFmpeg.

## GATE 7 — AUDIO
- Local engine detection.
- Arabic voice availability detection.
- Narration file generation when supported.
- Manual audio upload.
- Audio trimming.
- Mixing.
- Volume control.
- Fade effects.
- Audio synchronization.
- Audio stream verification.

Never claim Arabic TTS works unless a real Arabic voice is tested.

## GATE 8 — SUBTITLES
- SRT generation.
- Valid timestamps.
- Arabic RTL.
- Connected Arabic glyphs.
- Line wrapping.
- Style settings.
- Burn-in.
- Subtitle preview.
- Download.

Verify actual rendered subtitles.

## GATE 9 — EXPORT
- Vertical 9:16.
- Landscape 16:9.
- Square 1:1.
- MP4.
- H.264.
- Configurable quality.
- Configurable frame rate.
- Audio verification.
- ffprobe validation.

## GATE 10 — RELIABILITY
- SQLite persistence.
- Job progress.
- Cancellation.
- Retry.
- Error recovery.
- Restart recovery.
- Safe output management.
- Storage monitoring.

## GATE 11 — SECURITY
- Input validation.
- Secure file handling.
- Safe subprocess arguments.
- Upload limits.
- Download restrictions.
- No path traversal.
- No exposed secrets.
- No unsafe public debug server.

## GATE 12 — TESTING
- Unit tests.
- Integration tests.
- End-to-end tests.
- Arabic text tests.
- Actual short video render.
- Actual subtitle test.
- Audio test where supported.
- Persistence test.
- Security tests.

## GATE 13 — DOCUMENTATION
- Installation.
- Architecture.
- User manual.
- Developer manual.
- API routes.
- Configuration.
- Dependencies.
- Limitations.
- Troubleshooting.
- Testing.
- Release notes.

## GATE 14 — RELEASE
- All applicable gates reviewed.
- Known failures disclosed.
- No misleading feature status.
- Clean Git changes.
- CI results checked.
- Release report generated.

A failed gate must never be silently marked successful.
