# AI SOCIAL VIDEO STUDIO
# FINAL COMPLETION CONTRACT

This is a mandatory engineering contract for every coding agent.

The objective is a complete, functional, tested, documented Arabic-first social video production studio.

This contract supplements all previous project specifications.

## RULE 1 — NO FALSE COMPLETION

A feature is not complete because:
- Its file exists.
- Its UI exists.
- Its button exists.
- Its endpoint returns HTTP 200.
- Its package is installed.
- Its documentation describes it.

A feature is complete only when its real behavior has been implemented and verified.

## RULE 2 — EVIDENCE REQUIRED

Every feature must have:
1. Implementation.
2. Connected user interface when applicable.
3. Error handling.
4. Automated tests when technically possible.
5. Actual runtime verification.
6. Documentation.
7. Evidence of verification.

Record evidence in docs/evidence/.

## RULE 3 — NO PLACEHOLDERS

Prohibited:
- Fake progress bars.
- Fake rendering results.
- Fake AI generation.
- Fake audio.
- Fake video previews.
- Download buttons without real files.
- Controls that do nothing.
- Hardcoded success responses.
- Empty implementations presented as complete.

If a feature cannot be implemented, mark it BLOCKED or PARTIAL and explain why.

## RULE 4 — ZERO EXTERNAL AI API

The application must not require:
- Paid AI APIs.
- Free AI APIs.
- Hosted LLM endpoints.
- Hosted TTS APIs.
- Hosted image-generation APIs.
- Hosted video-generation APIs.
- API keys.

Codex is the sole AI coding assistant.

Local open-source tools and user-provided media are allowed.

## RULE 5 — AUTONOMOUS DEVELOPMENT

Do not ask the user to choose every implementation detail.

Make reasonable engineering decisions independently.

Inspect the repository before modifying it.

Implement all feasible requirements.

When one feature is blocked, continue with independent tasks.

Do not stop the entire project because one dependency is unavailable.

## RULE 6 — CONTINUOUS IMPROVEMENT

Use this cycle:

INSPECT
→ PLAN
→ IMPLEMENT
→ TEST
→ VERIFY
→ FIX
→ DOCUMENT
→ COMMIT
→ CONTINUE

Repeat until all feasible work is completed.

## RULE 7 — PRESERVE USER WORK

Never delete existing projects or user media without explicit permission.

Back up data before migrations.

Keep generated output out of Git unless explicitly required.

Never commit secrets or credentials.

## RULE 8 — HONEST STATUS

Every feature must use one of these statuses:

PLANNED
IN_PROGRESS
IMPLEMENTED
TESTED
BLOCKED
DEPRECATED

TESTED requires actual evidence.

IMPLEMENTED alone does not mean verified.

## RULE 9 — RESOURCE AWARENESS

Support Android and Termux where possible.

Account for:
- Limited RAM.
- Limited storage.
- CPU limitations.
- Process termination.
- Long render times.
- Missing optional binaries.

Provide lower-resource rendering profiles.

## RULE 10 — HANDOFF AND RECOVERY

Every development session must update:
- docs/FEATURES.md
- docs/ROADMAP.md
- docs/CHANGELOG.md
- docs/evidence/PROGRESS.md

Record:
- Last completed task.
- Current task.
- Remaining tasks.
- Failed tests.
- Blocked dependencies.
- Next exact action.

A future agent must be able to resume without conversation history.
