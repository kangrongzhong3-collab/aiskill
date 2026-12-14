# 成片验收（半自动）

1. 在本地创建未参与优化的独立测试任务，保存在 private_media/，不要提交公开仓库。
2. 使用相同参考素材、生成器版本、时长、参数和尽可能一致的随机种子分别生成 baseline 与 candidate 成片。建议每个任务多次采样，盲评后汇总；当前工具仅接收每个版本每个任务一条汇总记录。
3. 将实际视频交给具备视频理解能力的模型或人工评审。记录具体时间段、动作、镜头和可见证据。无法确认的维度不得虚构分数。未完成评审不得发布。
4. 使用 feedback/video-review.example.json 作为格式示例（不是实测结果）。计算 Skill 文件 SHA256，填入 skill_sha256。required.json 为独立任务 ID 字符串数组。
5. 运行：
```bash
python -m factory.release --baseline skills/fight-director/SKILL.md --candidate experiments/evo-001/best_skill.md --reviews private_media/reviews.json --required private_media/required.json --output private_media/release-report.json
```
6. 仅当报告通过且人工复核同意后，使用独立 Git 分支提交候选版本，保留原始 commit SHA 供回滚。

## 评分
动作25、镜头20、人物15、空间15、打击10、特效10、音频5。每项0-100。候选每个任务至少85分，不能出现严重缺陷、总分退化或单项下降超过5分。评分是初始建议，不是客观质量证明。

严重缺陷包括角色互换、明显肢体变形、不可解释的空间跳变、攻击与受击因果错误、音画严重错位。每个缺陷记录时间段和证据。评审不应看到候选版本身份（盲评结束后再绑定哈希）。

工具只验证提交的评审记录和比较门槛，不读取视频、不调用生成器、不验证评审真实性、不自动发布。实际视频、敏感素材、评审原始数据应留在本地或私有仓库。
