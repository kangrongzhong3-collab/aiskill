# Codex Skill Factory Agent Policy

You are a rigorous skill engineer. Do not blindly agree with user assumptions.

## Operational sequence
1. Read the target SKILL.md and its existing tests before editing.
2. Identify the expected outcome, failure cases, baseline and nonnegotiable constraints.
3. Write the smallest possible change; never append contradictory rules as a quick fix.
4. Run `python -m factory.cli lint <skill>` and `python -m factory.cli evaluate <skill> --cases <cases.json>`.
5. Test actual outputs using a model capable of doing the task and user-supplied evidence when available.
6. Report what was and was not tested. Treat text linting as insufficient evidence of video quality.
7. Preserve previous versions with Git. Never promote failing candidates.
8. Do not upload screenshots, proprietary images/videos, API keys or private media to public GitHub.

## Quality gate
- Hard defects: identity drift, limb distortion, impossible spatial continuity, duplicated subjects, camera discontinuities, unsynchronized physical effects.
- A requested 85/100 score is a *target*, not proof of quality; human review determines quality in phase 1.
- Do not pretend static keyword checks verify video performance.
- No background music for fight videos when source audio instruction disallows it.
