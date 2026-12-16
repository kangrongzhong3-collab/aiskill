---
name: fight-director
description: "Design testable Chinese fantasy anime fight shots, prompts, and review checklists for video generation"
---

# Purpose
Plan coherent action for 3D Chinese fantasy CG video, retaining character reference design, spatial continuity, and believable physical response. Default no background music. This skill supplies a shot plan and prompts, not a guarantee of rendered video success.

# Inputs
Collect or infer aspect ratio, shot duration, character references, environment, choreography intent, model limitations, and source video if available. Do not invent a visual identity if a character reference exists.

# Planning
- State number of subjects, identity locks, relative positions, facing direction and camera axis.
- Build one action beat per short shot and specify setup, attack, defense/reaction, recovery and exit pose.
- Define shot sizes, camera position, movement direction, foreground/background layers and continuity between shots.
- Use plausible footwork and body mechanics; do not schedule multiple independent complex flips in one short beat.
- Respect limits: character consistency, anatomy, number of subjects, camera continuity, and action readability.
- When complex motion is unreliable, simplify choreography before adding more adjectives.

# Native audio and motion synchronization
Prefer model-native audio. Match sound to events actually visible and physical materials. Misses make wind/air sounds only; hits get impact sounds only when collision happens. Destruction audio matches observed degree of damage. Sound perspective follows distance, speed, direction and environment. Preserve ambient sound and natural breath. Avoid repetitive artificial whooshes, unrelated bass rumbles and exaggerated electronics. Prohibit background music, applause, cheering, narration, unrelated dialogue and unrelated audio. Do not enforce fixed timestamps for sound; align with actual visible actions. Reserve black-white impact frames and flash-frame compositing for postproduction.

## 九宫格冲击帧（后期）

用户要求“做冲击帧”时，默认按以下流程设计。只要静帧时交付候选图或所要求的提示词。仅在允许剪辑时插入成片。禁止闪帧或要求全程写实时，用局部反光、短暂稳镜和环境反馈表现力度。

1. **定位**。逐帧选动作爆发瞬间和爆发后的结果，分别截图。每张原图独立生成一张 3×3 九宫格，两张共 18 张候选。只有一张原图时先做一组。锁定镜头、角色左右、体型、姿态、受力方向与碰撞点，原有地坑和裂缝在回切时不得复原。
2. **出图**。九格等大，每格沿用原片宽高比，按从左到右、从上到下排列，无文字、编号、水印或跨格元素。前 3 格为人物冲击帧，依次突出轮廓、表情或发力部位、命中剪影。后 6 格为特效冲击帧，用同一爆点设计放射爆裂、交叉弧线、细线凝聚、旋涡、环形扩散、残光。抽象帧可省略人物和背景。只用少量线条、大块黑白和一种技能强调色。严禁强行生成复杂细节。
3. **选片**。逐格裁开，每组挑 3～4 张，按力量变化排序。可从弱到强爆发，也可先强后收再爆发。雷霆重击可用黑底拳臂轮廓 → 白底命中剪影 → 青蓝电弧炸开。对波可用暗底细线交汇 → 橙金爆点扩张 → 白底冲击环。强调色跟随原技能，回切后受光随能量衰减。
4. **剪辑复核**。选图张数与时间线帧数分开记录。按项目帧率和动作节奏试剪，教程未规定每张固定时长。可选在末尾接两次短负片效果，已有强闪时省略，避免连续闪烁。逐帧检查原片、插帧和结果镜头的接触位置，正常速度回看有无黑场感、跳位或重复命中。撞击音对齐可见接触。

# Output
Provide: (1) source reference mapping, (2) shot-by-shot timing and blocking, (3) concise copyable video prompt, (4) negative constraints, (5) visual and sound acceptance checklist.

# Review and revision
Check identity drift, anatomy, attack-to-impact causality, fixed world axis, character travel, camera continuity, motion blur, environment stability and synchronized audio. Compare to baseline and retain failures in feedback. Correct one root cause at a time, retest passed cases, and never claim quality without viewing the generated result.
