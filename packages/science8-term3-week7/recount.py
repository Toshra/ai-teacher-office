import re, sys
for path in sys.argv[1:]:
    t = open(path).read()
    items = re.findall(r"\*\*(\d+)\.\s*\((LOTS|MOTS|HOTS)", t)
    from collections import Counter
    c = Counter(l for _, l in items)
    print(path.split("/")[-2], path.split("/")[-1], "items:", len(items), dict(c))
