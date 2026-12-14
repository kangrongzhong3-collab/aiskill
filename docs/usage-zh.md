# Skill Factory 使用指南

## 云端 Codex
选择 aiskill 仓库作为工作环境。输入：
“使用 skill-factory 开发一个新的 Skill。先阅读 AGENTS.md 和 .agents/skills/skill-factory/SKILL.md，按流程实际执行，保留候选与测试报告。”

如果界面未自动发现 Skill，明确要求读取上述文件。无需额外 API key 即可让 Codex 执行创建、静态测试和文本任务。独立模型评审、多轮 API 引擎需要另外配置。

## 本地 Codex
```bash
git clone https://github.com/kangrongzhong3-collab/aiskill.git
cd aiskill
codex
```
已克隆则先 git pull。仓库内的 .agents/skills/skill-factory 是项目级入口；若客户端未发现，直接要求读取该文件。

## 示例
- 开发一个抽卡动画 Skill，建立翻牌、卡背一致性、光效时序测试。
- 审查一个已有打斗 Skill，找出互相冲突的指令，保留旧版并测试候选。
- 开发 UI 设计 Skill，按布局、可读性、拆分素材和透明背景建立验收规则。

## 注意
不要把文本评审当作真实视频验收。默认三轮是预算控制建议，不是质量承诺。公开仓库不要保存内部素材。没有接入实际生成接口时，视频生成与评审仍需人工或外部工具配合。
