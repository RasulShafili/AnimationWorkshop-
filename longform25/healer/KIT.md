# St Wren shot kit

Use one Frame per action. Filmkit flushes it, animates mouths and loads available shots_c01 through shots_c08. The following independent examples use real line IDs. In chapter code combine beats for each line and provide one (phrase, fallback fraction) per boundary. Rename actions uniquely. Use he_out_roof for the rooftop, he_corridor_stairs for stairs, he_corridor_desk for reception. flash, track, rosie_room and :dawn resolve through cut. See PLACES_A/B and CAST for live options and marks.

```python
import he_kit as q
from he_kit import Frame,cut,big_face,two_faces
def thought(s):
    with Frame(s) as f:
        f.on('BEN',emo='sad',over={'blink':q.ramp(f.p,.8,1)})
def pair(s):
    with Frame(s) as f:
        f.on('ROSIE',at=(1040,1140),emo='sad')
        f.on('BEN',at=(1270,1140),d=-1)
def notice(s):
    with Frame(s) as f:q.letter(f)
def viewers(s):
    with Frame(s) as f:q.phone(f,'9,000,000',False)
def steps(s):
    with Frame(s) as f:
        f.enter('OMAR',(890,1150),t0=0)
        f.leave('BEN',(1360,1150),t0=0)
def reaction(s):
    with Frame(s) as f:
        f.crowd(270,2100,1050,1210,rows=2,per_row=6)
def memory(s):
    with Frame(s) as f:f.on('ROSIE3',emo='happy')
def counts(s):
    with Frame(s) as f:
        q.montage(f,lambda a,t:q.phone(a),('breakfast',lambda a,t:q.phone(a,'9,000,000',False)))
def drift(s):
    with Frame(s) as f:
        f.on('AMARA')
        f.parallax(lambda c:q.oval(c,2440,1240,240,190,'528876'),dx=260)
CUTS=[
 ('c04_n3',[big_face('he_ward:day+grey','thought','BEN')]),
 ('c02_r1',[two_faces('he_out_roof:dusk','pair',('ROSIE',(1040,1140)),('BEN',(1270,1140)),True)]),
 ('c04_n1',[cut('he_corridor:day','notice',(1200,675,1.36),push=True)]),
 ('c05_n9',[cut('rosie_room:day','viewers',(1200,675,1.26),push=True)]),
 ('c02_n1',[cut('he_corridor:day','steps','wide','wide')]),
 ('c06_n1',[cut('he_out:day','reaction','wide','wide',transition=True)]),
 ('c02_n9',[cut('flash:day','memory',q.frame('flash:day',('ROSIE3','center')),memory=True)]),
 ('c05_n9',[cut('rosie_room:night','counts',(1200,675,1.26),push=True)]),
 ('c08_n1',[cut('he_out:dusk','drift',(1120,720,.98),'wide',pan=(170,0))]),
]
```

## Match cuts

Use reprise for the same framing every time. TOUCH uses absolute Gold on the three narrated heals. Pass t in elapsed seconds across other cuts. HANDS defaults to unlit. Give t for an active heal. Chime belongs in the audio pass. BEDS selects occupancy by line. Use he_bank_sky:dusk for the aerial yawn. Push is 2.5% per second.

```python
from he_kit import reprise
def finger(s):
    with Frame(s) as f:q.TOUCH(f)
def scrape(s):
    with Frame(s) as f:q.NOTHING(f)
def rosie(s):
    with Frame(s) as f:q.HANDS(f)
def count(s):
    with Frame(s) as f:q.BEDS(f)
def chain(s):
    with Frame(s) as f:q.YAWN(f)
def pike(s):
    with Frame(s) as f:q.YAWN_CLOSE(f)
def inhale(s):
    with Frame(s) as f:q.BREATH(f)
CUTS += [
 ('c01_n2',[reprise('he_ward:night','finger',q.TOUCH)]),
 ('c08_n5',[reprise('he_out:dusk','scrape',q.NOTHING)]),
 ('c07_n9',[reprise('he_bank:dusk','rosie',q.HANDS)]),
 ('c04_n8',[reprise('he_ward:day+grey','count',q.BEDS)]),
 ('c07_n14',[reprise('he_bank_sky:dusk','chain',q.YAWN)]),
 ('c07_n14',[reprise('he_bank:dusk','pike',q.YAWN_CLOSE)]),
 ('c05_n5',[reprise('he_ward:night','inhale',q.BREATH)]),
]
```

## Set pieces

For the four sleep beats, use the matching uppercase view strings. DRUM includes six reacting patients. LINE accepts he_street for the doorstep or he_valley for the aerial. RACE uses the broken span and its own running surface.

```python
def vending(s):
    with Frame(s) as f:q.SLEEP(f)
def cupboard(s):
    with Frame(s) as f:q.SLEEP(f,'cupboard')
def lift(s):
    with Frame(s) as f:q.SLEEP(f,'lift')
def soup(s):
    with Frame(s) as f:q.SLEEP(f,'soup')
def solo(s):
    with Frame(s) as f:q.DRUM(f)
def queue(s):
    with Frame(s) as f:q.LINE(f)
def downhill(s):
    with Frame(s) as f:q.RACE(f)
CUTS += [
 ('c01_n6',[reprise('he_corridor:night','vending','VEND')]),
 ('c03_n7',[reprise('he_corridor:night','cupboard','CUPBOARD')]),
 ('c03_n7',[reprise('he_corridor:day','lift','LIFT')]),
 ('c03_n7',[reprise('he_canteen:night','soup','SOUP')]),
 ('c01_n3',[reprise('he_ward:night','solo',q.DRUM)]),
 ('c06_n1',[reprise('he_valley:day','queue',q.LINE)]),
 ('c07_n6',[reprise('he_valley:day','downhill',q.RACE)]),
]
```

## Time and continuity

f.t is shot seconds, f.p is normalized progress, f.s.t is absolute time. q.word('c03_n7','lift') returns absolute seconds. A repeated word takes a one-based occurrence. Missing words raise KeyError. Bank Frame automatically sets wave across cuts at gold, down and candles, even when switching to the sky view. YAWN and YAWN_CLOSE share the spoken yawn. BREATH rises from Ivy to life. DRUM wakes patients on wakes. PLASTERS repeats the knee framing and reveals the dinosaur at sticks. On works the knee clears. Pass healed=True to force the healed reveal.

```python
def patch(s):
    with Frame(s) as f:q.PLASTERS(f)
def wavefront(s):
    with Frame(s) as f:pass
CUTS += [
 ('c08_n6',[reprise('he_out:dusk','patch',q.PLASTERS)]),
 ('c07_n12',[cut('he_bank_sky:dusk','wavefront',(1200,675,.8),'wide',push=True)]),
]
```

f.on, f.seat and f.walk apply cast.clothes and check overrides. Use over=dict(...) for pose fields, after=lambda c,r:... for grips. Use q.he_state(s.shot, hospital=True, clothes={'BEN':{'gloves':''}}) for custom drawings. f.opts updates live set options before leaving the block. set_live=False disables the live set. Use match cuts by default, transition=True for a brief curtain reveal, memory=True for a warm frame. A chapter PAN adds to kit movement. Keep close shots centred using push=True. The lead owns sound and final shot timing.

Run the example frames from this folder with ulimit -v 1500000 and FK_WORKERS=2 OPENBLAS_NUM_THREADS=1 PYTHONPATH=../pipeline python3 -c "from filmkit import film; film.load('.'); import he_kit; he_kit.review(0,9)". Repeat for (9,16) and (16,25). The review module inserts its isolated actions in memory. Do not import the examples into a chapter.
