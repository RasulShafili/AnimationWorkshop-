#!/usr/bin/env python3
"""Agent paneli — which helper agents are working right now and how much limit they have left.
GTK4 window, refreshes every 5 s. Run: python3 tools/panel/agent_panel.py (or the "Agent Paneli" launcher)."""
import glob, json, os, re, subprocess, time
import gi
gi.require_version("Gtk", "4.0")
from gi.repository import Gtk, GLib

ROOT = os.path.expanduser("~/Desktop/Animations")
R = os.path.join(ROOT, "research")
HOME = os.path.expanduser("~")


def read(p, default=""):
    try:
        return open(p).read().strip()
    except OSError:
        return default


def hm(ts):
    return time.strftime("%H:%M", time.localtime(ts))


def procs():
    """[(pid, args, env)] for my own processes."""
    out = []
    for d in glob.glob("/proc/[0-9]*"):
        try:
            args = open(d + "/cmdline", "rb").read().split(b"\0")
            env = open(d + "/environ", "rb").read().split(b"\0")
        except OSError:
            continue
        a = [x.decode(errors="ignore") for x in args if x]
        e = dict(x.decode(errors="ignore").split("=", 1) for x in env if b"=" in x)
        if a:
            out.append((int(d[6:]), a, e))
    return out


def codex_limits(home):
    files = sorted(glob.glob(home + "/sessions/*/*/*/*.jsonl"), key=os.path.getmtime)
    for f in reversed(files[-3:]):
        try:
            tail = open(f, errors="ignore").read()[-200000:]
        except OSError:
            continue
        m = re.findall(r'"rate_limits":(\{.*?"secondary":\{[^}]*\})', tail)
        if m:
            try:
                d = json.loads(m[-1] + "}")
            except ValueError:
                continue
            now = time.time()
            res = {}
            for k in ("primary", "secondary"):
                v = d.get(k) or {}
                pct = v.get("used_percent", 0)
                ra = v.get("resets_at", 0)
                if ra and ra < now:
                    pct = 0
                res[k] = (pct, ra)
            return res
    return None


def collect():
    P = procs()
    rows_cx, rows_cl = [], []
    # ── Codex seats
    homes = [HOME + "/.codex"] + sorted(glob.glob(HOME + "/.codex-seat*"), key=lambda s: int(re.sub(r"\D", "", s) or 0))
    for h in homes:
        key = os.path.basename(h)
        logged = os.path.exists(h + "/auth.json")
        running = [p for p in P if p[1][0].endswith("codex") and "exec" in p[1]
                   and os.path.expanduser(p[2].get("CODEX_HOME", HOME + "/.codex")) == h]
        job = read(f"{R}/.cxbusy_{key}")
        if running and not job:
            o = next((a for a in running[0][1] if a.startswith("research/")), "")
            job = o.split("/")[1] if o else "iş görür"
        lim = read(f"{R}/cxlimit_{key}.txt")
        limited = lim and float(lim) > time.time()
        rl = codex_limits(h) if logged else None
        rows_cx.append(dict(name=key.replace(".codex-", "").replace(".codex", "əsas"), logged=logged,
                            state="İŞLƏYİR" if running else ("LİMİTDƏ" if limited else "boş"),
                            job=job if running else "", until=hm(float(lim)) if limited else "", rl=rl))
    # ── Claude helper accounts
    for acc in ("hesab2", "hesab3", "hesab4"):
        run = [p for p in P if p[1][0].endswith("claude") and p[2].get("CLAUDE_CONFIG_DIR", "").endswith(acc)]
        lim = read(f"{R}/limit_{acc}.txt")
        limited = lim and float(lim) > time.time()
        job = ""
        if run:
            for p in P:
                if len(p[1]) > 3 and p[1][1].endswith("relay.sh"):
                    lg = read(f"{R}/relay_{p[1][3]}.log").splitlines()
                    if lg and lg[-1].endswith("on " + acc):
                        job = p[1][3]
        rows_cl.append(dict(name=acc, state="İŞLƏYİR" if run else ("LİMİTDƏ" if limited else "boş"),
                            job=job, until=hm(float(lim)) if limited else ""))
    # ── jobs (memory scopes)
    jobs = []
    try:
        out = subprocess.run(["systemctl", "--user", "list-units", "--type=scope", "--state=active", "--no-legend"],
                             capture_output=True, text=True, timeout=5).stdout
        for line in out.splitlines():
            u = line.split()[0]
            if re.match(r"(cx|rel_)", u):
                mc = subprocess.run(["systemctl", "--user", "show", u, "-p", "MemoryCurrent", "--value"],
                                    capture_output=True, text=True, timeout=5).stdout.strip()
                mb = int(mc) // 2**20 if mc.isdigit() else 0
                jobs.append((u.replace(".scope", ""), mb))
    except Exception:
        pass
    # ── system
    mem = {}
    for l in open("/proc/meminfo"):
        k, v = l.split(":")
        mem[k] = int(v.split()[0]) // 1024
    chrome = any(os.path.basename(p[1][0]) == "chrome" for p in P)
    guard = any(len(p[1]) > 1 and p[1][1].endswith("memguard.sh") for p in P)
    # ── film
    film = []
    for n, label in (("loA", "Dekorlar"), ("loB", "Effektlər"), ("loC1", "Kadrlar 1–4"), ("loC2", "Kadrlar 5–6"),
                     ("loD2", "Render + paket")):
        film.append((label, os.path.exists(f"{R}/.done_{n}")))
    film.append(("Codex 7–8 + düzəlişlər", os.path.exists(f"{R}/.cx_resume_done")))
    film.append(("FİLM HAZIR", os.path.exists(f"{R}/.done_loD2")))
    return rows_cx, rows_cl, jobs, mem, chrome, guard, film


CSS = b"""
window { background: #14171f; color: #e8ebf2; }
.h1 { font-size: 20px; font-weight: 800; color: #ffd86b; }
.h2 { font-size: 15px; font-weight: 700; color: #9fc4ff; margin-top: 10px; }
.card { background: #1e2330; border-radius: 10px; padding: 8px 12px; }
.ok { color: #7ee08f; font-weight: 700; } .busy { color: #ffd86b; font-weight: 700; }
.bad { color: #ff7b7b; font-weight: 700; } .dim { color: #8a91a3; }
progressbar trough { min-height: 10px; border-radius: 5px; background: #2b3142; }
progressbar progress { min-height: 10px; border-radius: 5px; background: #6aa8ff; }
progressbar.hot progress { background: #ff7b7b; }
"""


class Panel(Gtk.ApplicationWindow):
    def __init__(self, app):
        super().__init__(application=app, title="Agent Paneli")
        self.set_default_size(760, 820)
        prov = Gtk.CssProvider(); prov.load_from_data(CSS)
        Gtk.StyleContext.add_provider_for_display(self.get_display(), prov, 800)
        sc = Gtk.ScrolledWindow(); self.set_child(sc)
        self.box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=6, margin_top=12, margin_bottom=12,
                           margin_start=14, margin_end=14)
        sc.set_child(self.box)
        self.refresh(); GLib.timeout_add_seconds(5, self.refresh)

    def lab(self, text, cls=None, xalign=0):
        l = Gtk.Label(label=text, xalign=xalign); l.set_wrap(True)
        if cls: l.add_css_class(cls)
        return l

    def bar(self, pct):
        b = Gtk.ProgressBar(); b.set_fraction(min(1, pct / 100)); b.set_hexpand(True)
        if pct >= 80: b.add_css_class("hot")
        return b

    def refresh(self):
        try:
            cx, cl, jobs, mem, chrome, guard, film = collect()
        except Exception as e:
            cx, cl, jobs, mem, chrome, guard, film = [], [], [], {}, False, False, []
            print("panel:", e)
        while (c := self.box.get_first_child()):
            self.box.remove(c)
        self.box.append(self.lab(f"Agent Paneli   ·   {time.strftime('%H:%M:%S')}", "h1"))

        self.box.append(self.lab("Codex hesabları (5 saat · həftəlik limit)", "h2"))
        g = Gtk.Grid(column_spacing=12, row_spacing=6); g.add_css_class("card")
        for j, h in enumerate(("Hesab", "Vəziyyət", "İş", "5 saat", "Həftə")):
            g.attach(self.lab(h, "dim"), j, 0, 1, 1)
        for i, r in enumerate(cx, 1):
            g.attach(self.lab(r["name"]), 0, i, 1, 1)
            st = r["state"] if r["logged"] else "giriş yoxdur"
            cls = {"İŞLƏYİR": "busy", "LİMİTDƏ": "bad", "boş": "ok"}.get(st, "dim")
            g.attach(self.lab(st + (f" → {r['until']}" if r["until"] else ""), cls), 1, i, 1, 1)
            g.attach(self.lab(r["job"], "dim"), 2, i, 1, 1)
            if r["rl"]:
                for j, k in ((3, "primary"), (4, "secondary")):
                    pct, ra = r["rl"][k]
                    bx = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)
                    bx.append(self.bar(pct))
                    bx.append(self.lab(f"{pct:.0f}%" + (f" · {time.strftime('%d.%m %H:%M', time.localtime(ra))}" if ra and pct else ""), "dim"))
                    bx.set_size_request(150, -1)
                    g.attach(bx, j, i, 1, 1)
            else:
                g.attach(self.lab("—", "dim"), 3, i, 2, 1)
        self.box.append(g)

        self.box.append(self.lab("Claude köməkçi hesabları", "h2"))
        g = Gtk.Grid(column_spacing=12, row_spacing=6); g.add_css_class("card")
        for i, r in enumerate(cl):
            cls = {"İŞLƏYİR": "busy", "LİMİTDƏ": "bad", "boş": "ok"}[r["state"]]
            g.attach(self.lab(r["name"]), 0, i, 1, 1)
            g.attach(self.lab(r["state"] + (f" → {r['until']}" if r["until"] else ""), cls), 1, i, 1, 1)
            g.attach(self.lab(r["job"], "dim"), 2, i, 1, 1)
        self.box.append(g)

        self.box.append(self.lab("Gedən işlər (RAM)", "h2"))
        g = Gtk.Grid(column_spacing=12, row_spacing=4); g.add_css_class("card")
        if not jobs:
            g.attach(self.lab("heç bir iş getmir", "dim"), 0, 0, 1, 1)
        for i, (u, mb) in enumerate(jobs):
            g.attach(self.lab(u), 0, i, 1, 1); g.attach(self.lab(f"{mb} MB", "dim"), 1, i, 1, 1)
        self.box.append(g)

        if mem:
            used = mem["MemTotal"] - mem["MemAvailable"]; sw = mem["SwapTotal"] - mem["SwapFree"]
            self.box.append(self.lab("Kompüter", "h2"))
            c = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=4); c.add_css_class("card")
            c.append(self.lab(f"RAM {used/1024:.1f} / {mem['MemTotal']/1024:.1f} GB   ·   swap {sw/1024:.1f} GB"))
            c.append(self.bar(100 * used / mem["MemTotal"]))
            c.append(self.lab(("Chrome AÇIQ — işlərə 3 GB" if chrome else "Chrome bağlı — işlərə 5 GB")
                              + ("   ·   RAM qoruyucusu işləyir" if guard else "   ·   RAM qoruyucusu İŞLƏMİR!"),
                              "dim" if guard else "bad"))
            self.box.append(c)

        self.box.append(self.lab("Film: What If You Got 10x Stronger…", "h2"))
        g = Gtk.Grid(column_spacing=12, row_spacing=4); g.add_css_class("card")
        for i, (label, done) in enumerate(film):
            g.attach(self.lab("✔" if done else "…", "ok" if done else "busy"), 0, i, 1, 1)
            g.attach(self.lab(label), 1, i, 1, 1)
        self.box.append(g)
        return True


app = Gtk.Application(application_id="az.whatif.agentpanel")
app.connect("activate", lambda a: Panel(a).present())
app.run(None)
