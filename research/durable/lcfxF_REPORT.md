# lcfxF | lunchchef | c11–13
Use from workspace root
    ulimit -v 1500000; export FK_WORKERS=2
    longform25/pipeline/fk longform25/lunchchef stale --shots c11 c12 c13 --workers 1
    longform25/pipeline/fk longform25/lunchchef sheet --shots c11 c12 c13 -n 3
Files: shots_c11.py, shots_c12.py, shots_c13.py, lc_final.py and research/durable/lcfxF{,_REPORT}.md.
lc_final.platform(sleeping=False), hills(dawn_lift=0) preserve other shots.
B/C shared skin, hand and shirts DONE before renders.
## Before → after
c11_n1_02 cropped cuff → Gus's face, hand and rising spoon.
c11_n2_01 / n3_04 / n4_01 empty field → back view of small Ben beside the pot under the phone lights.
c11_n6_04 distant ring → Bell takes it, laughs through tears and brings her hands together.
c12_b1_01 guarded → closed-eye smile with a moving tear on “Cheese.”
c12_o2_01/02 size 25 → 54, two reblocked shots with left bubble and no face overlap.
c12_n9_04 Gus outside, Ben hurt → sleeping driver at the wheel, rising sun and smiling Ben.
c13_n3_04 school clothes → Nia wears a gold cardboard crown.
c13_n3_05 cars over water → striped asphalt bays and staggered head turns toward the school.
c13_n10_04 walk only → approach and sit in the same shot.
c13_n11_01 repeated sit → seated Ben, boy turns and looks up.
c13_n11_02 1.6 s → 95 frames (3.17 s), first bites, Ben looks up, slow pullback with diners and free chair.
## Further fixes
c11_n3_01 empty neighbouring seat → child beside Dex as he looks down before lifting phone.
c11_n3_03 empty gap between callers → seated child between the two lights.
c11_n4_02 gap beside Dex → filled seat under the light of the phones.
c11_n4_03 silent pose → mouth moves on “Hi.”
c11_n7_03 phone outward from shoulder → phone beside Crumb’s ear.
c11_n7_04 frozen → small lean on the opening words. Crumb's shared face locks his mouth.
c11_n8_04 isolated bowl → Grubb's hat in foreground.
c12_n1_02 comic surprise → Gus holds back tears.
c12_n8_02 Walter facing away → turned toward Omar with sandwich.
c12_n9_02 Omar alone → both men smiling as the train stops.
c13_n5_04 comic surprise → Rosie blushes at the hatch.
c13_n10_02 chair cropped → wider view of the spare place.
c13_n10_03 low child in frame → tighter on boy looking from plate toward approaching Ben.
## Checked
leadsheet.py and Cairo previews, fk stale, fk qa --shots --stride 2 and 1 --workers 1, fk render --shots --workers 1 --no-overview, fk sheet -n 3, ffmpeg crop.
17+10+12 shots rendered (1492+786+979 = 3257 frames). Seven rendered sheets inspected.
Stride 1 by shot batches cleared all 39 rendered IDs. No new waivers. No c11–13 IDs pending.
Final scoped stale 0/100, missing 0. First unscoped stale used FK_WORKERS=2 default. Subsequent checks and renders specified one.
## Limits
Gus is small in the wide dawn shot. Checked crop 35664. Ben's hairnet grazes the top on his approach.
The distant diners use crowd animation. The foreground chair legs meet the frame edge. Omar still leans head to head with Walter.
Existing waivers remain. No continuous playback, audio, assembly, full-film QA or upload.
