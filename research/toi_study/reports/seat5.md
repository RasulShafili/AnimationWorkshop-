## Verdict

**Our V4 is already better at visual design. TOI is better at choosing the moment that makes someone curious.** We should borrow its thinking and keep Ben, our drawing style and our engine.

### Where V4 wins

- More precise rules for face size, contrast, lettering and simplicity.
- Stronger character consistency.
- An excellent requirement for two opposite states and a reaction.
- Already checks readability at 168×94, almost identical to TOI’s 160×90.

Evidence: `.claude/skills/thumbnail-style/PROMPT_V4.md:3-14` (the V4 file is here, outside `research`).

### Where TOI wins

- Considers three different moments before choosing one.
- Requires a clue unique to the story and leaves the outcome unresolved.
- Allows zero words and makes text add information beyond the title.
- Tests whether the premise works without reading the title.

Evidence: `make-toi-thumbnail/SKILL.md:12,18,29,33-35`.

### Sister film

I viewed both originals and both at 168×94.

**thumbnail.png — stronger choice.** Ben stopping the van while Rosie calmly checks her notebook is a wonderful contrast. But “LEVEL 98” dominates, the notebook becomes tiny, and the witnesses and volcano compete for attention. The image sells super strength more clearly than secret training.

**thumbnail_2.png — better storytelling, weaker readability.** Childhood games becoming real danger is clever. But six character appearances, two locations and a huge headline overload the small image. “IT WAS TRAINING” also repeats the title’s answer.

The van and pink notebook are especially valuable because they belong to the actual story (`sister/description.txt:1-5`).

Neither guide proves a CTR improvement. Thumbnail changes alone cannot explain the first 30 seconds of viewer loss.

### Three most useful changes

1. **Small — Improve the first image.** Replace “LEVEL 98” with “NEXT TEST?” Enlarge Rosie’s checklist, remove witnesses and simplify the background.
2. **Small — Update V4.** Require three competing story moments, optional text and a title-hidden readability check.
3. **Medium — Test genuinely different concepts.** Compare the improved van image against childhood piggyback training versus present-day impossible strength. Match each thumbnail’s promise to the opening scene.