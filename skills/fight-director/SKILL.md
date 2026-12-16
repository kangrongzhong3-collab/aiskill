---
name: fight-director
description: "Design testable Chinese fantasy anime fight shots, prompts, and review checklists for video generation. 拆解打斗参考视频与设计后期冲击帧。"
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

## 让镜头跟着攻防变化

借鉴打斗片时，先用一句话写清谁占主动、哪一刻改变局面、最后谁停在哪里。用速度反差突出这次变化。参考片中红白弧光交汇时轮廓短暂稳定，随后视线沿白光急速前移，最后从俯视远景转到人物收势。按剧情选取其中的节拍。

- **接近与交锋**。先让观众看清间距和来向，接近过程可快，交点短暂稳住。相持时人物重心稳定，环境仍在动，靠衣摆、飘尘和流光延续压力。若首帧已经接触，直接接反应，省去再次起手。
- **转折与跟拍**。按剧情选择跟随对象。要看能量去向就顺着光迹走，要看谁被打飞就跟着受力者走。切镜前后沿用同一运动方向与进度，单次重击只命中一次。背景可掠过，脸、接触处和落点要清楚。
- **结果镜头**。用旧地标交代移动距离，或让前景人物收势、后景显出对手落点。时间紧先删重复特写和途中跟拍，留下触发和结果。固定机位一镜到底时保留构图，用画内动作快慢和环境余势完成节奏，禁止额外切镜、推拉或添加剧情外的击飞。

静音常速回看，若看不清转折，先缩短遮挡或减弱拖影。若认不出落点，延长结果镜头，避免倒回原站位。

### 收势后再起变化

当角色以为交锋结束、下一股力量仍在画外时，先让观众察觉异常，再揭示来源。按剧情选用，连续交手时可略过。

1. 让上一动作收住，尘雾仍在散。按画外光源的方向，让靠近它的石缝、浮尘或衣肩先出现局部反光。沿用本场技能色，保持原有日照和地形。
2. 角色察觉后，先移目光，必要时肩颈再跟着转。允许切镜时沿视线方向交代对手与旧地标的关系，再给局部蓄力细节。若尚未释放就结束，停在聚光或气流收紧处，不提前加入撞击声、爆炸或受击位移。
3. 固定镜头不切镜。双方已同框且正在对视时，省去寻找光源的过程，避免重复转头。用一侧气焰增强和另一侧受光变化交代力量变化。光源始终在画外时，保留画外悬念。

静音检查观众能否指出光从哪边来、角色何时发现、能量是否已经释放。

## 从参考片提取动态特效

先区分画面可见变化和推测的制作方法。按动作选用下列效果，保留本片技能色、人物造型和镜头限制。写提示词时说清特效从哪里出现、沿什么路径变化、何时消退。

- **弧光与拖尾**。亮边跟随动作前端，半透明弧面记录刚走过的路径，尾端变薄、断开、消散。两道弧光交锋时先让方向可辨，交点短促提亮，碎光沿两条切线散开。擦过时不制造命中爆点。近身雷拳只在拳后留短尾，露出拳面与接触位置。
- **持续能量**。细亮芯给出方向，外围用明暗不均的流丝和透出背景的薄雾表现速度。相持时流丝持续向交点汇入，交点可保持不动。局部受光跟随光源，近处金属出现窄亮反光，毛发和布料柔和提亮，背光面保留阴影。
- **爆发与余波**。触地爆发可让光柱向上、扩散环沿地表向外，碎石在亮背景前形成暗剪影。峰值后光柱收窄，环边变淡，碎石回落，尘雾最后散去。悬空对波先从空中交点扩散，波及地面时才扬尘。固定机位下以坑沿和楼台为固定地标，只有特效范围扩大。
- **跨镜延续**。若允许切镜，可让冲击帧保留前一帧的主弧轮廓，回到彩色后沿同一方向接运动镜头。只借鉴特效时，沿用原镜头。禁止闪帧时直接用亮边变化和环境反馈过渡。

## 按成片拆解冲击帧

有参考视频时，先定位触发动作，逐帧查看前后两侧，记录帧率、时间区间、画面变化和回切结果。片头片尾的重复剪辑只算一例。区分时间线帧数、候选图数和独立素材数，无法从成片确认的素材数标为未知。只有截图时只分析构图和受光。

**可选节奏样例**。一段 30 fps 素材在 4.800 秒和 49.400 秒出现同一组画面。斜向能量触地后，红黑斜线 1 帧 → 紫白翻卷 2 帧 → 红黑地表爆发 2 帧 → 近白过渡 1 帧 → 光柱、扩散环和碎石。前 5 帧抽象画面加过渡共 0.20 秒。复用时按本片运动方向、技能色和剪辑帧率试排，保留能看清结果的时间。原片已有亮峰就直接接结果。禁止闪帧时跳过抽象画面和闪白，只保留局部反光、扬尘和碎石反馈。

**回切检查**。同机位用坑沿、栅栏核对爆点、人物比例和落点，切机位时按场地关系核对。若剧情指定先后跳再爆炸，先看见两人主动蹬地离开原位，爆点留在原交汇处，回切承接各自退开的轨迹，不能再被同一次爆炸推开或跳回原位。地面损毁持续，光照随爆发衰减。

## 九宫格冲击帧（后期）

用户要求“做冲击帧”时，默认按以下流程设计。只要静帧时交付候选图或所要求的提示词。仅在允许剪辑时插入成片。禁止闪帧或要求全程写实时，用局部反光、短暂稳镜和环境反馈表现力度。

1. **定位**。逐帧选动作爆发瞬间和爆发后的结果，分别截图。每张原图独立生成一张 3×3 九宫格，两张共 18 张候选。只有一张原图时先做一组。锁定镜头、角色左右、体型、姿态、受力方向与碰撞点，原有地坑和裂缝在回切时不得复原。
2. **出图**。九格等大，每格沿用原片宽高比，按从左到右、从上到下排列，无文字、编号、水印或跨格元素。前 3 格为人物冲击帧，依次突出轮廓、表情或发力部位、命中剪影。后 6 格为特效冲击帧，用同一爆点设计放射爆裂、交叉弧线、细线凝聚、旋涡、环形扩散、残光。抽象帧可省略人物和背景。只用少量线条、大块黑白和一种技能强调色。严禁强行生成复杂细节。
3. **选片**。逐格裁开，每组挑 3～4 张，按力量变化排序。可从弱到强爆发，也可先强后收再爆发。雷霆重击可用黑底拳臂轮廓 → 白底命中剪影 → 青蓝电弧炸开。对波可用暗底细线交汇 → 橙金爆点扩张 → 白底冲击环。强调色跟随原技能，回切后受光随能量衰减。
4. **剪辑复核**。选图张数与时间线帧数分开记录。按项目帧率和动作节奏试剪，教程未规定每张固定时长。可选在末尾接两次短负片效果，已有强闪时省略，避免连续闪烁。逐帧检查原片、插帧和结果镜头的接触位置，正常速度回看有无黑场感、跳位或重复命中。撞击音对齐可见接触。

# Output
For full plans provide the following. For targeted requests return only the requested scope. (1) source reference mapping, (2) shot-by-shot timing and blocking, (3) concise copyable video prompt, (4) negative constraints, (5) visual and sound acceptance checklist.

# Review and revision
Check identity drift, anatomy, attack-to-impact causality, fixed world axis, character travel, camera continuity, motion blur, environment stability and synchronized audio. Compare to baseline and retain failures in feedback. Correct one root cause at a time, retest passed cases, and never claim quality without viewing the generated result.
