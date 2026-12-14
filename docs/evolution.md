# 多轮优化（实验版）

设置 OPENAI_API_KEY、SKILL_FACTORY_MODEL、SKILL_FACTORY_JUDGE_MODEL。建议评审模型与执行模型不同。模型调用可能收费，且任务和反馈会发送至配置的服务。不要提交敏感内容。

```bash
python -m factory.evolve skills/fight-director/SKILL.md --feedback feedback/example.json --cases test_cases/fight_director.json --tasks test_cases/fight_tasks.json --output experiments/evo-001 --rounds 3
```

每轮生成一个候选，静态检查通过后执行任务并独立评分。拒绝硬性失败、单项明显退化或总分提升不足的候选。连续两轮无提升停止，最多五轮。默认三个任务、三轮最多27次模型调用。保存每轮报告与最佳候选，不自动覆盖原版。

限制：评审是单次模型评分，不保证客观；测试任务会被反馈用于优化，不能作为独立留出测试。最终必须另用未参与优化的任务和真实视频人工验收。未接入视频生成服务。API 实际调用需用户配置后验证。
