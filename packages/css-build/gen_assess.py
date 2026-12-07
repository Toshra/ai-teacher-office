#!/usr/bin/env python3
"""Sukat assessment generator — Grade 12 CSS NC II · COC 4 Term 3.
Usage: gen_assess.py <items_module> <outdir>
Items module defines: WEEK, TITLE, QUIZ, SUMM.
Each item: dict(topic=..., level='LOTS'|'MOTS'|'HOTS', bloom='Remembering'|...,
stem=..., options=[4 strings], key=0..3, feedback='...' (quiz only, optional for summ))
Asserts quiz = 10 (6/3/1) and summative = 30 (18/9/3); writes quiz.md and
summative-test.md in the teacher's format (TOS table + 3-column key)."""
import sys, os, importlib
from collections import Counter, OrderedDict

sys.path.insert(0, os.path.dirname(os.path.abspath(sys.argv[1])))
mod = importlib.import_module(os.path.basename(sys.argv[1]).replace(".py", ""))
OUT = sys.argv[2]
L = "ABCD"

def check(items, want, name):
    c = Counter(i["level"] for i in items)
    assert len(items) == sum(want.values()), f"{name}: {len(items)} items, want {sum(want.values())}"
    for k, v in want.items():
        assert c[k] == v, f"{name}: {k}={c[k]}, want {v}"
    for i in items:
        assert len(i["options"]) == 4 and 0 <= i["key"] <= 3, f"{name}: bad item {i['stem'][:40]}"
    return Counter(L[i["key"]] for i in items)

qd = check(mod.QUIZ, {"LOTS": 6, "MOTS": 3, "HOTS": 1}, "quiz")
sd = check(mod.SUMM, {"LOTS": 18, "MOTS": 9, "HOTS": 3}, "summative")
# ---- rebalance key positions (rotate options so keys spread A-D) ----
import random
def rebalance(items, seed):
    n = len(items)
    pos = ([0, 1, 2, 3] * ((n // 4) + 1))[:n]
    random.Random(seed).shuffle(pos)
    for it, target in zip(items, pos):
        r = (target - it["key"]) % 4
        if r:
            it["options"] = it["options"][-r:] + it["options"][:-r]
            it["key"] = target
rebalance(mod.QUIZ, 7 + mod.WEEK)
rebalance(mod.SUMM, 42 + mod.WEEK)
qd = Counter(L[i["key"]] for i in mod.QUIZ); sd = Counter(L[i["key"]] for i in mod.SUMM)


# ---------------- quiz.md ----------------
q = [f"# Quiz — Grade 12 CSS NC II (COC 4) · Term 3, Week {mod.WEEK}",
     f"## \"{mod.TITLE}\"", "",
     "**FORMATIVE assessment (DO 015 s. 2026 — not for grading).** 10 items · TOS 60-30-10 (6 LOTS / 3 MOTS / 1 HOTS). "
     "Every item carries a feedback move. Items are answerable from this week's taught content only.", ""]
for n, i in enumerate(mod.QUIZ, 1):
    q.append(f"{n}. {i['stem']} **({i['level']} — {i['bloom']})**")
    for j, o in enumerate(i["options"]):
        q.append(f"{L[j]}. {o}")
    q.append(f"*Key: {L[i['key']]} — Feedback move: {i.get('feedback','Review the slide segment on this point before moving on.')}*")
    q.append("")
open(os.path.join(OUT, "quiz.md"), "w").write("\n".join(q))

# ---------------- summative-test.md ----------------
topics = OrderedDict()
for n, i in enumerate(mod.SUMM, 1):
    topics.setdefault(i["topic"], []).append((n, i))
s = [f"# Summative Test — Grade 12 CSS NC II (COC 4) · Term 3, Week {mod.WEEK}",
     f"## \"{mod.TITLE}\"", "",
     "**30 items · TOS 60-30-10 (18 LOTS / 9 MOTS / 3 HOTS).** Scored under the SHS written-work component. "
     "Every item is answerable from this week's taught content only; keys verified by re-solving from the week's deck and notes.", "",
     "## Table of Specifications", "",
     "| Topic | Items | LOTS | MOTS | HOTS |",
     "|---|---|---|---|---|"]
tl = tm = th = 0
for t, lst in topics.items():
    c = Counter(i["level"] for _, i in lst)
    nums = ", ".join(str(n) for n, _ in lst)
    s.append(f"| {t} | {nums} | {c['LOTS']} | {c['MOTS']} | {c['HOTS']} |")
    tl += c["LOTS"]; tm += c["MOTS"]; th += c["HOTS"]
s.append(f"| **Total** | **30** | **{tl}** | **{tm}** | **{th}** |")
s += ["", "**Directions: Read each item carefully and choose the letter of the correct answer.**", "", "## Items", ""]
for n, i in enumerate(mod.SUMM, 1):
    s.append(f"{n}. {i['stem']} **({i['level']})**")
    s.append(" · ".join(f"{L[j]}. {o}" for j, o in enumerate(i["options"])))
    s.append("")
s += ["## Teacher Key", "", "| Item | Answer | Topic / Level |", "|---|---|---|"]
for n, i in enumerate(mod.SUMM, 1):
    s.append(f"| {n} | {L[i['key']]} | {i['topic']} / {i['level']} |")
open(os.path.join(OUT, "summative-test.md"), "w").write("\n".join(s))
print(f"W{mod.WEEK} assessments written. quiz key dist {dict(qd)} · summ key dist {dict(sd)}")
