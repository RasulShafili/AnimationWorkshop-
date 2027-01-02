# Daisy objects and cutaways
From the filmkit environment, use the shot kit's 1920 × 1080 insert wrapper.

```python
import dy_things as T
from dy_kit import ins
fit = ins(lambda f,c: T.ins_fit(c, f.p, f.t, scene='c07'))
```

Every ins_NAME(c,u,t) fills the frame. u is normalized shot progress, t is the continuous shot clock. The plate adds a gentle push. Keep the kit's standard framing. Defaults play one complete action. Preview JPGs in assets/things_*.

| Line | NAME and options |
|---|---|
| c01_c1 | chalk_name writes MR and DAISY, adds the dot and breaks |
| c01_n6, c07_n6 | pencil_turn, ear |
| c01_n8 | jam wipes, hood_drop falls out of sight |
| c02_c1, c02_n5, c08_n4 | homework, marked=True or state='marked' for the returned sheet |
| c02_n6, c06_n7 | letter, old=True for the flashback |
| c02_n8 | bank stages pen, keys, bank. Pin stage=0,1,2 |
| c02_n9, c02_n10 | egg taps once, menu_week |
| c03_n9, c03_n10 | pot40 adds yellow to forty. take=True for Dot |
| c03_n11, c03_n12 | shavings, please |
| c04_n4, c04_n7, c04_n8 | eleven, sleeve, scarf_ruler |
| c05_n3, c05_n4 | sign_reads cycles STOP, PUSH, NO DOGS, DEMOLITION. Pin sign='STOP' etc. crow_match cuts sign/crane/case or pin which='sign', 'crane', 'case' |
| c05_n6, c05_n7 | scales, bend (relaxes intact) |
| c06_n3, c06_n4, c07_n27 | return, fit. For the reunion use scene='c07'. For children use old=True |
| c06_p3, c08_n8 | snap defaults to Plum7. old=False for Ben's own red pencil |
| c06_n8, c07_n4 | map_lastspot, case_put |
| c07_n10, c07_n11 | key_hook (empty=False before disappearance), register_ill, nohandle |
| c07_n20, c07_n21, c07_n24, c08_n9 | spider, harness, otherpencil, halves |

## In the scene
- pencil(c,x,y,length_cm,ppm,angle=0,half='his',letters=True) centres the shaft, radians clockwise. His point faces left, hers right. Set letters=False before c03_d1 for his and c06_n3 for hers. Use 9 cm then 3 cm from Wednesday. half='whole' is two equal halves, 'remy' is long with red bands, 'plain' takes col='rrggbb'. roll in radians turns a facet. For the unequal join put his centre 0.015 ppm left and hers 0.045 ppm right of the seam.
- case(c,x,y,ppm,inside=None,open=0,light=1). Foot at y + .049 ppm. inside='his' hides letters, 'stub' shows PLEASE, 'fit' or 'both' joins stub and hers. Also 'whole', 'hers' or callback (c,0,14,1000) in local mm. open and light vary from 0 to 1. crow(c,x,y,size,col='dbe5e8') uses width in pixels.
- Hand props take (c,x,y,m,d=1,rot=0), m pixels/metre. Draw the round grip again in front when needed. ladle, soup(t=...), sandwich, plane, sponge, chalk, egg(cracked=True), clipboard(done=3), helmet, hats, pram(t=...), suitcase, key, crayons, torch(on=1), roll, daisy. Helmet and hats anchor at brim, flower at centre, pram at handle (wheel contact y + .675 m). Aliases include bowl, soup_bowl, paper_plane, lost_hats, three_hats, goldfish_pram, bread_roll.
- puff(c,x,y,t,size=150,col='faf5dd',k=1) takes normalized burst progress. wall(c,x,y,t,size=1000,k=1,opening=0,col='dcc0a1') covers a window. opening(c,x,y,t,size=1000,u=f.p) parts the wall. falling(c,x,y,t,size=540,k=1) drops grit below y. Pass shot clock for drift, radius in pixels and k for strength. dust_ aliases also work.
