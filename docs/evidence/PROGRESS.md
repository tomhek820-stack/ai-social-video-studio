# Development Progress Ledger

## Session record — 2026-12-05 continuation 3

- Repository: tomhek820-stack/ai-social-video-studio
- Working branch: codex/mission-foundation
- Branch head inspected at session start: 1058eb3202e71e28188470d17572ef1b8dddb877
- Previous remote GitHub PR #1 remains OPEN and DRAFT against main; no merge or release declaration was made.
- No local checkout is available in this execution environment; local `git status` cannot be queried. Remote branch refs, commit history, PR metadata and GitHub Actions were inspected.
- Latest completed application CI inspected: run 47518750768 — SUCCESS; Python compilation passed and 54 tests passed in 49.865 seconds. The test `test_available_local_font_families_are_discovered_and_change_preview_when_present` passed.
- Existing local subtitle font-family code is now verified: `/api/fonts` lists installed families only; the scene editor saves the selected family; renderer falls back to an available local font; quality validation rejects unsupported family IDs.
- Browser CI failure root cause: urllib raises HTTP 503 as `HTTPError`, so the previous readiness loop never accepted the degraded-health response. Fixed in commit 6edcc24a8f8e8de4a7d618d558d557ae1401718a.
- Browser setup then failed because it attempted to call `openProject` as a page-global function. Fixed in commit 1058eb3202e71e28188470d17572ef1b8dddb877 by opening the seeded project through the actual dashboard button and ensuring failed setup closes Playwright resources.
- Added browser interaction tests in commit d1399e545b22a1958ba78762c840fe202ecd8bcf for font-family persistence and a real project ZIP download. Latest browser runs for the new harness are pending at the time of this update; no browser pass is claimed.
- Documentation updates in this commit: font selection is reflected in the feature registry, feature status table, roadmap and changelog. Arabic visual QA on an Android device remains pending.

## Current implementation state

- Local font-family selection: IMPLEMENTED and unit/preview TESTED; browser persistence test pending.
- Mobile browser drag/drop and keyboard reorder: wired; browser CI pending.
- Project ZIP download: route exists and browser download test pending.
- Subtitle Arabic shaping/readability and safe-area visual QA: pending human Android review.
- The next implementation task after browser CI is resolved: add a distinct, independently tested kinetic title entrance beyond slide-up/fade/pop-in/typewriter, then verify motion by comparing frames extracted from a real MP4.
- Do not claim Beta/Stable, natural Arabic TTS, or Android visual QA without corresponding evidence.

---


## Session record — 2026-12-05 continuation 2

- Repository: tomhek820-stack/ai-social-video-studio
- Working branch: codex/mission-foundation
- Branch head before this progress update: b8eb7fffc41f0d02d64595d7fae2361e3909cfe2
- Latest tested application/UI commit: a9897c9da417bde974955bc4e254944eca6b05f7
- Latest complete CI: run 47517808087 — SUCCESS; 50 tests passed in 61.631 seconds; Python compilation passed.
- The successful run covers the current code changes for Arabic typewriter/pop-in titles, subtitle shadow blur, optional complete media-library ZIP export/import, UI export link assertions, plus all prior rendering/audio/restart/SVG/parallax tests.
- Current PR #1 is OPEN and DRAFT against main. GitHub reported mergeable=true but mergeable_state=unstable; do not merge or call this a release.
- Remote compare at the beginning of this continuation: 503 commits ahead and 4 behind main (diverged). The four main-only commits remain previously identified add/revert logging-file commits. The current compare and PR state must be rechecked before any merge.
- No local checkout/worktree is exposed in this session, so local git status cannot be queried. GitHub branch refs, compare metadata, PR state and Actions evidence were inspected remotely.

## Implemented and verified in this continuation

- Added an Arabic right-to-left typewriter title reveal using a full-frame FFmpeg geq alpha mask. This avoids variable frame dimensions and preserves a stable overlay canvas. A real MP4 test extracts early/settled frames and verifies the reveal changes over time then stabilizes.
- Verified the previously added spring-like pop-in title motion with a real MP4 frame-motion test.
- Added a per-scene subtitle shadow blur slider (0–12), saved through the existing scene update/rerender path, bounded in quality validation and rendered through a blurred transparent Pillow layer.
- Added preview pixel-difference coverage for subtitle shadow, invalid-value validation and shadow settings in the real MP4 integration render.
- Added a second project ZIP action to include all validated media-library assets, including assets not assigned to scenes. Existing used-assets-only ZIP remains the default.
- Full-library export includes sidecar attribution metadata and rejects unsafe paths/symlinks; archive limits are 100 entries and 250MB to match import limits. Import restores unreferenced assets and their metadata.
- Added integration tests for unreferenced media export/import and UI link presence.
- Updated README, project overview, architecture, video engine, user guide, feature statuses, feature registry, roadmap, changelog, testing strategy and release report.

## CI evidence and failures corrected

- Run 47517808087, commit a9897c9da417bde974955bc4e254944eca6b05f7: SUCCESS; 50 tests passed in 61.631 seconds.
  - test_arabic_typewriter_title_reveals_right_to_left_in_real_mp4 — PASS.
  - test_pop_in_title_animation_moves_then_settles_in_real_mp4 — PASS.
  - test_subtitle_shadow_changes_the_actual_preview_pixels — PASS.
  - test_subtitle_style_values_are_validated — PASS.
  - test_project_zip_can_include_unreferenced_media_library_assets — PASS.
  - Real MP4 render/ffprobe, local Arabic eSpeak WAV/mixing, SVG overlay/parallax frame checks, project restart recovery, video backgrounds, crossfades, export presets and existing security tests — PASS.
- Run 47517730716, commit bbfef9344218ca1962cfc360054ca959281a25c6: SUCCESS; 50 tests passed in 60.953 seconds; includes full media-library ZIP roundtrip. The final UI assertion was added in a9897c9 and passed in run 47517808087.
- Run 47517471867, commit 5df1ffd9cc468b52d3220cfdcd78dfb2264508ad: SUCCESS; 49 tests passed in 61.625 seconds; subtitle shadow preview and validation passed.
- Run 47517005912, commit 26997122bc51a675c24005c9b1bf7dc8f8d15111: SUCCESS; 48 tests passed in 62.215 seconds; Arabic typewriter real MP4 reveal passed.
- Earlier typewriter runs failed because title_y was not initialized and FFmpeg crop does not support the attempted eval option. Fixed by initializing title_y for all modes and replacing dynamic crop with a stable full-frame geq alpha mask. Subsequent 48-test and 50-test runs passed.
- Subtitle shadow runs initially exposed a missing default in the quality-validation fallback dictionary and a test that did not reset an intentionally invalid shadow value. Both were fixed; the subsequent 49-test and 50-test runs passed.
- The first media-library archive test run exposed a missing test-only zipfile import. Added it; final run 47517808087 passed.

## Remaining incomplete / blocked work

- Human visual review of Arabic RTL subtitle readability, safe areas, font shaping and title animation on a real Android device.
- Human browser/device verification of timeline drag/drop, keyboard/touch interaction, settings persistence and actual browser downloads.
- Subtitle font-family selection remains open; shadow blur is now implemented and tested. Android visual QA remains manual.
- Advanced kinetic typography and richer multi-layer motion graphics beyond the tested title modes and SVG parallax.
- Android/Termux performance, low-memory rendering and device restart validation.
- Download retention policies and broader storage management.
- Dedicated onboarding and cross-device preferences.
- Public authentication/multi-user hosting; app remains localhost-only and should not be exposed publicly.
- Photorealistic AI footage and hosted cloud rendering are intentionally outside the no-external-API mission.

## Exact next action

1. Inspect the newest Actions run triggered by the documentation/progress commits and repair any issue.
2. Implement the next feasible incomplete editor feature: local font-family selection using only discovered, locally installed Arabic-capable fonts (no remote font downloads), with graceful fallback and tests for missing fonts.
3. Continue with browser interaction QA using a reproducible local browser runner if it can be added without hosted services; otherwise preserve manual Android/browser QA as open.
4. Do not claim Android visual QA, natural human-quality TTS, Beta or Stable without corresponding evidence.


## Session record — 2026-12-05 continuation

- Repository: tomhek820-stack/ai-social-video-studio
- Working branch: codex/mission-foundation
- Branch head immediately before this ledger update: df5885dde0f31e2f0298b5e9bc7a233cc131acd1
- Latest application-code commit verified by CI: ee0a3889e1805ddd2cecfe7e651f542fda3e6267
- Latest successful application-code CI: run 47444026301 — SUCCESS; compilation passed and 46 tests passed in 47.711 seconds.
- PR #1 remains OPEN and DRAFT, base main. Last GitHub comparison reported mergeable=true and mergeable_state=unstable while checks were updating.
- Remote comparison: branch is 462 commits ahead and 4 behind main. The four main-only commits are add/revert commits from staging logging files on the default branch; the final main tree has those accidental files removed.
- No local checkout/worktree is exposed to this session. A local git status cannot be run; remote refs, commit history, PR and branch comparison were inspected through GitHub.

## Implemented and tested in this continuation

- Optional local Arabic text-to-speech through eSpeak NG: discover an installed Arabic voice, synthesize an actual WAV locally, verify stream/duration with ffprobe, save the file and metadata to the media library, preview/download it, and select the generated asset directly in the narration mixer.
- Verified actual Arabic WAV generation and mixing into a real MP4; no external API, service or API key is involved. The voice is synthetic and may sound robotic; user-recorded narration remains supported.
- Fixed the production-history audio mixer so it appends to the selected history-card panel rather than always attaching to the global notice element.
- Added per-scene Arabic subtitle controls for white/yellow/cyan text, font size, background opacity and outline width; project validation rejects unsupported values and the settings are persisted by scene save/rerender.
- Added a safe, dependency-free SVG primitive overlay renderer and editor field. Supported primitives: rect, circle, ellipse, line, polygon and polyline. The parser rejects DTD/entities, scripts, external resources, unsupported elements/attributes, invalid colors and malformed geometry.
- SVG overlays are composited into scene previews and final MP4 renders. CI extracts an encoded MP4 frame and verifies the SVG artwork survives FFmpeg encoding.
- Added a two-layer parallax camera mode: background slow zoom and independently translated/scaled transparent SVG foreground. The mode requires an SVG layer and is rejected if that layer is missing.
- Verified actual parallax motion by extracting two frames from a real MP4 and checking that the foreground bounding box changes between timestamps.
- Extended safe temporary cleanup to remove generated vector_*.png frames while preserving final MP4s, project data and original uploads.
- Added isolated STUDIO_DB, STUDIO_OUT and STUDIO_UPLOADS configuration.
- Added a real two-process application restart test: the second process imports the app, runs startup recovery, preserves the saved project and uploaded media, and marks an in-flight job as an explicit recovery error.
- Documentation updated: README, project overview, architecture, installation, user guide, video engine, API, testing strategy, features, feature registry, roadmap, changelog, release report and progress ledger.

## CI evidence

- Run 47444026301, application-code commit ee0a3889e1805ddd2cecfe7e651f542fda3e6267: SUCCESS, 46 tests passed in 47.711 seconds. Includes:
  - test_full_app_process_restart_recovers_jobs_and_preserves_project_media — PASS.
  - SVG parser/security rejection and preview pixel tests — PASS.
  - test_real_mp4_render_and_probe — PASS, including extraction and pixel check of the SVG overlay in the final MP4.
  - test_parallax_foreground_moves_independently_in_real_mp4 — PASS; two encoded frames have different SVG foreground bounds.
  - test_storage_cleanup_removes_only_known_temporary_render_files — PASS, including vector PNG cleanup and final-output preservation.
  - Local eSpeak Arabic WAV synthesis and direct audio-mixer integration — PASS.
  - Subtitle styling, FFmpeg rendering, crossfades, camera movement, quality profiles, video backgrounds, job persistence, cancellation, uploads/download security and CLI — PASS.
- Run 47443743353, commit a6c773969b21f4981c6c602215e6525e80f92daf: SUCCESS, 46 tests passed in 46.713 seconds; includes the first actual parallax MP4 frame-motion assertion.
- Runs 47443821681/47443828944 failed because a test-only change switched the foreground color mask to magenta, which was not reliably detected after YUV420 encoding. Restored the previously verified red mask in commit ee0a3889e1805ddd2cecfe7e651f542fda3e6267; run 47444026301 then passed all 46 tests.
- Earlier process-restart test run 47442792973 failed because sys was not imported. Fixed in commit 4f61a70a1be71f739f8b0a6b08388a77b29bc119; the subsequent 44-test run 47443052461 passed.
- Run 47442274451: SUCCESS, 41 tests passed; run 47442237535: SUCCESS, 41 tests passed.
- Earlier feature evidence remains recorded in FEATURE_REGISTRY.md and docs/TESTING.md for video backgrounds, crossfades, animated titles, rerender, cancellation, log rotation and safe cleanup.

## Current incomplete / blocked items

- Human visual review of Arabic RTL subtitle readability, font rendering and safe areas on an actual Android device.
- Human browser/device verification of timeline drag/drop, keyboard/touch interaction and localStorage preferences on Android.
- Subtitle font-family selection and shadow controls; current per-scene color/size/panel/outline/position controls are tested.
- Advanced kinetic typography and richer layered motion graphics. Full SVG paths, text, filters, transforms and image embedding are not supported; only the safe primitive subset is implemented.
- Natural human-quality Arabic TTS; optional eSpeak NG speech is synthetic. Manual narration upload is supported.
- Android/Termux performance and low-memory rendering validation.
- Download retention policies and broader storage management beyond safe temporary-intermediate cleanup.
- Public authentication/multi-user hosting. The app remains localhost-only and should not be exposed publicly.

## Exact next action

1. Inspect the newest GitHub Actions runs after the documentation updates and repair any failures.
2. Continue with advanced kinetic typography: add at least one independent title animation beyond slide-up/fade/static, and verify its motion in an actual MP4 by comparing extracted frames.
3. Continue with browser/device interaction verification only where a reproducible local runtime can be added without a hosted service; otherwise keep manual Android review explicitly open.
4. Do not claim Android visual QA, natural Arabic TTS, Beta or Stable without the corresponding device/human evidence.
