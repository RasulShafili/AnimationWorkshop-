"""c04 then it gets bigger · c05 the turn (Mr. Pell) · c06 cost wave 1"""
from gprops import *
from gsh_a import med, cu, SIT
VANS = B(lambda f, c: [van(c, x, YF + 60) for x in (500, 1900)])
def tv_pell(c, x, y, w, h, f):
    box(c, x, y, w, h, "e8dcc8", 0); draw_char(c, CAST["PELL"], x + w * .5, y + h * .95, h * .8, {"sit": True, **LAP, "emo": "sad", "face": .2})
    for j in range(6): box(c, x + w * .1 + j * w * .05, y + h * .55, w * .03, h * .1, "e8b84a", 2)
    lower_third(c, x, y, w, h, "MAN, 81, SPENT SAVINGS ON CANDLES")
def tv_granny(c, x, y, w, h, f):
    box(c, x, y, w, h, "bcd8f0", 0); draw_char(c, CAST["JUNE"], x + w * .5, y + h * .98, h * .8, {"emo": "happy", "face": .2}); lower_third(c, x, y, w, h, "GRANNY TWELVE: 74 YEARS OLD, AGAIN")
# ---- c04
X("c04_n1", None, "living_room", (1200, 700, 1.0), None, [("KAI", 1100, YF, None, {"face": .5, "ra": (1.3, .8), "emo": "happy"}), ("JUNE", 1500, YF, None, {"la": (-2.9, 0), "ra": (2.9, 0), "emo": "happy", "bob": -40})],
  [lambda f, c: box(c, 1250, 640, 70, 120, "1a1a22", 10)], name="kai_films")
X("c04_n1", "It", "white_d", None, None, [], [], post=[lambda f, c: phone(c, 960, 540, 1.6, lambda c, x, y, w, h, f: views(c, x, y, w, h, int(2_000_000 * ease(f.p * 1.2)) ))], name="views_up")
X("c04_n2", None, "street", (1200, 700, 1.0), (1250, 700, 1.05), [("REPORTER", 1250, YF, None, {"face": -.3, "ra": (1.2, .9)}), ("JUNE", 1600, YF, None, {"face": -.4}), ("K0", 900, YF), ("K5", 2000, YF)], [VANS])
X("c04_n2", "A", "street", med(1450, 600, 1.5), None, [("REPORTER", 1300, YF, None, {"face": .6, "ra": (1.4, .9)}), ("JUNE", 1600, YF, None, {"face": -.5, "emo": "smile"})], [lambda f, c: box(c, 1440, 690, 30, 60, "222228", 6)])
X("c04_june6", None, "street", cu(1600, 520, 2.2), None, [("JUNE", 1600, YF, None, {"face": -.3, "emo": "smile"})], [lambda f, c: box(c, 1440, 690, 30, 60, "222228", 6)])
X("c04_n3", None, "kitchen", (1200, 700, 1.1), None, [("SCI", 1450, YF, None, {"face": -.5, "la": (.4, 1.2)}), ("JUNE", 1050, YF, None, {"sit": True, **LAP, "face": .6})])
X("c04_n3", "Grandma", "kitchen", med(1300, 600, 1.6), None, [("SCI", 1450, YF, None, {"sit": True, **LAP, "emo": "shock", "face": -.4}), ("JUNE", 1150, YF, None, {"face": .6, "emo": "angry", "ra": (1.3, .4)})],
  [lambda f, c: txt(c, "180/110", 1300, 620, 50, (.85, .15, .2))])
X("c04_n4", None, "tv_studio", (1200, 700, 1.0), None, [("REPORTER", 1200, YF, None, {"face": 0, "ra": (1.0, .8)})], [], name="news_math")
X("c04_n4", "If", "tv_studio", (1200, 600, 1.5), None, [], [lambda f, c: txt(c, "12 + 172 = 184", 1200, 600, 110, (1, 1, 1))])
X("c04_n4", "The", "white_d", None, None, [], [], post=[lambda f, c: phone(c, 960, 540, 1.6, lambda c, x, y, w, h, f: views(c, x, y, w, h, 48_000_000 + int(9_000_000 * f.p)))])
X("c04_n5", None, "bedroom", cu(1100, 520, 2.3), None, [("LEO", 1100, YF, None, {"face": .3, "emo": "smile", "look": (.6, -.4)})])
X("c04_n5", "You", "street", (1200, 700, 1.0), None, [("LEO", 1350, YF, None, {"face": -.4, "emo": "happy", "ra": (1.5, .2)}), ("JUNE", 1000, YF, None, {"face": .4})],
  [B(lambda f, c: (table(c, 1150, 1550, 860, "e0e0e8"), sign(c, 1350, 500, "$10 SELFIE")))])
X("c04_leo1", None, "street", med(1350, 520, 1.7), None, [("LEO", 1350, YF, None, {"face": -.2, "emo": "happy", "la": (-2.5, 0), "ra": (2.5, 0)})], [B(lambda f, c: sign(c, 1350, 560, "$10 SELFIE"))])
X("c04_n6", None, "street", (1200, 700, 1.0), (1500, 700, 1.0), [(f"K{j % 8}", 600 + j * 170, YF, None, {"face": -.6}) for j in range(10)] + [("JUNE", 400, YF, None, {"face": .5, "emo": "smile"})])
X("c04_n6", "By", "bedroom", (1200, 980, 2.6), None, [], [lambda f, c: shoebox(c, 1200, 1060, 1.4, .3 + .7 * f.p)])
X("c04_n6", "Grandma", "street", med(1100, 520, 1.7), None, [("JUNE", 1100, YF, None, {"face": .5, "emo": "sad", "ra": (1.2, 1.3)}), ("K3", 1400, YF, None, {"face": -.5, "emo": "happy"})])
X("c04_n7", None, "bedroom", cu(1100, 520, 2.4), None, [("LEO", 1100, YF, None, {"face": .2, "emo": "happy", "look": (.0, -.8)})], [lambda f, c: sparkles(c, 1180, 560, int(f.u * 30), spread=90)])
X("c04_n7", "You", "white_d", (1200, 675, 1.3), None, [], [lambda f, c: [candle_box(c, 900 + (j % 4) * 200, 700 + (j // 4) * 160, 1.3) for j in range(int(min(12, 2 + f.u * 4)))]])
X("c04_n7", "Twenty", "bedroom", med(1100, 520, 1.6), None, [("LEO", 1100, YF, None, {"face": .5, "emo": "happy", "ra": (1.6, .3)})], [lambda f, c: candle_box(c, 1290, 760, 1.2)])
X("c04_n8", None, "white_d", None, None, [], [], post=[lambda f, c: phone(c, 960, 540, 1.6, lambda c, x, y, w, h, f: (txt(c, "SOLD OUT", x + w / 2, y + h * .4, w * .16, (.85, .15, .2)), txt(c, "9:00", x + w / 2, y + h * .55, w * .12)))])
X("c04_n8", "You", "street", (1200, 700, 1.0), None, [("LEO", 1200, YF, None, {"emo": "happy"})], [lambda f, c: [box(c, 300 + j * 230, 860 - (j % 2) * 120, 200, 140, "c8a46a", 6, "8a6a3a") for j in range(8)]])
X("c04_kai2", None, "street", med(1000, 520, 1.6), None, [("KAI", 1000, YF, None, {"face": .5, "ra": (1.3, .6), "emo": "angry"}), ("LEO", 1350, YF, None, {"face": -.4})], [lambda f, c: candle_box(c, 1150, 740, 1.)])
X("c04_leo2", None, "street", cu(1350, 520, 2.3), None, [("LEO", 1350, YF, None, {"face": -.4, "emo": "smile"})])
X("c04_june7", None, "street", med(1050, 520, 1.7), None, [("JUNE", 1050, YF, None, {"face": .5, "emo": "sad"}), ("LEO", 1400, YF, None, {"face": .2, "look": (.4, .6)})])
X("c04_n9", None, "bedroom", med(1150, 520, 1.6), None, [("LEO", 1150, YF, None, {"sit": True, **LAP, "emo": "happy", "look": (0, .9)})], [lambda f, c: shoebox(c, 1150, 1020, 1.1)])
X("c04_n9", "But", "living_room", (1200, 700, 1.0), (1200, 700, 1.08), [("PELL", 1150, YF, None, {"sit": True, **LAP, "emo": "neutral", "face": .4})], [lambda f, c: [candle_box(c, 1500 + j * 110, 900, .9) for j in range(4)]], grade="night")
# ---- c05 turn
X("c05_n1", None, "living_room", (1200, 700, 1.0), None, [("LEO", 1100, YF, None, {"sit": True, **LAP, "face": .6})], [lambda f, c: tv(c, 1350, 520, 560, tv_pell, f)])
X("c05_n1", "Eighty", "white_d", None, None, [], [], post=[lambda f, c: tv(c, 260, 120, 1400, tv_pell, f)], name="tv_pell_full")
X("c05_n1", "He", "living_room", (1200, 700, 1.0), (1150, 720, 1.06), [("PELL", 1100, YF, None, {"sit": True, **LAP, "emo": "sad", "face": .3})],
  [lambda f, c: [cake(c, 1500 + j * 25, 900, 1, 1, f.t + j, .6) for j in range(10)]], grade="night")
X("c05_pell1", None, "living_room", cu(1100, 600, 2.4, sit=True), None, [("PELL", 1100, YF, None, {"sit": True, **LAP, "emo": "cry", "face": .1})], grade="night")
X("c05_n2", None, "living_room", (1500, 860, 2.4), None, [], [lambda f, c: [cake(c, 1400 + j * 40, 900, 1, clamp(1 - f.u * .6 + j * .1), f.t + j, .7) for j in range(6)]], grade="night")
X("c05_n2", "And", "white_d", None, None, [], [], post=[lambda f, c: tv(c, 260, 120, 1400, lambda c, x, y, w, h, f: (box(c, x, y, w, h, "e8dcc8", 0),
   draw_char(c, CAST["PELL"], x + w * .3, y + h * .95, h * .7, {"emo": "sad"}), draw_char(c, CAST["LEO"], x + w * .7, y + h * .95, h * .7, {"emo": "happy", "ra": (1.4, .2)}), lower_third(c, x, y, w, h, "WHO SOLD THE CANDLES?")), f)])
# ---- c06 cost wave 1
X("c06_n1", None, "bedroom", med(1150, 520, 1.6), None, [("LEO", 1150, YF, None, {"sit": True, **LAP, "emo": "sad", "look": (0, .9)})], [lambda f, c: box(c, 1080, 820, 140, 90, "1a1a22", 10)])
X("c06_n1", "You", "white_d", None, None, [], [], post=[lambda f, c: phone(c, 960, 540, 1.6, lambda c, x, y, w, h, f: [box(c, x + 20, y + 40 + j * 80, w - 40, 60, (.9, .9, .95) if j >= int(f.u * 3) else (1, 1, 1), 8) for j in range(6)])])
X("c06_n2", None, "street", med(1200, 520, 1.4), None, [("KAI", 1000, YF, None, {"face": .5, "emo": "angry", "ra": (1.3, .6)}), ("LEO", 1400, YF, None, {"face": -.5, "emo": "angry"})])
X("c06_n2", "The", "school_gate", (1200, 700, 1.0), None, [("KAI", 900, YF, None, {"face": -.6, "emo": "sad"}), ("LEO", 1600, YF, None, {"face": .3, "emo": "sad"})])
X("c06_kai3", None, "school_gate", med(900, 520, 1.7), None, [("KAI", 900, YF, None, {"face": .4, "emo": "sad"})])
X("c06_n3", None, "classroom", (1200, 700, 1.0), None, [("JUNE", 1000, YF, None, {"face": .5, "emo": "happy"}), ("PRIYA", 1500, YF, None, {"face": -.5, "emo": "happy"})], [B(lambda f, c: (easel(c, 750), easel(c, 1750)))])
X("c06_n3", "They", "classroom", med(1250, 520, 1.5), None, [("JUNE", 1100, YF, None, {"face": .5, "emo": "happy", "mouth": .5}), ("PRIYA", 1400, YF, None, {"face": -.5, "emo": "happy", "mouth": .5})])
X("c06_n3", "They", "hallway", (1200, 700, 1.0), None, [("LEO", 700, YF, None, {"face": .7, "emo": "sad"}), ("JUNE", 1600, YF, None, {"face": .3, "emo": "happy"}), ("PRIYA", 1850, YF, None, {"face": -.3, "emo": "happy"})], n=2)
X("c06_n4", None, "bedroom", cu(1100, 520, 2.4), None, [("LEO", 1100, YF, None, {"face": .2, "emo": "angry", "look": (.5, .3)})], grade="sad")
X("c06_n4", "Without", "white_d", None, None, [], [], post=[lambda f, c: phone(c, 960, 540, 1.6, lambda c, x, y, w, h, f: (txt(c, "GRANNY TWELVE LIVE", x + w / 2, y + h * .3, w * .09), txt(c, "$1,000,000", x + w / 2, y + h * .45, w * .15, (.1, .6, .3)),
   txt(c, "CITY STADIUM", x + w / 2, y + h * .58, w * .08), box(c, x + w * .2, y + h * .7, w * .6, h * .09, "2f7de1", 12), txt(c, "BOOK", x + w / 2, y + h * .765, w * .08, (1, 1, 1))))])
X("c06_n4", "Forty", "stadium_x", (1200, 600, 1.0), (1200, 640, 1.05), [], [], grade="night")
X("c06_leo3", None, "kitchen", med(1250, 520, 1.5), None, [("LEO", 1400, YF, None, {"face": -.5, "emo": "smile", "ra": (1.0, .5)}), ("JUNE", 1050, YF, None, {"face": .5, "emo": "sad"})])
X("c06_n5", None, "kitchen", cu(1050, 520, 2.4), None, [("JUNE", 1050, YF, None, {"face": .5, "emo": "sad"})])
X("c06_n5", "Then", "hallway", (1200, 700, 1.0), None, [("JUNE", None, YF, None, {"x": lambda f: 1300 + f.u * 150, "walk": 1.2, "face": .6, "emo": "sad"}), ("LEO", 800, YF, None, {"face": .6})])
X("c06_n5", "Through", "bedroom_night", (1200, 700, 1.0), (1200, 700, 1.06), [("LEO", 1100, YF, None, {"sit": True, **LAP, "emo": "sad", "face": -.6, "look": (-.9, 0)})], [lambda f, c: txt(c, "click", 500, 500 + 30 * math.sin(f.t * 3), 50, (.7, .7, .9))], grade="night")
X("c06_n6", None, "street", (1200, 700, 1.0), None, [("PELL", 900, YF, None, {"face": .6, "emo": "sad"}), ("LEO", 1450, YF, None, {"face": -.5})], [B(lambda f, c: (table(c, 1250, 1650, 860, "e0e0e8"), sign(c, 1450, 500, "$10 SELFIE")))])
X("c06_n6", "He", "street", cu(900, 600, 2.4), None, [("PELL", 900, YF, None, {"face": .5, "emo": "sad", "mouth": .3})])
X("c06_n6", "And", "street", cu(1450, 520, 2.3), None, [("LEO", 1450, YF, None, {"face": -.5, "emo": "smile", "ra": (1.0, .6)})], [lambda f, c: candle_box(c, 1250, 740, 1.)])
