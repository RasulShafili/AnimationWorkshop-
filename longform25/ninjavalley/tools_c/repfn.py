"""replace / insert top-level functions in a module source: python3 tools_c/repfn.py <file> <newcode.py>
Every top-level def in newcode replaces the def of the same name in <file> (or is appended before `ACT = dict(`)."""
import re, sys
src = open(sys.argv[1]).read(); new = open(sys.argv[2]).read()
def blocks(s):
    out = {}; ms = list(re.finditer(r'^(def (\w+)\(.*?)(?=^\S)', s + "\nZ", re.S | re.M))
    for m in ms: out[m.group(2)] = m.group(1)
    return out
nb = blocks(new); ob = blocks(src)
pre = new.split("\ndef ")[0] if not new.startswith("def ") else ""
for name, code in nb.items():
    code = code.rstrip() + "\n\n\n"
    if name in ob:
        src = src.replace(ob[name], code, 1); print("replaced", name)
    else:
        i = src.index("\nACT = dict("); src = src[:i] + "\n" + code.rstrip() + "\n\n" + src[i:]; print("added", name)
open(sys.argv[1], "w").write(src)
