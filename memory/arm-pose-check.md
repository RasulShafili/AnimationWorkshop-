---
name: arm-pose-check
description: Owner caught broken arms (arms_crossed, clap, nervous — arm bent up across chest, hand behind the body); check poses large before showing
metadata:
  type: feedback
---
2026-12-10 owner on the acting sheet + sprint demo: "arms crossed, clap və hərəkətlərdə ciddi pozuqluq var, əli arxasında kimi görünür".
Cause: rig elbow default bent arms UP across the chest; far arm always drawn behind the torso. Fixed in ifnlib (auto elbow, front rule, arms_back).
**Why:** I approved the acting library from a small contact sheet where the breakage was invisible.
**How to apply:** judge every new/changed pose at ≥380 px, both facings, before showing; arms must read like a real person (elbows down, hands visible on the body). Related: [[no-low-hand-motion]], [[detail-and-realism-qa]].
