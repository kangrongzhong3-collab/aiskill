# AI Skill Factory / AI 技能工厂

Codex-oriented toolkit for creating, auditing, testing and iteratively improving reusable skills.

## 快速开始

在云端 Codex 选择本仓库，输入：

> 使用 skill-factory，阅读 AGENTS.md 和 .agents/skills/skill-factory/SKILL.md，开发我需要的 Skill，并实际执行测试、保留候选版本和报告。

本地使用：git clone 本仓库，进入 aiskill 目录后启动 Codex。详细说明见 [中文指南](docs/usage-zh.md)。

## Modules

| Module | Purpose |
|---|---|
| factory.cli | Scaffold, lint, static regression |
| factory.optimize | Generate or compare candidate |
| factory.evolve | Bounded API-driven text-output evaluation |
| factory.release | Validate recorded rendered-video reviews |
| .agents/skills/skill-factory | Codex controller |
| skills/fight-director | Example domain skill |

## Checks

Python 3.10+, standard library only.

```bash
python -m unittest discover -s tests -v
python -m factory.cli lint skills/fight-director/SKILL.md
python -m factory.cli evaluate skills/fight-director/SKILL.md --cases test_cases/fight_director.json
```

## Documentation

- [Candidate optimization](docs/optimization.md)
- [Multi-round evolution](docs/evolution.md)
- [Video review](docs/video-review.md)
- [中文使用指南](docs/usage-zh.md)

## Limitations and privacy

Static checks are not proof of actual quality. API mode requires credentials and model configuration; actual API calls and video rendering have not been validated by the repository unit tests. Codex-only mode does not guarantee independent judging. No direct video generation or video inspection integration, no automatic release, and no third-party optimizer integration. The repository is public; keep confidential media, keys, and private feedback outside tracked files.
