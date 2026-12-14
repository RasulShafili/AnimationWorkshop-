01_truckvars: QA OK (Claude full-size) — news/fire/ambulance clean, wheels on ground, text right, mirrored AMBULANCE on front.
02_cars: subagent QA → fix job 02b queued (pedestal seats, taxi sign, far wheel, door thickness, LHD)
03_bigveh: subagent QA → fix job 03b queued (bus doors, van bay, riders on bike/motorbike, chain/pegs/stand)
02b_fixcars: Claude checked SUV sheet: real seat on rails now OK. NOTE: facing=-1 shows the car's LEFT side = driver side (LHD) – my fix note #6 was wrong, check Codex didn't hide the driver wrongly.
03b: bus/van fixed per report; riders still broken (drawn ad hoc) → 03c_riders queued using ifnlib draw_char + mayor ride()
04_street: subagent QA → mostly OK; 04b fix queued (crosswalk perspective, bench legs, bus sign bracket, 2-blade sign)
03c_riders: Claude full-size check OK — real cast rig, hips on saddle/seat, hands on grips, feet on pedals/pegs.
04b_fixstreet: Claude checked sheet e — crosswalk perspective correct now, bus sign on mast, bench OK.
05_shops: subagent QA → 05b fix queued (open-door leaf, empty interiors, placard, cafe goods, barrier feet)
06_living: subagent QA → 06b fix queued (cushion knob, lamp glow over chars, rug 3/4, TV glow)
05b_fixshops: Claude checked sheet b — interiors behind open doors, cafe own goods, OK.
06b_fixliving: Claude checked sofa sheet — knob gone, seat strip shows in profile, OK.
07_kitchen: subagent QA → 07b queued (shared worktop depth, fridge hinge/stocked, sink depth)
08_bedroom: subagent QA → beds/quilt OK; 08b queued (door hinge flip, wardrobe doors, side facing, desk legs)
07b_fixkitchen: Claude checked sheet f — tops aligned, OK.
08b_fixbedroom: Claude checked door sheet — hinge consistent, OK.
09_school: subagent QA → 09b queued (goal perspective, bleachers, locker details, chalk font)
10_props: Claude full-size check OK (2 sheets) — scale row plausible, ball pattern real, text right.
09b_fixschool: Claude checked goal + bleachers sheets — goal grounded, bleachers long rows, OK.
11_nature: subagent QA → no blocking errors (minor: cloud cusps, table wedge) — accepted, no fix job.
12_animals: subagent QA → anatomy OK (tails, hocks, diagonal gait); 14_fixanimals queued (dog height, paw colour, pigeon feet)
13_interact: 2 subagents QA → 15_fixinteract queued (seated height, small drivers, passengers, hand targets, props)
14_fixanimals: Claude checked dog sheet — taller, paws fixed, friendly, OK.
15_fixinteract: Claude checked p — seated chars lost torso + zombie arms → 16_fixsit queued (seat height fits rig, full torso, hands on knees)
16_fixsit: Claude full-size check a+p — full torso, hands apart on knees, seat fitted (head 84 % of standing). Only error: sofa/armchair sitter on front edge, gap to backrest → 18_fixsofa queued.
