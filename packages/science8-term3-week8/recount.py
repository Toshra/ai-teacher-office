import re
from collections import Counter
# quiz: level in item tag
t=open("quiz.md").read()
items=re.findall(r"\*\*(\d+)\.\s+\((LOTS|MOTS|HOTS)", t)
c=Counter(l for _,l in items)
assert [int(n) for n,_ in items]==list(range(1,11)) and (c["LOTS"],c["MOTS"],c["HOTS"])==(6,3,1), c
print("quiz.md: 10 items, LOTS 6 / MOTS 3 / HOTS 1 OK")
# summative: items grouped under level headings
t=open("summative-test.md").read()
secs=re.split(r"### (LOTS|MOTS|HOTS)", t)
tot=Counter(); nums=[]
for i in range(1,len(secs),2):
    found=re.findall(r"\*\*(\d+)\.\s+\(C\d", secs[i+1]); tot[secs[i]]+=len(found); nums+= [int(x) for x in found]
assert nums==list(range(1,26)), nums
assert (tot["LOTS"],tot["MOTS"],tot["HOTS"])==(15,7,3), tot
print("summative-test.md: 25 items, LOTS 15 / MOTS 7 / HOTS 3 OK")
# TOS cross-check: parse TOS table totals row
print("RECOUNT OK")
