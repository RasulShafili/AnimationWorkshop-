## Camera and sets — honest comparison

**Our set library is better. TOI’s camera is more cinematic in 3D space.** The biggest opportunity is how we direct the opening shots.

| Area | Winner | Why |
|---|---|---|
| Set variety | **Ours** | Ten environment groups, lighting variants, furniture layers, seating and standing positions. TOI mainly provides one detailed school corridor. `lib_anime/sets_lib.py:4–13,28` · `engine/sets.js:90` |
| Camera perspective | **TOI** | Real 3D projection, camera height, pitch, yaw and focal length. Moving through a corridor changes perspective naturally. `engine/core.js:31–37` |
| Environmental depth | **TOI** | Buildings and trees move independently behind windows. Sunlight follows window geometry. `engine/sets.js:10–18,63–72` |
| Reusable framing | **Ours** | Automatic headroom, two-shots, over-shoulder shots, inserts and impact shake. `ifn/camera.py:44–126` |
| Camera direction | **TOI** | Specific moves for emotional close-ups, power moments, opening walks and reactions. `references/animation-camera.md:13–24` |

### Our biggest weakness

Our own story skill already specifies multilayer parallax, tracking and reveal shots. `.claude/skills/story-longform/SKILL.md:50–52`

But Filmkit’s default combines a 3% push with alternating sideways drift over a baked background. Custom movement is optional. `pipeline/filmkit/core.py:115,391–407`

This risks making different emotional moments feel visually similar.

TOI also has excellent opening rules. The subject appears by frame three, and nobody blocks the hero during the first ten frames. `references/animation-camera.md:27,35–38`

These could help early retention. The code alone cannot explain our 38–47% loss or establish why CTR is low.

Read-only review. Used `find`, `grep`, `sed`, `nl`, `ls` and `wc`. No files changed or third-party code executed.

### Three most useful changes

1. **Small — Opening visibility check.** Show Ben and the central danger immediately. Check the first ten frames for obstruction.
2. **Medium — Camera presets by emotion.** Add danger, discovery, humiliation, power and reaction moves. Give each opening shot a clear purpose.
3. **Medium — Activate layered parallax.** Start with our most-used school, bedroom and street sets. Move foreground, furniture and distant scenery independently while tracking Ben.