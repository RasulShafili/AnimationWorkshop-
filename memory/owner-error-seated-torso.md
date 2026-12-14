---
name: owner-error-seated-torso
description: Owner 2026-12-14 — seated cast members look shorter, as if the torso/waist shrank; always compare a sitter with the same character standing
metadata:
  type: feedback
---
Owner: "karakterlər oturacaqda oturanda sanki boyları balacalaşır, bel uzunluqları azalmış kimi görünür".
Our rig has short legs (2 × 0.162 H) + big head, so real 0.45 m seats don't fit: one fix stretched the legs (sitter as tall as a stander),
the next hid the torso behind the lap (head on knees, zombie arms).
**Why:** seated scenes are in every film; a shrunken or stretched body is instantly visible.
**How to apply:** seated = same torso length as standing, head on top of the torso, hips on the seat, seat height fitted to the rig's shin
(old films: seat = .2*h via mayor/shlib.py sit_side), hands on knees/table (never both straight out or together low). QA: draw the same
character standing next to the sitter; seated head ≈ 70–75 % of standing height. Related: [[arm-pose-check]], [[owner-error-list-aura]].
