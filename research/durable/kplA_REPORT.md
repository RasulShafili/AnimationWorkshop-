# kplA report: we_square, we_valley
READY: longform25/weakest/we_placesA.py, PLACES_A.md, assets/placesA_square.jpg, placesA_valley.jpg, placesA_views.jpg.
Square: 10 states incl. dock with stairs. Valley: 10 states incl. inside and from below. One cabin() for all.

USE
    from we_kit import *
    S('we_square:night','stage',lambda f:f.on('BEN','stage'))
    S('we_valley:day+rescue','wide',lambda f:None,live=dict(climb=lambda f:step(f.T)))

FIXED IN RUN 2 (after looking at the sheets of run 1)
- Grey block under the dock is now the open gorge with fog.
- At rest the rescued cabin hung on a diagonal rope; it now hangs almost straight below the roller (x 610).
- New `drop` (fall, catch, swing) and `climb` (one rise per ting, fog to deck).
- Mist and wide showed the cabin in the depth with a whole wheel; it now rides at the drive line.
- Nine more riders in a back row; balloon shadow on the night stage; balloon at dusk.
- Marks door and handle were off the floor; view stage ran 29 px off the plate.

CHECKED: SL.check of both places returns no errors; all sheet states drawn and looked at; every view cropped and looked at; climb once through the kit's S and F at the last ting (cabin level with the deck).

LEAD, PLEASE DECIDE
- KIT.md shows c07_n14 with height=lift(f.T,.068). That is real scale and moves only a few px in the wide view. Use climb. climb is NOT true scale: six tings cover the whole way up. The story needs it, the physics is shortened. I did not edit the kit.

NOT VERIFIED
- No moving video was rendered: drop and climb were seen as stills only (drop at .3, .5, .55, 1; climb at 0, 3, 5, 6).
- `fk qa` was not run on these places; no real shots exist yet.
- Moving door, shrink, payout end and turn: not looked at in motion. Door seen only at 0 and 1.

WEAK / MISSING
- 17 riders are visible, not thirty (back row half hidden).
- No true aerial set: AERIAL shots use view high, or a wide V.
- The crane is not part of the set (c04_n5, c08_n3): take it from we_things and place it beside the roller.
- medium, close and cabin views of we_valley are empty with the wide states.
