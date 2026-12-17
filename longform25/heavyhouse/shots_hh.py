"""Line-locked picture beats for "What If Your House Had 100x Gravity?" (filmkit shots module).
Beat = (stage, camera (x, y, zoom), size, action, dialogue). Painters are keyed by ACTION in shots_c01 (c01),
shots_c02, shots_c03, shots_c04 (c04+c05), shots_c06, shots_c07 (c07+c08); shared scene helpers in hh_scenes.
An action without a painter falls back to a labelled placeholder (none should remain)."""
import math

from filmkit.core import FPS

import hh_kit as KIT
from hh_kit import Ctx, I, label, box, gradient
import shots_c01 as C01
import shots_c02 as C02
import shots_c03 as C03
import shots_c04 as C04
import shots_c06 as C06
import shots_c07 as C07

LANG = {}
ACT = {}
MODS = (C01, C02, C03, C04, C06, C07)
for _m in MODS:
    ACT.update(_m.ACT)
DESC = {}                       # action → one-line description (comments below), shown on placeholders


def beat(stage, x, y, z, act, size="full", dlg=False, desc=""):
    if desc:
        DESC[act] = desc
    return stage, (x, y, z), size, act, dlg


def register(r):
    def st(name, dsize="full"):
        return lambda x, y, z, a, s=dsize, d=False, desc="": beat(name, x, y, z, a, s, d, desc)
    kit, kn, up, sta = st("kitchen"), st("kitchen_night"), st("upstairs"), st("stairs")
    liv, por, oma, side = st("living"), st("porch"), st("omars"), st("sidewalk")
    gym, roof, caf, drv, yard = st("gym", "wide"), st("gym_roof", "wide"), st("cafeteria"), st("driveway"), st("yard")
    hall, base, street, motel, city = st("hallway"), st("basement"), st("street", "wide"), st("motel"), st("city", "wide")
    hn, sn, sd, sdk, s5 = st("hallway_night"), st("street_night"), st("street_day"), st("street_dusk"), st("street_day5")
    smo, sc, cr, bed = st("street_morning"), st("street_calm"), st("kitchen_crush"), st("bedroom_night")
    mout, pn, yn = st("motel_out"), st("porch_night"), st("yard_night")
    ins = lambda stage, a, desc="": beat(stage, 1200, 675, 1.0, a, "close", False, desc)
    cuts = [
        # ---------------- c01 HOOK (flash-forwards = the same painters as c06/c07, FLASHFWD tint in overlay)
        ("c01_r1", [kit(1100, 760, 1.0, "apple_drop", "wide", desc="kitchen morning wide: the apple slips from Ben's hand and drops"),
                    ins("kitchen", "apple_close", "floor-level CLOSE: the apple punches into the tiles — crater, chips, dust, THUD"),
                    kit(1700, 700, 2.6, "mom_calm", "close", desc="Mom's calm face, buttering toast; she doesn't blink"),
                    kit(1450, 780, 1.7, "rosie_floor", "medium", True, desc="Rosie at the island: 'Mom. Ben broke the floor again.'")],
         [("", .30), ("", .62), ("mom", .7)], 1.1),
        ("c01_m1", [kit(1580, 780, 1.7, "mom_toast", "medium", True, desc="Mom buttering toast, doesn't blink")], None),
        ("c01_n2", [ins("kitchen", "dial_push", "CLOSE push-in: glowing G dial on the kitchen wall, needle steady on 100"),
                    hn(1500, 700, 1.3, "padlocks_night", desc="night: basement door with THREE padlocks; Dad tugs each, hall light off")], [("dad", .3)]),
        ("c01_n3", [ins("kitchen_night", "dial_cracked_ff", "flash-forward: same dial, knob gone, needle shaking past 500, glass cracking")], None),
        ("c01_n1", [kit(1230, 780, 1.6, "apple_premise", "medium", desc="premise: apple vs bowling ball on the kitchen scale"),
                    kit(1500, 700, 1.0, "house_100g", "wide", desc="kitchen wide: the family at breakfast, the dial glows 100, push to the dial")], [("his house", .45)]),
        ("c01_n4", [base(800, 640, 1.08, "dad_stairs_ff", desc="flash-forward: Dad under the basement stairs, sweating, knees shaking, steps groaning")], None),
        ("c01_n5", [ins("basement", "recorder_ff", "flash-forward: dusty voice recorder taped to the humming brass machine, label BEN")], None),
        ("c01_n6", [sn(1200, 640, .95, "house_glow_ff", "wide", desc="exterior night: house glowing, lamp posts bowing toward it, plane trail curving"),
                    ins("kitchen_night", "dial_1000_ff", "flash-forward: the dial needle sweeping toward 1,000")], [("and someone", .5)]),
        # ---------------- c02 TWO MONTHS EARLIER
        ("c02_n1", [ins("kitchen", "cal_ins", "calendar insert: DEC page flips back to OCT (time cut, no title card)"),
                    kit(1250, 780, 1.35, "breakfast_wide", "wide", desc="breakfast at the island: Dad, Mom, Ben, Rosie standing, eating")], [("ben is", .4)]),
        ("c02_n2", [kit(1150, 770, 1.9, "milk_pour", "medium", desc="Ben tips the carton: milk drops out as a solid white rod, clangs into the bowl"),
                    ins("kitchen", "cereal_ins", "insert: cereal pieces fall and are flat discs before they land")], [("the cereal", .5)]),
        ("c02_n3", [kit(1350, 770, 1.9, "steel_spoons", "medium", desc="Dad lifts a heavy steel spoon; Rosie's plastic spoon snaps in her hand"),
                    ins("kitchen", "plastic_snap", "insert: plastic spoon bends and snaps under one cornflake")], [("plastic", .5)]),
        ("c02_n4", [up(1250, 760, 1.25, "shower_door", desc="upstairs: shower hammers like hail behind the bathroom door, steam; door opens, Rosie steps out, hair flat and wet"),
                    up(1350, 780, 1.9, "rosie_ties", "medium", desc="Rosie re-ties two puff buns, they pop into shape")], [("that's why", .45)]),
        ("c02_r1", [up(1300, 780, 1.8, "rosie_glare", "medium", True, desc="Rosie points at Ben who is passing with a grin: 'Don't. Say. Anything.'")], None),
        ("c02_n5", [kit(700, 640, 1.15, "shelf_jump", desc="Ben jumps for the cereal on the 2.9 m shelf, grabs it at the top of the jump"),
                    kit(620, 840, 1.8, "land_crack", "close", desc="Ben lands: the tiles crack like a cookie under his sneakers, dust")], [("he lands", .45)]),
        ("c02_d1", [kit(1500, 770, 1.8, "dad_calm", "medium", True, desc="Dad at the island with coffee, calm: 'Inside voice. Inside feet.'")], None),
        ("c02_n6", [ins("stairs", "wedding_ins", "insert: wedding-era photo on the hall wall — young Mom crawling up the stairs laughing, Dad cheering"),
                    sta(1330, 700, 1.35, "mom_stairs", desc="Mom climbs the stairs slowly (100 G), hand on the rail, smiling")], [("she says", .62)]),
        ("c02_m1", [sta(900, 800, 1.7, "mom_mostly", "medium", True, desc="Mom at the foot of the stairs, smirk: 'Mostly.'")], None),
        ("c02_n7", [hall(1200, 640, 1.3, "frame_marks", desc="hallway door frame: pencil marks DAD 4, BEN 4, ROSIE 3... (door_frame_marks asset)"),
                    ins("hallway", "frame_words", "close: Grandpa's shaky handwriting at the top: GROW STRONG. STAY TOGETHER.")], [("at the top", .55)]),
        ("c02_n8", [ins("stairs", "grandpa_photo", "insert: framed photo of Grandpa (cardigan, glasses) on the hall shelf, a dried flower"),
                    hall(1200, 700, 1.2, "frame_unpainted", desc="the door frame, old paint, a closed paint can untouched beside it")], [("nobody", .5)]),
        ("c02_n9", [por(800, 760, 1.05, "omar9_walk", desc="flashback (warm sepia): Omar age 9 walks up the porch to the open door; little Ben waits inside"),
                    por(1390, 960, 1.9, "omar9_flat", "medium", desc="Omar steps over the doorstep and drops flat as a pancake on the WELCOME mat")], [("one step", .55)]),
        ("c02_o1", [por(1320, 1000, 2.1, "omar9_nope", "medium", True, desc="flat Omar (9) lifts his face off the mat: 'Nope. I like my legs.'")], None),
        ("c02_n10", [oma(1350, 760, 1.25, "gaming", desc="now: Ben and Omar (17) in two armchairs at Omar's, gaming, laughing"),
                     oma(1080, 790, 1.9, "gaming", "medium")], [("they hang", .5)]),
        # ---------------- c03 OUTSIDE EVERYTHING IS LIGHT
        ("c03_n1", [por(1200, 760, 1.25, "door_out", desc="Ben steps out of the door onto the porch: his body bobs up, suddenly light"),
                    side(900, 760, 1.4, "bin_finger", desc="sidewalk: Ben carries the full wheelie bin to the curb on one finger"),
                    side(1380, 700, 1.3, "ben_bounce", desc="'including Ben': a tiny step off the curb and he floats up a little, flails, lands")],
         [("out here", .35), ("including", .72)]),
        ("c03_n2", [side(900, 740, 1.15, "fence_walk", desc="Ben walks to school like an astronaut, one hand on the picket fence (follow cam)"),
                    side(900, 800, 1.7, "fence_walk", "medium", desc="")], [("one normal", .45)]),
        ("c03_n3", [gym(1200, 800, 1.5, "dodge_wide", desc="gym dodgeball: a ball flies at Ben's face"),
                    gym(1250, 750, 1.45, "gym_hop", desc="Ben hops — a little hop — and shoots up out through the skylight"),
                    roof(1550, 250, 2.0, "roof_land", "medium", desc="outside: Ben drops onto the gym roof beside the skylight")],
         [("ben hops", .3), ("he lands", .72)]),
        ("c03_c1", [roof(1250, 590, 1.0, "coach_shout", "wide", True, desc="Coach on the lawn, whistle, pointing up: 'Get. Down. From. There.'")], None),
        ("c03_o1", [roof(1200, 900, 2.0, "omar_how", "medium", True, desc="Omar beside Coach, hands on head, looking up: 'Bro. How?'")], None),
        ("c03_b1", [roof(1600, 250, 2.4, "ben_roof", "medium", True, desc="Ben sitting on the roof parapet, legs dangling, shrug: 'Big trampoline.'")], None),
        ("c03_n4", [caf(1300, 700, 1.15, "chair_tower", desc="Rosie carries a tower of cafeteria chairs on one hand, rows of stacks done"),
                    drv(1300, 800, 1.1, "tyre_lift", desc="driveway: Dad lifts the back of the car with one hand, rolls the new tyre with the other"),
                    drv(1360, 760, 1.1, "yoga", desc="Dad holds the car up standing on one leg; a neighbour with a yoga mat nods approvingly")],
         [("dad changes", .38), ("neighbours", .74)]),
        ("c03_n5", [yard(1500, 760, 1.0, "truck_arrives", "wide", desc="Saturday: a moving truck rolls in and stops in front of the house next door"),
                    yard(1800, 800, 1.5, "maya_out", desc="Maya steps out from behind the truck, camera up, snaps the new house")], [("a girl", .5)]),
        ("c03_n6", [yard(1250, 780, 1.2, "wave_hard", desc="Ben in his yard waves to Maya — too hard: lifts off"),
                    yard(1150, 720, 1.1, "float_fence", desc="Ben floats in a slow arc over the fence and lands in her flower bed")], [("he floats", .35)]),
        ("c03_y1", [yard(1420, 860, 1.8, "maya_fly", "medium", True, desc="Maya lowers her camera: 'Did you just... fly?'")], None),
        ("c03_b2", [yard(1420, 880, 1.9, "ben_garden", "medium", True, desc="Ben stands up in the flowers holding one: 'Gardening.'")], None),
        ("c03_n7", [yard(1420, 860, 1.6, "maya_laughs", "medium", desc="Maya laughs; Ben grins"),
                    yard(1290, 800, 2.6, "ears_red", "close", desc="close: Ben blushing hard, red glow at the sides of his head")], [("ben's ears", .3)]),
        ("c03_n8", [por(1100, 760, 1.2, "knock", desc="Monday: Maya on the porch with a plate of cookies knocks; Ben opens the door"),
                    por(1350, 800, 1.9, "ben_panic", "medium", desc="Ben in the doorway, nervous, can't say no")], [("ben can't", .45)]),
        ("c03_n9", [por(1250, 780, 1.4, "maya_step", desc="Maya steps over the doorstep: her knees buckle, she staggers in under 100 G"),
                    liv(1360, 820, 1.45, "sofa_drop", desc="living room: she drops onto the sofa, it sags into the carpet, she is pinned")], [("sits", .45)]),
        ("c03_y2", [liv(1250, 830, 1.8, "maya_magnetic", "medium", True, desc="pinned Maya, eyes up: 'Is this sofa... magnetic?' Ben hovering")], None),
        ("c03_n10", [ins("living", "cookies_sink", "insert: cookies and plate sinking into the carpet"),
                     liv(1180, 880, 2.4, "camera_lap", "close", desc="close: the camera pressing into Maya's lap like an anvil, she strains")], [("her camera", .5)]),
        ("c03_n11", [sta(1250, 800, 1.25, "maya_crawl", desc="Maya crawls up the stairs, inch by inch; Ben hovers at the bottom; wall clock spins"),
                     sta(1300, 860, 1.9, "step_three", "medium", desc="Maya sprawled on step three, exhausted")], [("she reaches", .6)]),
        ("c03_y3", [sta(1180, 860, 1.75, "maya_hates", "medium", True, desc="Maya on step three, face on the tread: 'Your house hates me.'")], None),
        ("c03_n12", [liv(1150, 620, 1.0, "carry_sofa", desc="Ben carries the sofa with Maya on it over his head toward the door, very gently"),
                     por(800, 640, 1.05, "set_down", desc="porch: Ben lowers the sofa gently onto the boards")], [("very gently", .5)]),
        ("c03_y4", [por(760, 820, 1.7, "same_time", "medium", True, desc="Maya on the sofa on the porch, smiling: 'Same time tomorrow?'")], None),
        # ---------------- c04 THE TURN
        ("c04_n1", [kn(1900, 640, 1.7, "knob_night", desc="night kitchen: Ben stares up at the glowing dial"),
                    ins("kitchen_night", "knob_close", "close: the little knob, Grandpa's yellow tape DON'T")], [("under it", .4)]),
        ("c04_n2", [kn(1800, 600, 1.4, "ben_thinks", desc="Ben in the dark kitchen; thought cloud: Maya climbing the stairs easily")], None),
        ("c04_n3", [ins("kitchen_night", "knob_turn", "close: Ben's fingers try the knob; it doesn't turn; harder")], None),
        ("c04_n4", [ins("kitchen_night", "knob_snap", "SNAP: the knob comes off in his hand"),
                    ins("kitchen_night", "needle_climb", "CLOSE: needle ticks 100 → 101 → 103")], [("and the needle", .4)]),
        ("c04_n5", [kn(1900, 660, 1.6, "knob_pocket", desc="Ben pockets the knob, backs away"),
                    bed(1300, 760, 1.5, "bed_awake", desc="in bed, eyes open, the clock ticking")], [("he goes", .4)]),
        ("c04_n6", [smo(700, 800, 1.45, "car_sunk", desc="morning: Mr. Park's car sunk in the driveway up to its windows")], None),
        ("c04_p1", [smo(560, 820, 1.9, "park_sinkhole", "medium", True, desc="Mr. Park in robe with coffee: 'Another sinkhole?!'")], None),
        # ---------------- c05 THE MACHINE
        ("c05_n1", [ins("kitchen", "dial_140", "close: the dial says 140"),
                    hall(1550, 700, 1.4, "keys_open", desc="Dad lifts the string of three keys; the padlocks click open")], [("dad takes", .3)]),
        ("c05_n2", [base(1200, 640, .95, "basement_reveal", "wide", desc="basement reveal: brass machine big as a truck, humming")], None),
        ("c05_d1", [base(1250, 760, 1.6, "dad_promise", "medium", True, desc="Dad at the machine: 'Your grandpa built it…'")], None),
        ("c05_d2", [base(1200, 760, 1.7, "dad_knob", "medium", True, desc="Dad turns to Ben: 'Ben. Where's the knob?'")], None),
        ("c05_b1", [base(1100, 770, 1.9, "ben_lie", "medium", True, desc="Ben: 'It just fell off.'")], None),
        ("c05_n3", [base(1060, 830, 2.6, "pocket_heavy", "close", desc="close: Ben's hand over the hoodie pocket with the knob")], None),
        ("c05_n4", [sd(1200, 640, .95, "posts_bend", "wide", desc="day three, 200: lamp posts bend toward the house")], None),
        ("c05_n5", [yard(1700, 760, 1.3, "maya_porch_cracks", desc="Maya's porch steps crack; her bike sinks into the lawn; she films it")], None),
        ("c05_y1", [yard(1400, 800, 1.7, "maya_what", "medium", True, desc="Maya: 'Ben. What is happening to this street?'")], None),
        ("c05_b2", [yard(1250, 800, 1.8, "ben_pipes", "medium", True, desc="Ben: 'Old pipes?'")], None),
        ("c05_n6", [yard(1400, 800, 1.8, "maya_no_laugh", "medium", desc="Maya doesn't laugh, lowers the camera")], None),
        ("c05_tv", [city(1200, 640, 1.0, "shop_tv", "wide", True, desc="city skyline, shop-window TV: aerial of the bent street, BREAKING")], None),
        ("c05_n7", [s5(1500, 700, 1.0, "voss_van", desc="day five, 300: white van stops, Dr. Voss with clipboard, workers unroll tape")], None),
        ("c05_v1", [s5(930, 790, 1.45, "voss_out", "medium", True, desc="Voss: 'This is the most important house on Earth. Everybody out. Now.'")], None),
        ("c05_n8", [sdk(1000, 760, 1.15, "family_tape", desc="sunset: family behind yellow tape with four suitcases")], None),
        ("c05_r1", [sdk(900, 800, 1.8, "rosie_somebody", "medium", True, desc="Rosie glaring at the dial in the window: 'Somebody turned that knob…'")], None),
        ("c05_n9", [sdk(760, 820, 2.4, "ben_silent", "close", desc="close: Ben opens his mouth; nothing")], None),
        # ---------------- c06 COST + LOW POINT
        ("c06_n1", [motel(1200, 720, 1.2, "motel_knob", desc="tiny motel room: Dad holds up the knob found in Ben's hoodie")], None),
        ("c06_b1", [motel(1050, 780, 1.8, "ben_confess", "medium", True, desc="Ben: 'I wanted to help Maya.'")], None),
        ("c06_d1", [motel(1240, 780, 1.8, "dad_lied", "medium", True, desc="Dad, quiet: 'You lied to me.'")], None),
        ("c06_n2", [motel(980, 700, 1.0, "dad_leaves", desc="Dad walks out; Rosie puts her headphones on"),
                    mout(1200, 800, 1.5, "dad_curb", desc="outside the motel: Dad sits on the low step, alone")], [("he goes", .3)]),
        ("c06_n3", [sn(700, 760, 1.4, "ben_alone", desc="night: Ben alone at the tape, the kitchen window glowing"),
                    ins("kitchen_night", "dial_600", "the dial through the window: six hundred, cracking")], [("six", .2)]),
        ("c06_n3b", [hn(1200, 660, 1.5, "frame_glow", desc="the door frame, Grandpa's words lit by the dial glow")], None),
        ("c06_n4", [sn(1200, 500, .95, "planes_bend", "wide", desc="sky: a plane bends off its path toward the house; then another")], None),
        ("c06_v1", [sn(1650, 800, 1.7, "voss_satellites", "medium", True, desc="Voss: 'At one thousand, it starts pulling satellites out of the sky.'")], None),
        ("c06_n5", [pn(800, 800, 1.3, "robot_folds", desc="Voss's robot rolls onto the porch, folds like a lawn chair, sinks")], None),
        ("c06_n6", [yn(900, 800, 1.2, "team_pinned", desc="her team pinned to the lawn like stickers")], None),
        ("c06_tv", [city(1200, 640, 1.0, "tv_live", "wide", True, desc="TV: heaviest house on Earth, LIVE, 4 million watching")], None),
        ("c06_n7", [sn(560, 820, 2.2, "ben_looks", "medium", desc="Ben looks at the house; he grew up in it")], None),
        # ---------------- c07 CLIMAX
        ("c07_n1", [sn(600, 780, 1.4, "ben_ducks", desc="Ben ducks under the tape"),
                    pn(700, 760, 1.25, "porch_cement", desc="the porch at 800: boards bow, he leans into it like a storm (heavy walk)")], [("at eight", .25)]),
        ("c07_v2", [sn(1100, 800, 1.7, "voss_stop", "medium", True, desc="Voss: 'Stop that kid!'")], None),
        ("c07_n2", [sn(700, 780, 1.4, "dad_steps", desc="a big shape steps over the tape: Dad")], None),
        ("c07_d1", [pn(800, 780, 1.4, "dad_wait", "medium", True, desc="Dad catches up on the porch: 'Hey. Wait for me.'")], None),
        ("c07_n3", [sn(900, 700, 1.25, "maya_rec", desc="over the shoulder: Maya (REC) + Omar from behind, aimed at the house; Ben + Dad walk in the open door"),
                    sn(860, 760, 1.5, "maya_rec")], [("four", .5)]),
        ("c07_n4", [cr(1290, 700, 1.0, "fridge_squash", desc="900: fridge squashed to a suitcase"),
                    base(960, 600, 1.0, "stairs_creak", desc="the basement stairs creak and start to fold under Ben; Dad steps in on the floor from the left")], [("the basement", .5)]),
        ("c07_n5", [base(960, 600, 1.0, "dad_holds", desc="Dad ducks in under the folding flight, turns and braces his back against its underside")], None),
        ("c07_d2", [base(600, 820, 1.6, "dad_i_hold", "medium", True, desc="Dad: 'I hold. You go.'")], None),
        ("c07_n6", [base(960, 610, 1.0, "why_stairs", desc="wide: Dad holding the folding stairs, Ben above")], None),
        ("c07_b1", [base(560, 620, 1.25, "ben_sorry", "medium", True, desc="Ben on the stairs: 'Dad, I'm so sorry.'")], None),
        ("c07_d3", [base(620, 800, 1.5, "dad_go", "medium", True, desc="Dad: 'Tell me later. Go.'")], None),
        ("c07_n7", [base(840, 640, 1.12, "ben_crawls_down", desc="Ben crawls down step by step"),
                    ins("basement", "recorder_ins", "the recorder labelled BEN taped to the roaring machine")], [("taped", .5)]),
        ("c07_g1", [ins("basement", "recorder_play", "close: Ben's thumb presses play; Grandpa's photo; Grandpa's voice"),
                    base(2010, 760, 2.4, "ben_listens", "close", desc="Ben kneeling at the machine, listening, eyes wet")], [("", .5)]),
        ("c07_n8", [base(2000, 760, 2.4, "laugh_cry", "close", desc="Ben laughs and cries at once")], None),
        ("c07_g2", [ins("basement", "storm_memory", "Grandpa's voice over the old storm memory: the first house taken by the wind")], None),
        ("c07_g3", [ins("kitchen_night", "dial_950", "cutaway: the cracked dial reads 950"),
                    base(1750, 720, 1.5, "lever_reveal", desc="'Pull the red lever. Let it go.' — the lever")], [("pull", .4)]),
        ("c07_n9", [base(1990, 760, 1.6, "lever_pull", desc="990: Ben pulls the lever until his arms shake; it won't move"),
                    ins("kitchen_night", "dial_990", "the dial at 990, cracked, needle shaking")], [("ben pulls", .3)]),
        ("c07_n10", [base(2040, 760, 1.5, "rosie_hands", desc="pink sleeves grab the lever: Rosie, buns flat as pancakes")], None),
        ("c07_r1", [base(2100, 740, 1.7, "rosie_help", "medium", True, desc="Rosie: 'Somebody had to help.'")], None),
        ("c07_b2", [base(2080, 740, 1.75, "bye_grandpa", "medium", True, desc="Ben looks at Grandpa's photo: 'Bye, Grandpa.'")], None),
        ("c07_n11", [ins("kitchen_night", "dial_1000", "the needle touches 1,000"),
                     base(2030, 720, 1.45, "lever_down", desc="the lever clunks down; the glow fades; silence")], [("the lever", .35)]),
        ("c07_n12", [sn(1200, 640, .95, "spring_back", "wide", desc="outside: lamp posts spring up, Mr. Park's car pops out, planes fly straight, Maya cheers")], None),
        # ---------------- c08 RESOLUTION
        ("c08_n1", [ins("kitchen", "dial_one", "the dial on the kitchen wall says 1"),
                    kit(1565, 650, 1.15, "breakfast_one", "wide", desc="morning: the family at breakfast under the dial at 1")], [("", .5)]),
        ("c08_n2", [kn(1250, 760, 1.4, "talk_nightly", desc="Ben and Dad talk at the kitchen island at night")], None),
        ("c08_n2b", [sc(560, 820, 1.6, "park_haunted", desc="Mr. Park circles his clean car with a flashlight")], None),
        ("c08_n3", [base(1300, 720, 1.2, "voss_notebooks", desc="Voss picks up Grandpa's notebook, opens it, flips to the machine sketch"),
                    base(1150, 700, 1.9, "voss_notebooks", "medium")], [("", .5)]),
        ("c08_n4", [up(1300, 780, 1.8, "rosie_hair_up", "medium", desc="Rosie's buns stand up on their own; she hates it, loves it")], None),
        ("c08_o1", [por(1250, 800, 1.6, "omar_in", "medium", True, desc="Omar steps over the doorstep: nothing happens; 'Legs still work. I'm coming in.'")], None),
        ("c08_n5", [hall(1330, 680, 1.05, "new_marks", desc="door frame: Mom draws new marks; Rosie hands Maya the pencil; Ben's ears red")], None),
        ("c08_n6", [ins("hallway", "we_did", "close: under Grandpa's words Ben writes WE DID.")], None),
        ("c08_n7", [kit(1100, 760, 1.0, "apple_bounce", "wide", desc="MIRROR of shot 1: Ben drops an apple, it bounces, Maya catches it, Mom blinks")], None),
        ("c08_m1", [kit(1580, 780, 1.7, "mom_huh", "medium", True, desc="Mom: 'Huh. Look at that.'")], None),
        ("c08_n8", [kit(1200, 700, 1.0, "final_wide", "wide", desc="family + Maya + Omar in the kitchen, the dial at 1, push out")], None),
    ]
    for lid, beats, cues, *ms in cuts:
        r.cut(lid, beats, cues=cues, min_seconds=ms[0] if ms else 2)


# ------------------------------------------------------------------ painters
def placeholder(k):
    c, sh = k.c, k.shot
    gradient(c, 0, 0, 2400, 1350, "cfd6e0", "aab5c4")
    box(c, 300, 380, 1800, 560, "f4f6f9", 30)
    label(c, f"PLACEHOLDER  {sh.id}  ·  stage: {sh.stage}", 1200, 450, 44, "c63c3c")
    words = (DESC.get(sh.action) or sh.action).split()
    rows, cur = [], ""
    for w in words:
        if len(cur) + len(w) > 62:
            rows.append(cur); cur = w
        else:
            cur = (cur + " " + w).strip()
    rows.append(cur)
    for j, row in enumerate(rows[:5]):
        label(c, row, 1200, 560 + j * 64, 40, "2a2f3a")
    label(c, "“" + sh.line["text"][:80] + "”", 1200, 880, 32, "5a6070")


def play(c, shot, u, t, rigs):
    k = Ctx(c, shot, u, t, rigs)
    fn = ACT.get(shot.action)
    if fn is None:
        placeholder(k)
        return
    fn(k)


def overlay(c, shot, u, t, camera):
    """Screen-space: flashback warmth for Omar-age-9 shots and the wedding photo. No captions."""
    if shot.action in C01.FLASHFWD:                       # flash-forward: cold, desaturated, dark edges, a flicker
        c.set_source_rgba(.10, .16, .30, .26 + .04 * math.sin(t * 31)); c.paint()
        c.save()
        g = __import__("cairo").RadialGradient(960, 540, 260, 960, 540, 1000)
        g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, .05, .6)
        c.set_source(g); c.paint(); c.restore()
    if shot.action in C02.FLASHBACK or shot.action == "storm_memory":
        c.set_source_rgba(.62, .46, .26, .30); c.paint()
        c.save()
        g = __import__("cairo").RadialGradient(960, 540, 300, 960, 540, 1100)
        g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, .25, .15, .05, .55)
        c.set_source(g); c.paint(); c.restore()


NO_DRIFT = {"dad_leaves", "new_marks", "voss_out", "stairs_creak", "dad_holds", "dad_i_hold", "why_stairs", "ben_sorry",
            "dad_go", "ben_crawls_down", "dad_stairs_ff"}            # stairs at the set's left edge (Ben on the treads)       # people near both frame edges: cancel core drift (QA EDGE_CUT)


def move(cam, shot, u):
    if shot.action in NO_DRIFT:
        cam = dict(cam); cam["cx"] -= 60 * shot.drift * u / cam["z"]
    for mod in MODS:
        cam = mod.move(cam, shot, u)
    return cam
