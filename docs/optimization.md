# 第二阶段：候选版本优化

## Codex 模式（无需额外 API key）
让 Codex 读取 AGENTS.md、原 Skill、失败反馈和测试集，创建独立候选文件，不修改原 Skill。
然后执行：

```bash
python -m factory.optimize skills/fight-director/SKILL.md --feedback feedback/example.json --cases test_cases/fight_director.json --candidate candidate.md --output experiments/run-001
```

## API 模式
设置 OPENAI_API_KEY 和 SKILL_FACTORY_MODEL 环境变量。可选 SKILL_FACTORY_BASE_URL 指向可信兼容接口。不要提交密钥。省略 --candidate 即调用模型生成候选。调用可能产生费用；反馈会发送到配置的模型服务。不要使用敏感素材。

## 验收
report.json 记录旧版、新版、回归和格式问题。eligible_for_review 仅表示静态门槛通过。实际生成同一组视频，盲评角色、动作、镜头、空间和音频，再人工决定是否合并。当前不自动调用 Seedance，不自动评估视频，不自动合并，也未集成第三方优化框架。

## 迭代
每轮使用新 experiments 目录；记录失败原因，避免针对单个样本过拟合。至少保留一组不提供给候选生成器的独立人工测试案例。
