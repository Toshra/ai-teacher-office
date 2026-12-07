"""Insert extra authored slides before each session's Exit Check slide.
Usage: add_extra.py <slides_module.py> <extras_module.py>
extras module defines EXTRA = {"S1": [slide tuples...], ...} and optionally FRONT = [tuples] (appended at end).
"""
import re, sys
path, xpath = sys.argv[1], sys.argv[2]
ns = {}
exec(open(xpath).read(), ns)
EXTRA, FRONT = ns.get("EXTRA", {}), ns.get("FRONT", [])
src = open(path).read()
lines = src.split("\n")
out = []
for ln in lines:
    m = re.match(r'\("S(\d)","Exit Check — Session \d', ln)
    if m:
        for t in EXTRA.get("S" + m.group(1), []):
            out.append(repr(t) + ",")
    out.append(ln)
src = "\n".join(out)
if FRONT:
    add = "".join(repr(t) + ",\n" for t in FRONT)
    src = src.rstrip()
    assert src.endswith("]")
    src = src[: src.rfind("\n]")] + "\n" + add + "]\n"
open(path, "w").write(src)
import importlib.util
spec = importlib.util.spec_from_file_location("m", path)
mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
print("slides now:", len(mod.SLIDES))
