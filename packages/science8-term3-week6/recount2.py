import re, sys
from collections import Counter
MAP = {"Remembering":"LOTS","Understanding":"LOTS","Applying":"MOTS","Analyzing":"MOTS","Evaluating":"HOTS","Creating":"HOTS"}
for path in sys.argv[1:]:
    t = open(path).read()
    items = re.findall(r"\*\*(\d+)\.\s*\(C\d · (Remembering|Understanding|Applying|Analyzing|Evaluating|Creating)\)", t)
    c = Counter(MAP[l] for _, l in items)
    comps = Counter()
    for m in re.finditer(r"\*\*(\d+)\.\s*\((C\d) ·", t): comps[m.group(2)] += 1
    print(path.split("/")[-2], "items:", len(items), dict(c), "by competency:", dict(sorted(comps.items())))
