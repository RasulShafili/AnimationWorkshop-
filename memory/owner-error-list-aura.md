---
name: owner-error-list-aura
description: owner 2026-11-29 errors in aura v1 (reference style) — sitting at tables, plates/spoons floating, everything too blurred, positions, quilt not over the lying boy
metadata:
  type: feedback
---
Owner on aura v1: "stolda oturma xətası, boşqab və qaşıq stolda durmurdu havada idi, hər şey bulanıq idi (bulanıq olsun amma hər şey yox),
pozisiya xətaları, oğlan yatanda yorğan üstündə deyildi".
Fixed in the engine (longform25/aura/shlib.py): `sit_side` (chair under every sitter, hands IK to the table top), `table_between`,
`front_table` (people sit behind a front-view table), `on_table` (cups/plates/bowls exactly on the top), `in_bed` (quilt from feet to
neck), set blur 6→3 + sharp MID furniture layer (bed, sofa) drawn every frame.
**Why:** same class as [[owner-error-list-discipline]] — contact points are what the owner sees first.
**How to apply:** never draw a sitter without a seat, never place a prop by eye — use the helpers; keep only far walls blurred.
