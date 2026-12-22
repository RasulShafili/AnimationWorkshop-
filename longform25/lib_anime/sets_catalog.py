"""Writes catalog.html (sets first, then cast / moves / fx / objects sheets that exist). Run after adding a set: python3 sets_catalog.py"""
import html
from pathlib import Path

import la_status as ST
import sets_lib as SL

HERE = Path(__file__).resolve().parent
AZ = dict(home="Ev", school="Məktəb", academy="Akademiya", campus="Həyət və arena", stadium="Stadion", city="Şəhər", venue="Xəstəxana və studiya",
          nature="Təbiət", fantasy="Qala və kosmos")
OTHER = (("cast", "Personajlar"), ("moves", "Hərəkətlər"), ("fx", "Effektlər"), ("objects", "Əşyalar"))
e = lambda s: html.escape(str(s))


def chips(items):
    return "".join(f"<code>{e(i)}</code>" for i in items) or "<span class=no>yoxdur</span>"


def card(name, keys):
    m = SL.marks(name)
    img = HERE / "sheets" / f"set_{name}.jpg"
    pic = f'<a href="sheets/{img.name}" target=_blank><img loading=lazy src="sheets/{img.name}" alt="{e(name)}"></a>' if img.exists() else "<p class=no>şəkil hələ yoxdur</p>"
    lay = SL.LAYERS.get(name, {})
    fr = [k for k in SL.framings(name)]
    words = " ".join((name, SL.INFO.get(name, ""), m.get("note", ""), " ".join(lay))).lower().replace("_", " ")
    return f"""<article data-w="{e(words)} {e(name)}"><h3>{e(name)}</h3>{pic}
<p>{e(SL.INFO.get(name, ''))}</p><details><summary>Açarlar, yerlər, təbəqələr</summary><dl>
<dt>Açarlar</dt><dd>{chips(keys)}</dd><dt>Ayaq üstə</dt><dd>{chips(m.get('stand', {}))}</dd><dt>Oturmaq</dt><dd>{chips(m.get('seats', {}))}</dd>
<dt>Kadrlar</dt><dd>{chips(fr)}</dd><dt>Hərəkətli təbəqələr</dt><dd>{'<br>'.join(f'<code>{e(k)}</code> {e(v)}' for k, v in lay.items()) or '<span class=no>yoxdur</span>'}</dd>
<dt>Yoxlama</dt><dd>{e(' '.join(ST.of('set', name)))}</dd>
<dt>Qeyd</dt><dd>{e(m.get('note', '') or '-')}</dd></dl></details></article>"""


CSS = """:root{--bg:#f6f7f8;--card:#fff;--ink:#1e2a30;--mut:#5c6b73;--line:#dbe1e4;--ac:#0f766e}
@media(prefers-color-scheme:dark){:root{--bg:#141a1d;--card:#1d2529;--ink:#e6ecee;--mut:#9aa8ae;--line:#303b40;--ac:#5cc4b8}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 system-ui,sans-serif}
main,header{max-width:1500px;margin:auto;padding:0 20px}header{padding-top:28px}h1{margin:0;font-size:28px}h2{margin:36px 0 12px;font-size:21px}h3{margin:0 0 8px;font-size:17px}
nav{display:flex;flex-wrap:wrap;gap:6px 16px;margin:12px 0}a{color:var(--ac)}input{width:100%;max-width:420px;padding:10px 12px;font:inherit;border:1px solid var(--line);border-radius:6px;background:var(--card);color:inherit}
.g{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,430px),1fr));gap:18px}article{background:var(--card);border:1px solid var(--line);border-radius:8px;padding:14px}
img{width:100%;height:auto;display:block;border-radius:4px}p{margin:10px 0}code{background:var(--bg);border:1px solid var(--line);border-radius:4px;padding:0 5px;margin:0 4px 4px 0;display:inline-block;font-size:13px}
dt{font-weight:600;margin-top:8px}dd{margin:2px 0}summary{cursor:pointer;color:var(--ac)}.no{color:var(--mut)}pre{background:var(--card);border:1px solid var(--line);border-radius:6px;padding:12px;overflow:auto;font-size:13px}"""


def main():
    body, nav, n = [], [], 0
    for g, ks in SL.GROUPS.items():
        names = dict.fromkeys(SL.parse(k)[0] for k in ks)
        n += len(names)
        nav.append(f'<a href="#{g}">{e(AZ.get(g, g))}</a>')
        body.append(f'<section><h2 id="{g}">{e(AZ.get(g, g))}</h2><div class=g>' + "".join(card(q, [k for k in ks if SL.parse(k)[0] == q]) for q in names) + "</div></section>")
    for p, title in OTHER:
        pics = sorted((HERE / "sheets").glob(p + "_*.jpg"))
        if pics:
            nav.append(f'<a href="#{p}">{title}</a>')
            body.append(f'<section><h2 id="{p}">{title}</h2><div class=g>' + "".join(
                f'<article data-w="{e(q.stem.replace("_", " "))}"><h3>{e(q.stem)}</h3><a href="sheets/{q.name}" target=_blank><img loading=lazy src="sheets/{q.name}" alt="{e(q.stem)}"></a></article>' for q in pics) + "</div></section>")
    (HERE / "catalog.html").write_text(f"""<!doctype html><html lang=az><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>WhatIfVille kitabxanası</title><style>{CSS}</style>
<header><h1>WhatIfVille kitabxanası</h1><p>{n} məkan. Şəklə bas, böyük açılsın: yuxarıda fiqurlarla əsas görünüş, altında yaxın kadrlar, axşam, gecə və boş variantlar.</p>
<input id=q type=search placeholder="Axtar: night, sofa, water, school" aria-label="Axtar"><nav>{''.join(nav)}</nav>
<pre>import sets_lib as SL
plate = SL.paint("living_room:night", cast=[(feet_y, fn)], t=2.0)   # açar = ad[:vaxt][+variant][+p0..p5][+empty]
place = SL.stand("living_room", "center"); cam = SL.camera("living_room", "medium")</pre></header><main>{''.join(body)}</main>
<script>q.oninput=()=>{{const w=q.value.toLowerCase().split(/\\s+/).filter(Boolean);document.querySelectorAll("article").forEach(a=>a.hidden=!w.every(x=>a.dataset.w.includes(x)));document.querySelectorAll("section").forEach(s=>s.hidden=![...s.querySelectorAll("article")].some(a=>!a.hidden))}}</script></html>""")
    print("wrote catalog.html:", n, "sets")


if __name__ == "__main__":
    main()
