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

# Output
Provide: (1) source reference mapping, (2) shot-by-shot timing and blocking, (3) concise copyable video prompt, (4) negative constraints, (5) visual and sound acceptance checklist.

# Review and revision
Check identity drift, anatomy, attack-to-impact causality, fixed world axis, character travel, camera continuity, motion blur, environment stability and synchronized audio. Compare to baseline and retain failures in feedback. Correct one root cause at a time, retest passed cases, and never claim quality without viewing the generated result.
