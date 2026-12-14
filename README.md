# AI Skill Factory

An auditable, test-first Skill authoring toolkit for Codex, focused on creative-production skills.

## Quick start

Requires Python 3.10+. No third-party dependencies for the baseline tool.

```bash
python -m factory.cli create demo-fight --description "Direct a two-character fantasy fight"
python -m factory.cli lint skills/demo-fight/SKILL.md
python -m factory.cli evaluate skills/demo-fight/SKILL.md --cases test_cases/fight_director.json
python -m unittest discover -s tests -v
```

The generator creates a **draft**, not a verified skill. Evaluations are deterministic textual checks only; they do not judge generated video quality. For actual fight-video verification attach human/video-review findings to test cases. Do not merge drafts without evaluation.

## Workflow

1. Define desired results and failure modes.
2. Generate or revise the SKILL.md draft.
3. Check metadata, contradictions, and deterministic regression cases.
4. Run the skill in Codex and collect real outputs.
5. Record observed failures and compare candidate vs baseline.
6. Promote only after passing hard gates and human review; revert if regressions occur.

## Structure

- `factory/`: CLI and basic static evaluator
- `skills/`: generated skills and reusable design guidance
- `test_cases/`: objective regression cases
- `feedback/`: example feedback format, no confidential media
- `tests/`: executable smoke tests
- `AGENTS.md`: instructions for Codex
- `.github/workflows/`: automatic checks

## Privacy

This repository is public. Do not commit proprietary media, confidential briefs, API keys, personal records, or unlicensed source assets. Use local private storage for videos and screenshots.

## Roadmap

Real image/video review, external optimizer integrations (after compatibility and license checks), controlled promotion, and historical failure ingestion are **not implemented** in this baseline.
