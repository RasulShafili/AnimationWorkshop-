# scared: "What If You Stopped Protecting the Town That Was Scared of You?"
Status 2027-01-01 21:05: FINISHED, 15:27, package ~/Desktop/YouTube_uzun_videolar/scared. The owner has not watched it yet; upload only after their yes (goal 2 Jan evening).
Older status 17:00: owner said yes, SCRIPT v1 written (lines.py), waits for the owner's OK before voices. Owner's wish (1 Jan, dialog): an interesting topic that pulls viewers, a mysterious feeling, may be horror-like; the owner wrote that they will arrange thumbnails etc. themselves.
## Numbers (research/deep_dec31/mystery.py, mystery2.py; small channels, story titles, base 14 % over 10k views)
- "scariest/strangest person" titles 38 % (n=50, mostly the crush version) | horror with supernatural beings 21 % | mystery without supernatural 11 %.
- Hot now: "EVERYONE Secretly Let You WIN for 10 YEARS" 772K, 5.9x; Miko "Everyone Was Secretly Paid to Keep You CALM" 4.5M.
- Title score 84; one near copy (137 views).
## Idea (no supernatural, nobody tells the future)
Curtains close when you walk by, the bus driver's hands shake, teachers give you an A, all doors are locked at 9 pm. Nobody tells you why.
You find out: you sleepwalk. Every time you knocked on a door at 3:07, that house was gone the next day. The town believes you do it.
Truth (natural): the old salt mine under the town is breaking; asleep, you feel the low shaking through the floor and walk to where it is worst. You were not the curse, you were the alarm.
Last night: you knock on every door in town. One friend opens first.
## Rules
Hero only "you"; new friend, new sibling; no ghosts, demons, curses that are real, prophecy or magic; horror = silence, looks, knocking. 12-15 min, one place / one person / one problem in the first 30 s.

## Title
Follows the hot film "What If You Stopped Saving a World That Hated You?" (30 Dec, 3.1M), changed; score 77; own story. Must be public by about 2 Jan evening.
## Days
Night 1 (Thu): door 7. Monday Juno comes, next Monday night door 8 = hers, Tuesday you find out + meeting, you stop Tue-Fri (four nights), Saturday night market, 3:00 pump off, 3:07 first street sinks, 3:19 bell, then the square.
## Hook questions — where each is answered
| Q | asked | answered | % |
|---|---|---|---|
| Why do houses fall where you knock? | `c01_n5` | `c06_n9` | 63 |
| Why does it always happen at 3:07? | `c01_n1` | `c06_n4` | 58 |
| What happens when you stop? | `c01_n7` | `c07_n9` | 77 |
| Why is Milo so tired? | `c02_n10` | `c05_m1` | 46 |
# scared: NOTES

filmkit + lib_anime. Guide: "From script to upload, alone" in .claude/skills/cartoon-longform/SKILL.md.
Cast/moves: lib_anime/README_CAST.md. Sets: sets_lib.py. Effects/objects: README_FX.md. Sounds: sfx_library/_shared/README.md.

## Commands (from the repo root)
    FK=longform25/pipeline/fk; F=longform25/scared
    $FK $F timeline fake && $FK $F render --fake-ok && $FK $F sheet     # draft before the voices; look at out/sheets
    $FK $F voice ; $FK $F voice --go ; $FK $F timeline real            # plan, make (free), align
    $FK $F finish                                                      # stale, render, qa, sound, video, checks

## Facts / design choices

## Bugs found

## Found while finishing (1 Jan)
- The three knocks lay under the narrator's words "knock / Three / times" and could not be heard. Now they come alone, 0.20 / 0.55 / 0.90 s after the last word (KNOCK_AT in sc_kit.py AND audio_cfg.py, keep both equal); c08_n10 keeps its old word timing.
- Three shots with still=True stood frozen 2-3 s (c04_n9_02, c05_n4_02, c06_n7_03): replaced by a slow push.
- Crowd rows made of ovals look like balloons (c07_n17_04/05): cached back views of real people instead.
- mouthcheck.py compares nothing in this kit (0 angles): that is no pass, look at speaking faces by eye.
