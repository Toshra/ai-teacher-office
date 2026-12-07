#!/usr/bin/env python3
"""Tanghal — REBUILD (upgraded playbook run) of the Science 8, Term 3, Week 1
"Understanding Typhoons" weekly deck.

Output: lesson-ppt-weekly.pptx in THIS folder — ONE deck for the whole week
(packaging standard), 81 slides: week title + S1 16 + S2 16 + S3 16 + S4 16
+ S5 15 + References.

Base: the verified v3 deck (../science8-term3-week1/lesson-ppt-weekly-v3.pptx),
whose content, structure, images and SAY/ASK/POINT AT notes were checked in
the v1->v2->v3 builds (see ../science8-term3-week1/package-index.md). All 81
slides, their order, visuals, notes and verified facts are inherited unchanged.

Playbook deltas applied in this rebuild (one slide, one job; readability floor
is a hard rule, not a noted exception):
1. FONT FLOOR — every text run outside the References slide is now >= 24 pt.
   v3 carried 20 pt WRITE THIS strips and 18-20 pt divider/title footers as
   "noted exceptions"; this build removes the exceptions. Strip boxes are
   enlarged (top 6.45", height 0.95") so the longest copy lines wrap inside
   the strip at 24 pt instead of overflowing. References slide keeps its
   20 pt body (the brief's single exempt slide).
2. REFERENCES — the final slide now also records the DepEd YouTube lesson
   alignment used for this deck (Sir Wowie Studios; The Learning Bees;
   King Juan Learnings), alongside the five print/online sources.

Run with a python that has python-pptx, e.g.:
  ~/workspace/teacher-office-trial/.venv/bin/python build_weekly_ppt_v2run.py
"""
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE_TYPE

OLD = '/home/hatch/workspace/teacher-office-trial/science8-term3-week1'
NEW = '/home/hatch/workspace/teacher-office-trial/science8-term3-week1-v2'
SRC = OLD + '/lesson-ppt-weekly-v3.pptx'
OUT = NEW + '/lesson-ppt-weekly.pptx'
FLOOR = Pt(24)


def walk(shapes):
    """Yield every shape, recursing into groups."""
    for sh in shapes:
        if sh.shape_type == MSO_SHAPE_TYPE.GROUP:
            yield from walk(sh.shapes)
        else:
            yield sh


def is_strip(sh):
    return sh.has_text_frame and '✎ WRITE THIS' in sh.text_frame.text


def main():
    prs = Presentation(SRC)
    slides = list(prs.slides)
    assert len(slides) == 81, f'expected 81 base slides, got {len(slides)}'
    ref_idx = len(slides) - 1  # last slide = References (exempt from the floor)

    bumped = 0
    strips_fixed = 0
    for i, s in enumerate(slides):
        if i == ref_idx:
            continue
        for sh in walk(s.shapes):
            if not sh.has_text_frame:
                continue
            for p in sh.text_frame.paragraphs:
                for r in p.runs:
                    if r.font.size is not None and r.font.size < FLOOR:
                        r.font.size = FLOOR
                        bumped += 1
            if is_strip(sh):
                # Room for two 24 pt lines inside the strip, clear of the
                # map axis labels above it (which end at ~6.39").
                sh.top = Inches(6.45)
                sh.height = Inches(0.95)
                sh.text_frame.word_wrap = True
                sh.text_frame.vertical_anchor = MSO_ANCHOR.MIDDLE
                strips_fixed += 1

    # ---- References slide: add the DepEd YouTube alignment line -------------
    ref = slides[ref_idx]
    body = None
    for sh in walk(ref.shapes):
        if sh.has_text_frame and 'DOST-PAGASA' in sh.text_frame.text:
            body = sh
            break
    assert body is not None, 'References body textbox not found'
    tf = body.text_frame
    # Copy the bullet/text run formatting of an existing citation paragraph.
    proto = next(p for p in tf.paragraphs if len(p.runs) >= 2)
    bullet_fmt = proto.runs[0].font
    text_fmt = proto.runs[-1].font
    p = tf.add_paragraph()
    p.space_after = proto.space_after
    r1 = p.add_run()
    r1.text = bullet_fmt and '•  ' or '•  '
    r1.font.name = bullet_fmt.name
    r1.font.size = bullet_fmt.size
    r1.font.bold = bullet_fmt.bold
    if bullet_fmt.color and bullet_fmt.color.type is not None:
        r1.font.color.rgb = bullet_fmt.color.rgb
    r2 = p.add_run()
    r2.text = ('Aligned with DepEd lessons on YouTube — Sir Wowie Studios; '
               'The Learning Bees; King Juan Learnings (full titles and links '
               'on the Watch & Learn slide).')
    r2.font.name = text_fmt.name
    r2.font.size = text_fmt.size
    r2.font.bold = text_fmt.bold
    if text_fmt.color and text_fmt.color.type is not None:
        r2.font.color.rgb = text_fmt.color.rgb

    prs.save(OUT)
    print(f'saved {OUT}')
    print(f'runs raised to 24 pt: {bumped}; WRITE THIS strips resized: {strips_fixed}')


if __name__ == '__main__':
    main()
