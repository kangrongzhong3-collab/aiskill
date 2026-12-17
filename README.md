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
| skills/fight-director | Modular animation director |

## 打斗导演的安装和维护

安装时复制整个 `skills/fight-director/`，保留入口旁的 `references/`。仅复制 SKILL.md 会缺少详细规则。使用 `$fight-director` 指定入口，避免和其他同类 Skill 同时触发。离线示例为“使用本地 fight-director，离线模式，继续下一镜”。此模式不检查 GitHub，仍需可用的模型。联网核验不会改写本地副本。

入口中的 `- [任务](references/name.md)` 每行对应一个模块，文件名用小写英文、数字、下划线或连字符。运行时按需读取。维护时用下方命令检查整个目录。lint 检查入口及引用是否可读，evaluate 汇总各模块做文本回归。required_lines 对指定的关键规则做整行匹配，改写这些规则时需复核对应测试。optimize 和 evolve 读取独立展开的快照用于实验，实验结果须人工复核后再分回相应模块。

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

## 离线版本与镜头预检

在可信的仓库副本中运行以下命令。它们不访问网络，面向已安装的 fight-director。status 比较本地安装与工作树的内容指纹，包括尚未提交的修改。要同步远端版本，先确认当前工作树与目标提交一致。

```bash
python -m factory.sync status
python -m factory.sync apply
python -m factory.sync rollback BACKUP_ID
```

apply 验证规则和测试后替换整个安装目录，旧目录保存在 Codex 主目录下的 fight-director-backups。保留返回的备份编号以便回滚。部署时避免并发写入。普通替换异常会恢复旧目录，进程被强制终止时应检查备份中的 previous。重新加载 Skill 后生效。

lint 分别检查入口和每个模块的长度，合计超过 30000 字符仅提醒。冲突检查只覆盖部分明确中文指令，无法证明所有规则相容。镜头难度 D1–D5 和特效强度 L1–L5 各自独立。
