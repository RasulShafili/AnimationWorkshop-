"""Upload package for a finished film → ~/Desktop/YouTube_uzun_videolar/<film>/ (or --dest DIR).

    fk <film> package [--dest DIR] [--force] [--no-copy] [--chapters]
    python3 longform25/pipeline/filmkit/package.py <film> [same options]

Writes title.txt, description.txt, tags.txt, short_text.txt, gemini_thumb_prompt.txt (house neon-night STYLE BLOCK +
A/B/C variants), chapters.txt (if out/global.json exists) and copies out/final.mp4 as "<title>.mp4", the Short
(out/SHORT*.mp4) and final_sheet.jpg (out/final_sheet.jpg, else built from final.mp4 with ffmpeg).

Sources, in priority order (a script cannot invent good copy — creative fields come from the film, else drafts):
  1. film.toml [package] (or <film>/package.toml, or --cfg FILE): title, hook, question, topic, tags, facts,
     town, hero_look, girl_look, mood, [[package.thumb]] {label, top, yellow, scene, bubble}.
  2. derived: title ← film.toml title; hook ← short/lines.py narration (the "Except Ben" pitch) or c01 narration;
     cast/hero/girl ← "Cast:" in the lines.py docstring; town line ← short/lines.py "In this town, …";
     facts ← NOTES.md section "Is any of this real?"; thumb drafts ← lines.py chapter comments (HOOK / CLIMAX) and
     the girl's shortest line. Every derived creative field is listed as DRAFT in the report — read and edit those.
Owner rules checked: title ≤ 60 chars, ≤ 5 hashtags per text, English (ASCII + … ’ “ ” – —), tag line ≤ 500 chars.
Description has NO chapters by default (story-longform "Description rule", owner 2026-12-12); --chapters adds them.
Never overwrites an existing package file without --force.
"""
import argparse
import json
import re
import shutil
import subprocess
import sys
import tomllib
from pathlib import Path

PKG_ROOT = Path.home() / "Desktop" / "YouTube_uzun_videolar"
CHANNEL_TAG = "whatifville"
OK_CHARS = set("…’‘“”–—✦×")

STYLE_BLOCK = """STYLE BLOCK:
YouTube thumbnail, 16:9, 1280x720, bold 2D cartoon illustration with soft glossy shading (polished vector cartoon,
not a 3D render, not a photo). Characters: original cartoon cast with round GLOSSY JET-BLACK ball heads with a white
specular highlight on top, big white oval eyes with black pupils, expressive eyelids, white smile lines, pink blush
ovals on the cheeks; hoodies; round black mitten hands. Thick dark outlines.
COLOUR MOOD: night scene in deep navy and indigo (#141a3a to #2a1f4f) with {mood} and soft bokeh
in the blurred background; the hero has a bright NEON MAGENTA-PINK rim light / glowing outline (#ff2fd0) around his
head and shoulders; small gold four-point sparkles around him.
Strong contrast: characters bright, background dark and slightly blurred. Characters big, cropped at the bottom edge.
ONE glowing speech bubble with a neon-pink outline and pink outer glow.
TOP TEXT: huge bold rounded sans-serif in curly quotes, white with ONE word in bright yellow (#ffe23a), thick black
outline, soft dark drop shadow, centred at the top, readable on a phone.
No other text, no logo, no watermark, no real people, no brands."""


# ---------------------------------------------------------------- reading the film
def read_lines(path):
    """(docstring, L, chapter_comments{ch: text}) from a lines.py without importing it."""
    src = path.read_text()
    ns = {}
    exec(compile(src, str(path), "exec"), ns)
    chapters = {}
    for m in re.finditer(r"^#\s*(c\d\d)\s+(.+)$", src, re.M):
        chapters.setdefault(m.group(1), m.group(2).strip())
    return ns.get("__doc__") or "", ns.get("L", []), chapters


def split_top(s, sep=","):
    """Split on sep outside parentheses."""
    out, depth, cur = [], 0, ""
    for ch in s:
        depth += ch == "("
        depth -= ch == ")"
        if ch == sep and depth == 0:
            out.append(cur)
            cur = ""
        else:
            cur += ch
    out.append(cur)
    return [x.strip() for x in out if x.strip()]


def parse_cast(doc):
    """'Cast: BEN (17, BLUE hoodie …), ROSIE (…)' → [(NAME, desc)] (first = hero)."""
    m = re.search(r"Cast:\s*(.+?)(?:\n[A-Z][a-z]+ [a-z]+:|\nL = |\Z)", doc, re.S)
    if not m:
        return []
    cast = []
    for item in split_top(" ".join(m.group(1).split())):
        item = re.sub(r"^YOU\s*=\s*", "", item)
        mm = re.match(r"([A-Z][A-Z .']+?)\s*\((.*)\)\s*\.?$", item)
        if mm:
            cast.append((mm.group(1).strip(), mm.group(2).strip()))
    return cast


def toml_cfg(film_dir, extra):
    cfg = tomllib.loads((film_dir / "film.toml").read_text()) if (film_dir / "film.toml").exists() else {}
    pkg = dict(cfg.get("package", {}))
    for p in [film_dir / "package.toml"] + ([Path(extra)] if extra else []):
        if p.exists():
            d = tomllib.loads(p.read_text())
            pkg.update(d.get("package", d))
    return cfg, pkg


def notes_facts(notes):
    m = re.search(r"Is any of this real\?\s*\n((?:\s*[-*] .+\n?)+)", notes)
    return [re.sub(r"^\s*[-*]\s*", "", x).strip() for x in m.group(1).strip().splitlines()] if m else []


def fmt_t(s):
    s = int(round(s))
    return f"{s // 3600}:{s // 60 % 60:02d}:{s % 60:02d}" if s >= 3600 else f"{s // 60}:{s % 60:02d}"


def chapter_name(raw):
    """'c03 THE TRUCK 1:55-3:00 — replay…' comment tail → 'The Truck'."""
    head = re.split(r"\s+[—–-]\s+|\s+\d+:\d\d", raw)[0]
    head = re.sub(r"\(.*?\)", "", head).replace("→", "-").strip(" +")
    small = {"a", "an", "and", "at", "but", "for", "in", "of", "on", "or", "the", "to"}
    acr = {"TV", "AI", "CEO", "DNA", "IQ", "USA", "UK", "NASA", "VIP"}
    words = [w if w in acr else w.lower() if i and w.lower() in small else w.capitalize()
             for i, w in enumerate(head.split())]
    return " ".join(words) or "Chapter"


def lower_first(s):
    return s if re.match(r"I\b", s) else s[:1].lower() + s[1:]


def cast_look(name, desc):
    """'BEN', '17, BLUE hoodie …; — sewn by …' → 'Ben (17): BLUE hoodie …' (drops '— notes' after a dash)."""
    desc = re.split(r"\s+[—–]\s+", desc)[0].strip(" ,")
    desc = re.sub(r",\s*(house hero|light skin|THUMBNAIL GIRL)\b", "", desc)
    age = re.match(r"(\d+),\s*(.*)", desc)
    return f"{name.title()} ({age.group(1)}): {age.group(2)}" if age else f"{name.title()}: {desc}"


# ---------------------------------------------------------------- building texts
class Pkg:
    def __init__(self, film_dir, cfg_file=None):
        self.dir = Path(film_dir).resolve()
        self.cfg, self.p = toml_cfg(self.dir, cfg_file)
        self.drafts, self.warn = [], []
        self.doc, self.L, self.chap = read_lines(self.dir / self.cfg.get("modules", {}).get("lines", "lines.py"))
        sl = self.dir / self.cfg.get("short", {}).get("lines", "short/lines.py")
        self.short_L = read_lines(sl)[1] if sl.exists() else []
        self.notes = (self.dir / "NOTES.md").read_text() if (self.dir / "NOTES.md").exists() else ""
        self.cast = parse_cast(self.doc)
        self.hero = self.p.get("hero") or self._hero()

    def _hero(self):
        """short 'Except X.' line > cast entry in a BLUE hoodie (house hero) > first cast name > Ben."""
        for _, _, who, t in self.short_L:
            m = re.search(r"\bExcept (\w+)\.", t)
            if who == "N" and m:
                return m.group(1)
        blue = [n for n, d in self.cast if re.search(r"\bBLUE hoodie", d)]
        return (blue or [n for n, _ in self.cast] or ["Ben"])[0].title()

    def get(self, key, fallback, what=None):
        if self.p.get(key):
            return self.p[key]
        val = fallback()
        if val and (what or key) not in self.drafts:
            self.drafts.append(what or key)
        return val

    # -- title
    def title(self):
        t = self.p.get("title") or self.cfg.get("title") or self.dir.name
        return t.strip()

    # -- description
    def hook(self):
        def derive():
            narr = [t for _, _, who, t in self.short_L if who == "N"]
            narr = [re.sub(r"^Except \w+\.\s*", "", t) for t in narr if not t.startswith("In this town")]
            narr = [t for t in narr if t]
            body = []
            for t in narr:
                t = re.sub(r"\s*Watch the full video[^.]*\.", "", t)
                t = re.sub(r"\s*(Will|Can|Does|Is) [^.?]*\?$", "", t) if body else t  # drop the short's cliff question
                if t:
                    body.append(t)
            if not body:   # no short: first narration lines of chapter 1
                body = [t for ch, _, who, t in self.L if who == "N" and ch == "c01"][:4]
            return " ".join(body)
        return self.get("hook", derive, "hook (description paragraph)")

    def question(self):
        def derive():
            m = re.match(r"What If (You|Your)\b(.*?)[?…]*$", self.title(), re.I)
            if not m:
                return "What would you do? Tell us in the comments."
            rest = m.group(2).split("…")[0].strip(" ?")
            names = {n.title() for n, _ in self.cast}
            rest = " ".join(w if w in names or re.match(r"I\b", w) else w.lower() for w in rest.split())
            return f"What would you do if {m.group(1).lower()} {rest}? Tell us in the comments."
        q = self.get("question", derive, "question line")
        return q if "comments" in q else q.rstrip() + " Tell us in the comments."

    def topic(self):
        def derive():   # fallback: longest content word of the title
            words = [w for w in re.findall(r"[A-Za-z]+", self.title())
                     if w.lower() not in {"what", "if", "you", "your", "were", "every", "even", "could", "the", "but",
                                          "to", "be", "was", "and", "an", "a", "of", "day", "never", "became"}]
            return max(words, key=len).capitalize() if words else "Story"
        return re.sub(r"[^A-Za-z0-9]", "", self.get("topic", derive, "topic hashtag"))

    def facts(self):
        f = self.p.get("facts") or notes_facts(self.notes)
        if not f:
            self.warn.append("no facts: add [package] facts = [...] or a NOTES.md 'Is any of this real?' list "
                             "(every published package has one)")
        return f

    def chapters(self):
        g = self.dir / "out" / "global.json"
        if not g.exists():
            return []
        lines = json.loads(g.read_text())["lines"]
        seen, out = set(), []
        for ln in lines:
            ch = ln.get("ch")
            if ch and ch not in seen:
                seen.add(ch)
                out.append((0.0 if not out else ln["t0"], chapter_name(self.chap.get(ch, ch))))
        return out

    def description(self, with_chapters):
        parts = [self.hook(), self.question(), f"#WhatIf #AnimatedStory #{self.topic()}"]
        ch = self.chapters()
        if with_chapters and ch:
            parts.append("\n".join(f"{fmt_t(t)} {n}" for t, n in ch))
        f = self.facts()
        if f:
            parts.append("Is any of this real?\n" + "\n".join(f"- {x}" for x in f))
        return "\n\n".join(parts) + "\n"

    # -- tags
    def tags(self):
        t = self.title().rstrip("?…. ").replace("…", " ")
        t = " ".join(t.split()).lower()
        base = ["what if", t]
        core = re.sub(r"^what if (you |your )?", "", t)
        core = re.sub(r"^(were|was|could|had) (the )?", "", core)
        if core and core != t:
            base.append(core)
        base.append(f"except {self.hero.lower()}")
        extra = self.p.get("tags") or []
        if not extra:
            self.drafts.append("tags (only generic ones; add [package] tags = [...] topic words)")
        out = []
        for x in base + list(extra) + ["animated story", "cartoon story", CHANNEL_TAG]:
            x = x.strip().lower()
            if x and x not in out:
                out.append(x)
        while len(", ".join(out)) > 500 and len(out) > 5:
            out.pop(-4)
        return ", ".join(out) + "\n"

    # -- short
    def short_text(self):
        def derive():
            for _, _, who, t in self.short_L:
                m = re.match(r"(In this town, [^.]+\.)", t)
                if who == "N" and m:
                    return m.group(1)
            return f"In this town, everybody is normal."
        town = self.get("town", derive, "short town line")
        if not town.lower().startswith("in this town"):
            town = "In this town, " + lower_first(town)
        town = town.rstrip(" .") + "."
        return f"{town} Except {self.hero}.\n\n#shorts #whatif #animation #{self.topic().lower()}\n"

    # -- thumbnail prompt
    def look(self, name_hint, key):
        if self.p.get(key):
            return self.p[key]
        for name, desc in self.cast:
            if name_hint(name, desc):
                self.drafts.append(f"{key} (from Cast line)")
                return cast_look(name, desc)
        return ""

    def thumb(self):
        title = self.title()
        hero = self.look(lambda n, d: n.title() == self.hero, "hero_look")
        girl = self.look(lambda n, d: re.search(r"crush|THUMBNAIL GIRL", d, re.I) is not None, "girl_look")
        mood = self.p.get("mood") or "warm amber street lights"
        variants = self.p.get("thumb") or self.thumb_drafts(girl)
        out = [f'THUMBNAIL PROMPTS — "{title}"  (neon-night house look, crush angle; A/B/C for Test & compare)',
               "Paste the STYLE BLOCK first, then one variant.", "", STYLE_BLOCK.format(mood=mood), ""]
        out += [f"Hero: {hero}" if hero else "", f"Girl: {girl}" if girl else "", ""]
        for i, v in enumerate(variants):
            label = v.get("label") or "ABC"[i]
            top, yellow = v.get("top", ""), v.get("yellow", "")
            out.append(f'{label} — "{top}"   ({v.get("where", "")})'.replace("   ()", ""))
            out.append("Scene: " + v.get("scene", "").strip())
            if v.get("bubble"):
                out.append(f'Neon-pink speech bubble from {v.get("bubble_from", "the girl")}: "{v["bubble"]}"')
            if top:
                rest = top.replace(yellow, "").strip() if yellow else ""
                spec = f'"{yellow}" yellow' + (f', the rest white' if rest else "") if yellow else "white"
                out.append(f"Top text: “{top}” — {spec}.")
            out.append("")
        return "\n".join(x for i, x in enumerate(out) if x or (i and out[i - 1])).rstrip() + "\n"

    def thumb_drafts(self, girl):
        """A = hook moment (power visible, answers the title), B = middle chapter (crush angle), C = climax."""
        self.drafts.append("thumbnail variants A/B/C (auto drafts from chapter comments — rewrite the scenes)")
        girl_name = re.split(r"[ :(]", girl)[0] if girl else ""
        gl = sorted({t for _, _, w, t in self.L if girl_name and w.title() == girl_name and len(t.split()) <= 7},
                    key=len)
        bub = [lower_first(t.rstrip(".!")) + ".." for t in gl] or ["no way.."]
        chaps = [v for _, v in sorted(self.chap.items())]
        pick = lambda key, default: next((v for v in chaps if key in v.upper()), default)
        a = pick("HOOK", chaps[0] if chaps else "")
        c = pick("CLIMAX", chaps[-2] if len(chaps) > 1 else a)
        b = chaps[len(chaps) // 2 - 1] if len(chaps) > 3 else a
        power = re.sub(r"^What If (You|Your)\s*((were|was|could|had)\s+)?", "", self.title(), flags=re.I)
        power = power.rstrip("?….").lower()
        scene = lambda raw: re.split(r"\s+[—–]\s+", raw, 1)[-1].rstrip(" .;") + "."

        def mk(where, raw, i):
            return {"where": where, "top": "<≤ 4 words that ANSWER the title>", "yellow": "",
                    "scene": (f"{scene(raw)} LEFT, big (head ~40 % of image height): {self.hero}, the power VISIBLE "
                              f"({power}), calm smug half-lidded eyes, magenta rim glow, gold sparkles. RIGHT: "
                              f"{girl_name or 'the girl'}, both hands on her blushing cheeks, tiny hearts floating up."),
                    "bubble": bub[i % len(bub)]}
        self.warn.append("thumbnail top texts are placeholders: write ≤ 4 words that ANSWER the title, one yellow word")
        return [mk("hook moment — answers the title", a, 0), mk("middle — crush angle", b, 1), mk("climax", c, 2)]


# ---------------------------------------------------------------- checks + files
def check_text(name, text, warn):
    tags = re.findall(r"(?<!\w)#\w+", text)
    if len(tags) > 5:
        warn.append(f"{name}: {len(tags)} hashtags (max 5)")
    bad = sorted({c for c in text if ord(c) > 0x24F and c not in OK_CHARS})   # Latin accents (names) are fine
    if bad and name != "gemini_thumb_prompt.txt":
        warn.append(f"{name}: non-English characters {''.join(bad)!r}")


def safe_name(title):
    return re.sub(r'[\\/:*?"<>|]', "", title).strip(" .") + ".mp4"


def make_sheet(video, dst, cols=4, every=15):
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                                str(video)], capture_output=True, text=True).stdout or 0)
    rows = max(1, int(dur // every) // cols + 1)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(video), "-vf",
                    f"fps=1/{every},scale=640:-2,drawtext=text='%{{pts\\:hms}}':x=8:y=8:fontsize=22:fontcolor=white:"
                    f"box=1:boxcolor=black@0.6,tile={cols}x{rows}", "-frames:v", "1", "-q:v", "3", str(dst)],
                   check=True)


def run(film_dir, dest=None, force=False, copy=True, with_chapters=False, cfg_file=None):
    pk = Pkg(film_dir, cfg_file)
    dest = Path(dest) if dest else PKG_ROOT / pk.dir.name
    dest.mkdir(parents=True, exist_ok=True)
    title = pk.title()
    if len(title) > 60:
        pk.warn.append(f"title is {len(title)} chars (max 60)")
    files = {"title.txt": title + "\n", "description.txt": pk.description(with_chapters), "tags.txt": pk.tags(),
             "short_text.txt": pk.short_text(), "gemini_thumb_prompt.txt": pk.thumb()}
    ch = pk.chapters()
    if ch:
        files["chapters.txt"] = "\n".join(f"{fmt_t(t)} {n}" for t, n in ch) + "\n"
    written, skipped = [], []
    for name, text in files.items():
        check_text(name, text, pk.warn)
        p = dest / name
        if p.exists() and not force and p.read_text() != text:
            skipped.append(name)
            continue
        p.write_text(text)
        written.append(name)
    out = pk.dir / "out"
    if copy:
        jobs = []
        if (out / "final.mp4").exists():
            jobs.append((out / "final.mp4", dest / safe_name(title)))
        else:
            pk.warn.append("out/final.mp4 missing")
        shorts = sorted(out.glob("SHORT*.mp4"))
        jobs += [(s, dest / s.name) for s in shorts]
        if not shorts:
            pk.warn.append("no out/SHORT*.mp4 (run fk <film> short)")
        for src, dst in jobs:
            if dst.exists() and not force:
                skipped.append(dst.name)
            else:
                shutil.copy2(src, dst)
                written.append(dst.name)
        sheet = dest / "final_sheet.jpg"
        if sheet.exists() and not force:
            skipped.append(sheet.name)
        elif (out / "final_sheet.jpg").exists():
            shutil.copy2(out / "final_sheet.jpg", sheet)
            written.append(sheet.name)
        elif (out / "final.mp4").exists():
            make_sheet(out / "final.mp4", sheet)
            written.append(sheet.name + " (built)")
    print(f"package → {dest}")
    print("  written: " + ", ".join(written))
    if skipped:
        print("  kept (exists, use --force): " + ", ".join(skipped))
    for d in pk.drafts:
        print("  DRAFT  " + d)
    for w in pk.warn:
        print("  WARN   " + w)
    return dest


def main(argv=None):
    ap = argparse.ArgumentParser(prog="fk <film> package")
    ap.add_argument("film")
    ap.add_argument("--dest", help="package folder (default ~/Desktop/YouTube_uzun_videolar/<film>)")
    ap.add_argument("--force", action="store_true", help="overwrite existing package files")
    ap.add_argument("--no-copy", action="store_true", help="texts only (no mp4 / sheet copies)")
    ap.add_argument("--chapters", action="store_true", help="put chapters into description.txt (owner rule: off)")
    ap.add_argument("--cfg", help="extra package toml ([package] table)")
    a = ap.parse_args(argv)
    run(a.film, a.dest, a.force, not a.no_copy, a.chapters, a.cfg)


if __name__ == "__main__":
    main()
