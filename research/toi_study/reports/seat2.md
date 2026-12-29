**Our acting engine is already better for storytelling.** TOI has two useful advantages worth borrowing, smoother facial transitions and more natural follow-through. Keep Ben and our existing engine.

| Area | Honest comparison |
|---|---|
| Poses | **We win.** TOI provides basic movement and hand controls. We have ready-made emotional performances, including surprise, guilt, shame and relief. `character.js:203–214`, `la_moves.py:253–301` |
| Expressions | **TOI wins on transitions.** It smoothly blends eyebrows, eyelids, pupils and mouth between emotions. Our guilt animation smoothly moves the body but switches the expression instantly. `character.js:19–31`, `la_moves.py:272–282` |
| Blinks | **Roughly equal.** TOI has a four-frame blink helper with scheduled times. Our guidelines specify five-frame blinks every 3–8 seconds, and our renderer supports gradual eyelid closure. `character.js:32–33`, `story-longform/SKILL.md:48–49`, `la_cast.py:1236` |
| Follow-through | **TOI has a useful advantage.** Its walking animation delays head tilt, body sway and hoodie strings separately. Our surprise pose drives both hands and body from the same timing value. `character.js:207`, `la_moves.py:253–261` |
| Physical interaction | **We win.** Our library already handles catches, hugs, comforting and high-fives with coordinated contact points. `la_acting.py:190,591,640,749–756` |

**For retention**, the biggest opportunity is making Ben visibly process what happens. His eyes notice something, his face changes, then his body reacts. This gives viewers a reason to watch the next moment.

Acting alone cannot explain the reported retention loss or low CTR. This was a read-only source comparison using directory listings and text searches. No files changed, no third-party code executed, and no rendered footage tested.

### Three most useful changes

1. **Small — Improve opening reactions.** In the first 30 seconds, let Ben's eyes lead his head and hands. Time blinks around discoveries and surprises.
2. **Medium — Add expression blending.** Smoothly transition eyebrows, pupils, eyelids and mouth between emotions.
3. **Medium — Add reusable follow-through.** Let hands, hair and hoodie strings continue moving briefly after Ben stops.