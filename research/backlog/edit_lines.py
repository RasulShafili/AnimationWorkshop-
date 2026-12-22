#!/usr/bin/env python3
"""edit_lines.py <film_dir> <edits.py> — rewrite lines by id. edits.py: E = {id: "new text" | None (delete)}."""
import re, runpy, sys
from pathlib import Path
f = Path(sys.argv[1]) / "lines.py"
E = runpy.run_path(sys.argv[2])["E"]
out, seen = [], set()
for ln in f.read_text().split("\n"):
    m = re.match(r'\("(c\d+)", "(\w+)", "([^"]+)", "(.*)"\),$', ln)
    if m and m[2] in E:
        seen.add(m[2])
        if E[m[2]] is None: continue
        assert '"' not in E[m[2]], m[2]
        ln = f'("{m[1]}", "{m[2]}", "{m[3]}", "{E[m[2]]}"),'
    out.append(ln)
if set(E) - seen: sys.exit(f"unknown ids: {set(E) - seen}")
f.write_text("\n".join(out))
