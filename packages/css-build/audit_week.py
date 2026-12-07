#!/usr/bin/env python3
"""Siyasat document audit for one CSS COC 4 week folder.
Usage: audit_week.py <weekdir>
Checks: required files; deck slide count >= 75; every slide's notes carry
SAY/ASK/POINT AT/WRITE THIS; no text run under 24pt; quiz/summative files
exist (counts are asserted by gen_assess at build time)."""
import sys, os
from pptx import Presentation
from pptx.util import Pt

d = sys.argv[1]
req = ["planning-meeting.md", "ilaw-plan.md", "ilaw-plan.docx", "lesson-ppt.pptx",
       "quiz.md", "summative-test.md", "performance-task.md",
       "student-notes.md", "student-notes.docx", "package-index.md",
       "guro-simulation-report.md", "bata-simulation-report.md"]
missing = [f for f in req if not os.path.exists(os.path.join(d, f))]
print("missing files:", missing or "none")
prs = Presentation(os.path.join(d, "lesson-ppt.pptx"))
n = len(prs.slides)
bad_notes, min_pt = [], 999
for i, sl in enumerate(prs.slides, 1):
    for sh in sl.shapes:
        if sh.has_text_frame:
            for p in sh.text_frame.paragraphs:
                for r in p.runs:
                    if r.font.size: min_pt = min(min_pt, r.font.size.pt)
    if not sl.has_notes_slide:
        bad_notes.append(i); continue
    t = sl.notes_slide.notes_text_frame.text
    if not all(k in t for k in ("SAY:", "ASK:", "POINT AT:", "WRITE THIS:")):
        bad_notes.append(i)
print(f"slides: {n} (need >=75) · min font: {min_pt}pt (need >=24) · slides with incomplete notes: {bad_notes or 'none'}")
v = os.path.join(d, "video")
mp4s = [f for f in os.listdir(v) if f.endswith(".mp4")] if os.path.isdir(v) else []
print("episode files:", mp4s)
ok = not missing and n >= 75 and min_pt >= 24 and not bad_notes and mp4s
print("AUDIT:", "PASS" if ok else "CHECK ABOVE")
