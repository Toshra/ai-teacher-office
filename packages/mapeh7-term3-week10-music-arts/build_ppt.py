#!/usr/bin/env python3
"""Grade 7 MAPEH Term 3 Week 10 deck (>=75 slides).
Rules: every text run >=24pt; SAY/ASK/POINT AT notes on every slide;
WRITE THIS strips; original shape-built visuals only; both standards
verbatim on the standards slide; NON-READER ROUTE + BISAYA BRIDGE in notes."""
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

BASE = '/home/hatch/workspace/teacher-office-trial/mapeh7-term3-week10-music-arts'
NAVY = RGBColor(0x0B, 0x2C, 0x4A); TEAL = RGBColor(0x0E, 0x7A, 0x7B); GOLD = RGBColor(0xF2, 0xB8, 0x05)
DARK = RGBColor(0x1A, 0x1A, 0x1A); WHITE = RGBColor(0xFF, 0xFF, 0xFF); LBLUE = RGBColor(0x9E, 0xC8, 0xE8)
XLBLUE = RGBColor(0xCD, 0xE9, 0xF6); SAND = RGBColor(0xF5, 0xE9, 0xC9); STRIP = RGBColor(0xFF, 0xEF, 0x9E)
RED = RGBColor(0xC0, 0x00, 0x00); GREEN = RGBColor(0x2E, 0x7D, 0x32); PURPLE = RGBColor(0x5E, 0x35, 0xB1)
FONT = 'Calibri'
prs = Presentation(); prs.slide_width = Inches(13.333); prs.slide_height = Inches(7.5)
BLANK = prs.slide_layouts[6]
CREDIT = "Visual: original diagram built with presentation shapes for this lesson (no photo used)."

def slide(bg=WHITE):
    s = prs.slides.add_slide(BLANK)
    r = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
    r.fill.solid(); r.fill.fore_color.rgb = bg; r.line.fill.background(); r.shadow.inherit = False
    return s

def box(s, x, y, w, h, fill=None, line=None, shape=MSO_SHAPE.RECTANGLE):
    r = s.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    if fill is None: r.fill.background()
    else: r.fill.solid(); r.fill.fore_color.rgb = fill
    if line is None: r.line.fill.background()
    else: r.line.color.rgb = line; r.line.width = Pt(2)
    r.shadow.inherit = False
    return r

def text(s, x, y, w, h, txt, size=24, bold=False, color=DARK, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP):
    tb = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame; tf.word_wrap = True; tf.vertical_anchor = anchor
    for i, ln in enumerate(txt.split('\n')):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        r = p.add_run(); r.text = ln; r.font.size = Pt(size); r.font.bold = bold
        r.font.color.rgb = color; r.font.name = FONT
    return tb

def strip(s, txt):
    box(s, 0, 6.85, 13.333, 0.65, STRIP)
    text(s, 0.4, 6.97, 12.6, 0.5, "WRITE THIS:  " + txt, 24, True, DARK)

_n = [0]
def notes(s, say, ask, point, extra=""):
    _n[0] += 1
    n = s.notes_slide.notes_text_frame
    route = "" if _n[0] == 1 else "\nNON-READER ROUTE: Read the prompt and the WRITE THIS strip aloud. Learners who cannot yet read may answer orally or through a pair scribe - same scoring."
    n.text = f"SAY: {say}\nASK: {ask}\nPOINT AT: {point}" + (f"\n{extra}" if extra else "") + route

def content(sess, ttl, bullets, visual, write, say, ask, point, vlabel=None, bridge=""):
    s = slide()
    text(s, 0.6, 0.12, 12.1, 0.5, f"Session {sess}", 24, True, TEAL)
    text(s, 0.6, 0.62, 12.1, 0.9, ttl, 34, True, NAVY)
    y = 1.62
    for b in bullets:
        text(s, 0.7, y, 7.3, 1.1, "• " + b, 26, False, DARK)
        y += 1.18
    box(s, 8.4, 1.62, 4.3, 4.5, XLBLUE, TEAL)
    box(s, 9.5, 2.1, 2.1, 2.1, visual, GOLD, shape=MSO_SHAPE.OVAL)
    text(s, 8.6, 4.35, 3.9, 1.6, vlabel or ttl.split('—')[0].strip(), 24, True, NAVY, PP_ALIGN.CENTER)
    if write: strip(s, write)
    ex = CREDIT + (f"\nBISAYA BRIDGE: {bridge}" if bridge else "")
    notes(s, say, ask, point, ex)
    return s

def divider(sess, ttl, sub, say, ask):
    s = slide(NAVY)
    text(s, 0.8, 1.6, 11.7, 1.2, f"SESSION {sess}", 36, True, GOLD, PP_ALIGN.CENTER)
    text(s, 0.8, 2.7, 11.7, 1.4, ttl, 40, True, WHITE, PP_ALIGN.CENTER)
    text(s, 0.8, 4.4, 11.7, 1.2, sub, 26, False, LBLUE, PP_ALIGN.CENTER)
    notes(s, say, ask, "Point at the session title, then at the subtitle line.")
    return s

def check(sess, ttl, qs, write, say):
    s = slide()
    text(s, 0.6, 0.12, 12.1, 0.5, f"Session {sess} · Check", 24, True, TEAL)
    text(s, 0.6, 0.62, 12.1, 0.9, ttl, 34, True, NAVY)
    y = 1.68
    for q in qs:
        box(s, 0.7, y, 11.9, 1.05, XLBLUE)
        text(s, 1.0, y + 0.18, 11.4, 0.8, q, 26, True, NAVY)
        y += 1.3
    if write: strip(s, write)
    notes(s, say, "Take answers aloud first, then everyone writes.", "Point at each question card as you ask it.")
    return s

# ---------- Slide 1: title ----------
s = slide(NAVY)
text(s, 0.8, 1.0, 11.7, 1.5, "Judge Our Own Work", 48, True, GOLD, PP_ALIGN.CENTER)
text(s, 0.8, 2.4, 11.7, 1.0, "Evaluate · Revise · Build the Portfolio", 32, True, WHITE, PP_ALIGN.CENTER)
text(s, 0.8, 3.8, 11.7, 1.2, "Grade 7 MAPEH · Music and Arts · Term 3, Week 10", 26, False, LBLUE, PP_ALIGN.CENTER)
text(s, 0.8, 5.0, 11.7, 1.0, "Week 9 we showed our work. This week we judge it, fix one thing, and keep the proof.", 24, False, WHITE, PP_ALIGN.CENTER)
notes(s, "Welcome the class. Last week was the showcase. This week we look at our own work like real artists: judge it honestly, fix one thing, keep the proof.", "What did your group show last week?", "Point at the three verbs: Evaluate, Revise, Portfolio.")

# ---------- Slide 2: standards (verbatim) ----------
s = slide()
text(s, 0.6, 0.25, 12.1, 0.9, "Our Standards", 34, True, NAVY)
box(s, 0.6, 1.3, 12.1, 2.2, XLBLUE, TEAL)
text(s, 0.85, 1.45, 11.6, 2.0, "CONTENT STANDARD: The learners demonstrate understanding of the interrelationships among integrative Music and Arts of the Philippines and selected Southeast Asian countries.", 24, True, NAVY)
box(s, 0.6, 3.8, 12.1, 2.6, SAND, GOLD)
text(s, 0.85, 3.95, 11.6, 2.4, "PERFORMANCE STANDARD: The learners integrate their informed understanding of the customs and traditions of the Philippines and selected Southeast Asian countries using relevant conventional, contemporary, and/or emerging concepts, processes, and/or practices in Music and Arts.", 24, True, NAVY)
strip(s, "Standards: understand the arts · use tradition knowledge.")
notes(s, "Read both standards aloud, slowly. These are the same standards all term.", "Which standard talks about UNDERSTANDING? Which one talks about USING what we know?", "Point at each standard box as you read it.", CREDIT)

# ---------- Slide 3: week map ----------
content(1, "Week 10 Map — Three Jobs", ["S1 · Judge our own work (Feldman)", "S2 · Fix ONE thing (revision)", "S3 · Build the portfolio (keep the proof)"], TEAL,
        "Week 10: Judge it · Fix one thing · Keep the proof.",
        "Three sessions, three jobs. Today is job one: judge our own work.", "Which job sounds hardest? Why?", "Point at each job line in order.",
        "Three jobs", "Tulo ka trabaho karong semana: hukman ang atong buhat, ayohon ang usa ka butang, ug tipigan ang pruweba sa portfolio.")

content(1, "Recall — What Is Integrative Art?", ["Blends two or more art forms into ONE whole", "Painting + sculpture, or dance + music + theater", "Our showcase works are integrative works"], PURPLE,
        "Integrative art: two or more art forms in one whole.",
        "Recall the term's key definition, from Week 1. Integrative art blends two or more art forms into one whole.", "Name two art forms blended in your group's work.", "Point at the definition lines.",
        "One whole")
content(1, "Judging Displayed vs Performed Work", ["Displayed work: look closely, walk around it", "Performed work: props + plan + walk-through memory", "Both use the SAME four Feldman steps"], NAVY,
        "Two kinds of work, same four steps.",
        "Displayed pieces we can hold and turn. Performances we walk through again with props and the plan. The steps do not change.", "Which kind is your group's work?", "Point at the two kind lines.",
        "Two kinds")

# ================= SESSION 1 =================
divider(1, "Judge Our Own Work", "Feldman's four steps — this time on OUR showcase work",
        "Session 1. In Week 5 we judged other works. Today we judge our own.", "Who remembers the four Feldman steps?")
content(1, "Why Judge Our Own Work?", ["Artists look at their own work with clear eyes", "Honest judging makes the work better", "Praise with no proof teaches us nothing"], GOLD,
        "Honest judging makes our work better.",
        "Judging our own work is not about feeling bad. It is how artists grow.", "Is it easy or hard to see mistakes in your own work?", "Point at the second bullet: honest judging.",
        "Clear eyes", "Ang matinud-anong paghukom makapaayo sa atong buhat — dili kini pagdaot, pagtudlo kini.")
content(1, "Two Hard Words, Made Easy", ["EVALUATE = judge a work step by step, with proof", "EVIDENCE = a fact you can point at", "Example: 'The face is dark' is evidence. 'It is ugly' is not."], PURPLE,
        "Evaluate = judge with steps. Evidence = a fact I can point at.",
        "Evaluate means judge step by step. Evidence means a fact you can point at.", "Point at something in this room and give me evidence about it.", "Point at the two word boxes.",
        "Proof words", "Ang evidence kay kamatuoran nga imong matudlo — dili lang pagbati.")
content(1, "Feldman's Four Steps — The Order", ["1 · DESCRIPTION — facts only", "2 · ANALYSIS — how parts are arranged", "3 · INTERPRETATION — meaning + tradition", "4 · JUDGEMENT — honest opinion + evidence"], TEAL,
        "Description · Analysis · Interpretation · Judgement.",
        "Feldman's model, from Week 5. Four steps, always in this order.", "Say the four steps with me. Which step is last?", "Point at each step as the class says it.",
        "Four steps", "Ubos sa Feldman: una ihulagway, ikaduha susihon ang pagkahan-ay, ikatulo hubaron ang kahulogan, ikaupat hukman nga may pruweba.")
content(1, "Step 1 · Description — Facts Only", ["List what you can SEE or HEAR", "Materials, colors, parts, number of scenes", "NO value words: no 'beautiful', no 'ugly'"], RED,
        "Description: facts only. No value words.",
        "Description is a list of facts. If you can point at it, it belongs here.", "Give me one fact about our example puppet — no value words!", "Point at the NO value words line.",
        "Facts only")
content(1, "Step 2 · Analysis — How Parts Fit", ["What REPEATS? (a color, a song, a move)", "What is the ORDER? (Scene 1, 2, 3…)", "What is DIFFERENT or in contrast?"], TEAL,
        "Analysis: what repeats, what order, what contrasts.",
        "Analysis studies how the parts are arranged — like arranging chairs in rows.", "In our showcase work, what repeated?", "Point at the three question lines.",
        "How parts fit")
content(1, "Step 3 · Interpretation — Meaning", ["What does the work MEAN or make us feel?", "Which CUSTOM or TRADITION does it show?", "Say: 'This shows the tradition of ___ because ___'"], PURPLE,
        "Interpretation: the meaning + the tradition it shows.",
        "Interpretation explains the meaning. It connects the work to a custom or tradition.", "What tradition does your group's work show?", "Point at the sentence frame.",
        "Meaning", "Ang interpretation mosaysay sa kahulogan ug sa tradisyon nga gipakita sa buhat.")
content(1, "Step 4 · Judgement — Honest + Proof", ["Say ONE strength — with evidence", "Say ONE thing that did NOT work — with evidence", "Every judgement needs a 'because' + a fact"], GOLD,
        "Judgement: one strength + one weakness, each with evidence.",
        "Judgement is your honest opinion — but every sentence needs proof from steps 1 and 2.", "Why must a judgement have a 'because'?", "Point at the two judgement lines.",
        "Honest + proof", "Ang hukom kinahanglan matinud-anon ug may pruweba — usa ka kusog ug usa ka kahuyang.")
content(1, "Hand Signs — Remember Week 5", ["Eyes = Description (I see facts)", "Hands arranging = Analysis (parts in order)", "Heart + head = Interpretation (meaning)", "Scale = Judgement (weighing the work)"], GREEN,
        "Eyes, hands, heart, scale — the four signs.",
        "Show the sign as I name each step. The class copies.", "Show me the sign for Judgement!", "Point at each sign line as learners show it.",
        "Hand signs")
content(1, "The Honest Rules", ["Rule 1 · Facts first, feelings later", "Rule 2 · Praise needs proof, blame needs proof", "Rule 3 · We judge the WORK, never the person"], NAVY,
        "Judge the work, never the person.",
        "Three rules keep our judging fair and safe.", "Which rule protects our classmates' feelings?", "Point at Rule 3 and read it aloud together.",
        "Fair rules")
content(1, "Evidence or Just Opinion?", ["'The puppet is brown cardboard.' → EVIDENCE", "'The dance was boring.' → OPINION, no proof", "'Scene 3 was too fast — four events in ten seconds.' → EVIDENCE"], RED,
        "Evidence can be pointed at. Opinion alone cannot.",
        "Read each line. Class calls out: evidence, or just opinion?", "Make line 2 into evidence — what fact could we add?", "Point at each line as the class answers.",
        "Spot the proof")
content(1, "Worked Example — The Sampaguita Group", ["A shadow-play scene (our practice work)", "Cardboard fisherman puppet + cloth screen", "Bamboo sticks, one narration card, three scenes"], TEAL,
        "Worked example: the Sampaguita shadow-play scene.",
        "This is our practice work. We judge it together before you judge your own.", "What materials can you name already?", "Point at the three fact lines.",
        "Practice work")
content(1, "Example · Description (Facts)", ["Puppet is brown cardboard; one arm moves", "Screen is white cloth; light comes from a flashlight", "Story has three scenes; card has six lines"], RED,
        "Example Description: brown puppet, white screen, three scenes.",
        "Facts only. Check me: did I use any value word?", "Find one more fact I could add.", "Point at each fact line.",
        "Facts")
content(1, "Example · Analysis (Arrangement)", ["The moving arm repeats in every scene", "Shaker music plays only in Scene 2", "Colors are only brown and white"], TEAL,
        "Example Analysis: arm repeats; music in Scene 2 only.",
        "Analysis: what repeats, what is different?", "What repeats in this work?", "Point at the repetition line.",
        "Arrangement")
content(1, "Example · Interpretation (Meaning)", ["The work feels calm and slow", "It tells about waiting for a good catch", "It shows the PATIENCE of fisherfolk — a coastal custom"], PURPLE,
        "Example Interpretation: patience of fisherfolk.",
        "Interpretation gives the meaning and names the custom.", "Which custom does this work show?", "Point at the custom line.",
        "Meaning", "Ang kahulogan: ang pailob sa mga mangingisda — usa ka kostumbre sa baybayon.")
content(1, "Example · Judgement (With Proof)", ["STRENGTH: story is clear — each scene has one event", "DID NOT WORK: the face cannot be seen — dark puppet, dim screen", "One fix is already hiding here… can you spot it?"], GOLD,
        "Example Judgement: clear story, but the face cannot be seen.",
        "One strength, one thing that did not work — each with a because.", "What fix does this Judgement point to?", "Point at the DID NOT WORK line.",
        "Proof + verdict", "Usa ka kusog, usa ka wala molampos — matag usa may pruweba.")
content(1, "Your Turn — Get Your Work", ["Display groups: bring your piece, props, costumes here", "Performance groups: props + your Week 4 plan", "Sit with YOUR work in front of your group"], GREEN,
        "Your work in front of you — then we judge it.",
        "Groups, get your work. Display groups bring the piece. Performance groups bring props and the plan.", "Does every group have its work or its props + plan?", "Point at each instruction as groups move.",
        "Get your work")
content(1, "Performance Groups — Walk It Through", ["No full show — walk through it step by step", "Stop at each scene: what happens here?", "Use the plan to remember the order"], TEAL,
        "Performance groups: walk through, scene by scene.",
        "Performance groups do not perform again. Walk through the show slowly, scene by scene, with props.", "What helps us remember the order? (The plan!)", "Point at the walk-through steps.",
        "Walk-through")
content(1, "The Feldman Sheet — Four Boxes", ["Box 1 Description · Box 2 Analysis", "Box 3 Interpretation · Box 4 Judgement", "Scribe writes — or dictate to your partner"], NAVY,
        "Feldman sheet: four boxes, in order.",
        "Your group sheet has four boxes, one per step. Fill them in order.", "Which box comes third?", "Point at the four box names.",
        "Four boxes")
content(1, "Sentence Frames — Use These", ["'I can see ___.'", "'The work uses ___ again and again.'", "'This shows the tradition of ___ because ___.'"], PURPLE,
        "Frames: I can see… · again and again · This shows…",
        "These frames help every group start each box.", "Read frame 1 with me. Now frame 3.", "Point at each frame as it is read.",
        "Start lines")
content(1, "The Hard Part — What Did NOT Work", ["Every real work has one weak part", "Naming it is NOT shameful — it is the artist's job", "Tomorrow, this weak part becomes your ONE fix"], RED,
        "Name what did not work — that becomes tomorrow's fix.",
        "The hardest box is the honest one. But tomorrow you will fix exactly this part.", "Why is naming a weak part a good thing?", "Point at the second bullet.",
        "Be honest", "Ang pag-angkon sa kahuyang dili kaulaw — trabaho kini sa artist, ug mao kini ang ayohon ugma.")
content(1, "Strength + Weakness Hunt", ["Find ONE strength — point at its evidence", "Find ONE thing that did not work — point at its evidence", "No evidence? It does not go on the sheet yet"], GOLD,
        "One strength + one weakness — both with evidence.",
        "Groups, hunt now: one strength, one weakness, evidence for both.", "Show me with your fingers: how many evidence lines does your Judgement have?", "Point at the hunt steps.",
        "Hunt time")
check(1, "Check Point — Feldman Order", ["1 · What is step 2 of Feldman's Model?", "2 · Which step uses NO value words?", "3 · A judgement needs a 'because' plus what?"],
        "Order: Description, Analysis, Interpretation, Judgement.",
        "Quick check. Answers aloud first. Step 2 is Analysis. Description uses no value words. A judgement needs a because plus a fact — evidence.")
content(1, "Pair Swap — Check Another Group", ["Swap Feldman sheets with a partner group", "Read their Judgement: does each sentence have evidence?", "Mark ✓ if yes, ? if the proof is missing"], GREEN,
        "Swap sheets. Check: does every judgement have evidence?",
        "Fresh eyes catch missing proof. Mark check or question mark.", "What do you mark if a sentence has no because?", "Point at the swap steps.",
        "Fresh eyes")
content(1, "Exit Check — Session 1", ["Say or write ONE judgement sentence about YOUR work", "It must have a strength or a weakness + evidence", "Oral answers and pair scribes are welcome"], NAVY,
        "Exit: one judgement sentence, with evidence.",
        "Exit check. One sentence about your own work, with proof. Say it, write it, or dictate it.", "Who wants to say theirs aloud?", "Point at the exit instructions.",
        "Exit check")
content(1, "Session 1 Recap", ["We judged OUR work with Feldman's four steps", "Our Judgement names a strength + a weakness, with proof", "Tomorrow: we FIX the weakness — just one thing"], TEAL,
        "S1 done: judged honestly. Tomorrow we fix one thing.",
        "Recap the day in one line each: what did we do first? Then? Last?", "What will Session 2 do with our Judgement?", "Point at the three recap lines.",
        "Recap")

# ================= SESSION 2 =================
divider(2, "Fix One Thing", "Revision: one small change, chosen by our Judgement, finished today",
        "Session 2. Yesterday we judged. Today we fix — one thing only.", "What did your group's Judgement say did not work?")
content(2, "Recap — Your Judgement Leads", ["Yesterday: strength + weakness, with evidence", "Today we work on the WEAKNESS only", "One weakness → one fix. That is the plan."], GOLD,
        "The weakness from Judgement = today's fix.",
        "Your Judgement is the boss today. It already told you what to fix.", "Read your group's weakness line to your group.", "Point at the plan line.",
        "Judgement leads")
content(2, "What Is Revision?", ["REVISE = make ONE small change to make a work better", "Revision is NOT a new work", "Revision is NOT throwing the work away"], PURPLE,
        "Revise = one small change to make the work better.",
        "Revise is a new hard word. It means one small change — not a new work.", "Is building a whole new puppet a revision? (No!)", "Point at the definition line.",
        "New word", "Ang revise nagpasabot: usa ka gamay nga kausaban aron mapaayo ang buhat — dili bag-ong buhat.")
content(2, "Pick ONE Fix — Only One", ["One fix, finished today, beats five fixes half-done", "Choose from YOUR Judgement — not a new idea", "The whole group must agree: this one"], RED,
        "One fix only — the one your Judgement named.",
        "Groups love big plans. Today: one fix, finished well.", "Why only one?", "Point at the first bullet.",
        "Only one")
content(2, "The Fixable Test — Three Questions", ["1 · Can we FINISH it today?", "2 · Are the MATERIALS already here?", "3 · Is it SAFE?", "All three must be YES"], TEAL,
        "Fixable Test: finish today? Materials here? Safe?",
        "Before you start, test your fix with three questions. All three must be yes.", "Ask question 1 with me. Question 2? Question 3?", "Point at each question.",
        "Three questions", "Tulo ka pangutana: mahuman ba karon? naa ba ang materyales? luwas ba? Kinahanglan OO ang tulo.")
content(2, "The Fix Menu — Four Fix Types", ["1 · REPAIR — fix what is broken", "2 · REPAINT — color so a part can be seen", "3 · RE-BLOCK — move performers in one scene", "4 · REWRITE A CARD — clearer words on one card"], GREEN,
        "Fix menu: repair, repaint, re-block, rewrite a card.",
        "Four kinds of small fixes. One of them matches your Judgement.", "Which fix type fixes a broken puppet arm?", "Point at each fix type.",
        "Fix menu")
content(2, "Fix Type 1 · Repair", ["Glue, tape, re-tie, re-stitch", "For: broken, loose, falling-apart parts", "Test it: does it hold now? Shake it gently!"], RED,
        "Repair: fix what is broken so it holds.",
        "Repair is for broken things. After repair, test it gently.", "What in your work is broken or loose?", "Point at the test line.",
        "Repair")
content(2, "Fix Type 2 · Repaint", ["Add or change COLOR so a part can be SEEN", "Light color on dark, dark outline on light", "For: faces, symbols, titles no one could see"], GOLD,
        "Repaint: color so the important part can be seen.",
        "Our example needs this one: a light outline for the dark face.", "Which part of your work is hard to see?", "Point at the for-line.",
        "Repaint")
content(2, "Fix Type 3 · Re-Block a Scene", ["Change WHERE performers stand or move", "Key action moves to the FRONT / CENTER", "Run the changed part TWICE to practice"], TEAL,
        "Re-block: move the key action where all can see it.",
        "Re-blocking changes positions in one scene — no new props needed.", "In your scene, what must the audience see best?", "Point at the run-twice line.",
        "Re-block")
content(2, "Fix Type 4 · Rewrite a Card", ["Change the WORDS on one narration or label card", "Shorter sentences · easier words · bigger letters", "Read it aloud: can a classmate understand it at once?"], PURPLE,
        "Rewrite a card: shorter, easier, bigger.",
        "If the Judgement said the words were hard or unclear, rewrite the card.", "Read your card aloud — where do listeners get lost?", "Point at the read-aloud test.",
        "Rewrite")
content(2, "Weak Fix vs Strong Fix", ["WEAK: 'Make everything better' (too big, no match)", "STRONG: 'Repaint the face outline light' (one thing, matches Judgement)", "A strong fix can be SAID in one sentence"], NAVY,
        "Strong fix: one sentence, matches the Judgement.",
        "Compare these two fix plans. Which one can finish today?", "Say your group's fix in ONE sentence.", "Point at the strong example.",
        "Say it in one line")
content(2, "Plan the Fix — Three Lines", ["WHAT changes: ___", "WHO does it: ___ (names/roles in your group)", "WHAT we need: ___ (materials already here)"], GREEN,
        "Fix plan: what changes, who does it, what we need.",
        "Write or dictate your three-line fix plan before touching the work.", "Which line tells the materials?", "Point at the three plan lines.",
        "Fix plan")
content(2, "Materials + Safety", ["Use ONLY what is in the room", "Scissors and tools: teacher's rules, slow hands", "Paint and glue stay on the work — not on uniforms"], RED,
        "Materials in the room only. Tools slow and safe.",
        "Safety first. No running with tools. Ask before borrowing.", "What do we do if we need a material that is not here? (Choose a smaller fix!)", "Point at the safety lines.",
        "Stay safe")
content(2, "Demo — Repaint, Start to Finish", ["Teacher demo: the example's dark face", "Light outline → face appears on the screen", "Time it: small fixes take minutes, not hours"], GOLD,
        "Demo: light outline makes the face appear.",
        "Watch the demo fix on our example work. Small, fast, finished.", "What changed? What stayed the same?", "Point at the demo steps.",
        "Demo fix")
content(2, "Fix Time — Roles in the Group", ["HANDS: do the fix", "EYES: watch — does it match the plan?", "VOICE: reads the Judgement line aloud when asked", "TIME-KEEPER: watches the clock, warns at 5 minutes left"], TEAL,
        "Fix roles: hands, eyes, voice, time-keeper.",
        "Every member has a job during fix time.", "Which role checks the fix against the Judgement?", "Point at each role.",
        "Group roles")
content(2, "Fix Time — Do It Now", ["20 minutes of fix time", "Work at your desks — materials stay in your area", "Teacher walks around with your fix plans"], GREEN,
        "Fix time: 20 minutes. Start from your plan.",
        "Fix time starts now. Follow your three-line plan.", "What is your group's first step?", "Point at the time line.",
        "Do it")
content(2, "Does the Fix Match the Judgement?", ["Read your Judgement weakness aloud", "Look at your fix: does it fix THAT problem?", "Yes → done. No → adjust the fix, not the Judgement"], PURPLE,
        "Check: the fix must match the Judgement.",
        "Last check before the show: read the weakness, look at the fix. Do they match?", "What do we adjust if they do not match?", "Point at the yes/no lines.",
        "Match check", "Basaha ang kahuyang, tan-awa ang pag-ayo — nagtumbok ba sila sa usag usa?")
check(2, "Check Point — Fixable Test", ["1 · Name the three Fixable Test questions.", "2 · 'Build a new stage tomorrow' — does it pass? Why?", "3 · Which fix type fixes words that are too hard?"],
        "Test: finish today? Materials here? Safe?",
        "Answers: the three questions are finish today, materials here, safe. The new stage fails — not today, no materials. Hard words need rewrite a card.")
content(2, "Quick Show — Rules", ["Show ONLY the changed part", "30–45 seconds per group, at your desks", "Say: 'Before… After… Because our Judgement said…'"], NAVY,
        "Quick show: only the changed part, before → after.",
        "The quick show is short. Only the changed part. Use the frame.", "Say the frame with me.", "Point at the frame line.",
        "Quick show")
content(2, "Quick Show — The Frame", ["BEFORE: 'Before, the face could not be seen.'", "AFTER: 'Now the light outline shows the face.'", "BECAUSE: 'Our Judgement said the face was too dark.'"], GOLD,
        "Frame: Before… After… Because our Judgement said…",
        "Every group uses the same three-part frame. It proves the fix matches the Judgement.", "Which part tells the evidence?", "Point at the BECAUSE line.",
        "The frame")
content(2, "Exit Check — Session 2", ["Say or write: 'We changed ___ because our Judgement said ___.'", "Oral answers and pair scribes are welcome", "No finished fix? Say what is left + when you will finish"], TEAL,
        "Exit: We changed ___ because our Judgement said ___.",
        "Exit check uses the revision frame. Fill both blanks honestly.", "Who can say their sentence now?", "Point at the frame.",
        "Exit check")
content(2, "Fix Gallery — Match the Fix", ["'Arm fell off in Scene 2' → REPAIR", "'Face too dark to see' → REPAINT", "'Back row could not see the dance' → RE-BLOCK", "'Card words too hard' → REWRITE A CARD"], NAVY,
        "Match: broken→repair, dark→repaint, hidden→re-block, hard words→rewrite.",
        "Four Judgements, four fixes. Call out the matching fix type for each.", "Which fix matches a narration card no one understood?", "Point at each judgement-fix pair.",
        "Match the fix")
content(2, "If Your Fix Fails Midway", ["STOP — do not force it", "Ask: can a SMALLER fix solve the same problem?", "Tell the teacher; adjust the fix, keep the Judgement"], RED,
        "Fix failing? Choose a smaller fix for the same problem.",
        "Sometimes a fix breaks or runs long. The Judgement stays; the fix can shrink.", "What stays the same when a fix shrinks? (The Judgement!)", "Point at the ask line.",
        "Shrink the fix")
content(2, "Session 2 Recap", ["We chose ONE fix from our Judgement", "It passed the Fixable Test — and we FINISHED it", "Tomorrow: the portfolio keeps all the proof"], GREEN,
        "S2 done: one fix, applied. Tomorrow: portfolio.",
        "Recap: what did we choose? What test did it pass? What did we show?", "What will the portfolio keep tomorrow?", "Point at the three recap lines.",
        "Recap")

# ================= SESSION 3 =================
divider(3, "Build the Portfolio", "Keep the whole story of our work: plan, sketches, drawing, evaluation, reflection",
        "Session 3. Today we keep the proof — the portfolio.", "What five things go inside? Let us learn them.")
content(3, "What Is a Portfolio?", ["PORTFOLIO = a folder that keeps a work's whole story", "Plan → sketches → finished work → evaluation → reflection", "Artists keep portfolios to show how they grow"], PURPLE,
        "Portfolio: a folder with our work's whole story.",
        "A portfolio is not decoration. It is proof of how the work was made and judged.", "What story does a portfolio tell?", "Point at the story line.",
        "New word", "Ang portfolio usa ka folder nga nagtipig sa tibuok sugilanon sa atong buhat.")
content(3, "The Checklist — Five Contents", ["1 · PLAN — the group plan sheet", "2 · SKETCHES — draft drawings", "3 · DRAWING — of the finished work", "4 · FELDMAN SHEET — our evaluation", "5 · REFLECTION — my own words/drawing"], TEAL,
        "Checklist: plan, sketches, drawing, Feldman sheet, reflection.",
        "Five contents. The checklist stays on the board, with pictures. Count them on your fingers.", "How many contents? Show me five fingers!", "Point at each content line.",
        "Five contents", "Lima ka sulod: plano, sketches, drawing, Feldman sheet, ug reflection.")
content(3, "Content 1 · The Plan Sheet", ["Your group's Week 4 Creative-Work Plan", "The original — or a copy if the original is shared", "It has EIGHT components"], NAVY,
        "Content 1: the group plan sheet (8 components).",
        "The plan sheet is where the work began.", "How many components does the plan have?", "Point at the eight-components line.",
        "The plan")
content(3, "Spiral · The 8 Plan Components", ["1 Introduction selection · 2 Media & materials", "3 Sketches & drafts · 4 Concept development", "5 Techniques & processes · 6 Research notes", "7 Project timeline · 8 Theme selection"], GOLD,
        "8 components: from theme selection to timeline.",
        "Quick spiral review from Week 4 — the eight components of every plan.", "Which component lists Weeks 6, 7, 8 jobs? (Project timeline!)", "Point at each component pair.",
        "8 components", "Walo ka bahin sa plano — ang timeline mao ang lista sa mga semana.")
content(3, "Content 2 · Sketches", ["Your DRAFT drawings — rough is fine", "Sketches show the work BEFORE it was finished", "Do NOT throw rough sketches away — they are proof"], GREEN,
        "Content 2: sketches — rough ones count.",
        "Sketches are plan drawings. Rough is good — they show your thinking.", "Why do we keep rough sketches?", "Point at the do-not-throw line.",
        "Sketches")
content(3, "Content 3 · Drawing of the Finished Work", ["Draw the work AS IT IS NOW — after the fix", "Add LABELS: parts, materials, the fixed part", "A photo only if the teacher says so — NEVER required"], TEAL,
        "Content 3: drawing of the finished, revised work.",
        "Your drawing shows the final work — with the fix in it. Labels carry the meaning.", "Must anyone bring a photo? (No — never required.)", "Point at the labels line.",
        "Drawing")
content(3, "How to Draw a Labeled Diagram", ["Step 1 · Draw the big shape first", "Step 2 · Add the parts, one by one", "Step 3 · Lines + words label each part; star the FIXED part"], RED,
        "Diagram: big shape, parts, labels — star the fix.",
        "Watch: big shape first, then parts, then labels. Star the part you fixed.", "What does the star mean?", "Point at step 3.",
        "Diagram steps")
content(3, "Content 4 · The Feldman Sheet", ["Your group's four-step evaluation (Session 1)", "It proves you judged honestly — strength AND weakness", "It explains WHY you made your fix"], GOLD,
        "Content 4: the Feldman sheet — our honest judging.",
        "The Feldman sheet is the heart of the portfolio. It explains the fix.", "Which session made this sheet?", "Point at the proves line.",
        "Feldman sheet")
content(3, "Content 5 · My Reflection", ["MY OWN words about our work", "It names the CUSTOM or TRADITION our work shows", "It says one thing I LEARNED"], PURPLE,
        "Content 5: my reflection — my own words.",
        "The reflection is yours alone, not the group's.", "What two things must it have? (Tradition named + one thing learned.)", "Point at the two must lines.",
        "Reflection", "Ang reflection imoha gyud — nganli ang tradisyon ug usa ka butang nga nakat-onan.")
content(3, "Reflection — Three Ways, All Equal", ["WRITE it — three honest sentences", "DICTATE it — say it, a partner/teacher writes your words", "DRAW it + caption — draw the key moment, add one line"], GREEN,
        "Reflection: write it, dictate it, or draw it + caption.",
        "Three ways to reflect. All three count the same.", "Which way will you choose?", "Point at the three ways.",
        "Three ways")
content(3, "Reflection Frame", ["'Our work shows the tradition of ___ when ___.'", "'I learned ___.'", "Example: '…shows the tradition of Sinulog when we dance with the Santo Niño image. I learned to judge with evidence.'"], NAVY,
        "Frame: Our work shows the tradition of ___ when ___.",
        "Use the frame if writing is hard. It guarantees the tradition is named.", "Read the example with me.", "Point at the example line.",
        "The frame")
content(3, "Build Time — Assembly Steps", ["1 · Folder ready, name on the cover", "2 · Order inside: plan, sketches, drawing, Feldman sheet", "3 · Reflection goes LAST — it is made today", "4 · Check against the board checklist"], TEAL,
        "Assemble: plan, sketches, drawing, Feldman sheet, reflection.",
        "Build in order. The checklist on the board is your guide.", "What goes last? Why?", "Point at the order line.",
        "Assemble")
content(3, "Cover Page — Make It Yours", ["Write or draw: work title + group name", "Your name — big and clear", "'Week 10 Portfolio' on the cover"], GOLD,
        "Cover: title, group, my name, Week 10 Portfolio.",
        "The cover tells whose story this is.", "What four things go on the cover?", "Point at the cover lines.",
        "Cover page")
content(3, "Partner Check — Swap Portfolios", ["Swap with a partner", "Check the five contents, one by one, aloud together", "Return it with ONE kind, specific comment"], GREEN,
        "Swap. Check five contents. One kind comment.",
        "Partners check each other against the checklist — read each item aloud together.", "What do you say if one content is missing? (Name it kindly + where it goes.)", "Point at the swap steps.",
        "Partner check")
content(3, "Missing an Item? Fix It Window", ["A missing item is not the end", "Name WHAT is missing and WHERE it goes", "Week 11 starts with a fix-it window"], RED,
        "Missing item? Name it — Week 11 fix-it window.",
        "Honest checking finds gaps. Gaps can be fixed in Week 11's opening window.", "What do we write on the checklist if an item is missing?", "Point at the fix-it line.",
        "Fix-it window")
content(3, "Spiral · The Four Lenses Again", ["1 · Medium & materials · 2 · Performance styles & techniques", "3 · Visual elements & symbolism · 4 · Cultural & historical context", "Komedya colors: dark = Christians, red = Moors (lens 3)"], PURPLE,
        "Four lenses: medium, performance, visual meaning, context.",
        "Spiral review from Week 1 — the four lenses, one last time this week.", "Which lens studies what colors mean?", "Point at the komedya line.",
        "Four lenses", "Ang upat ka lente: materyales, paagi sa pasundayag, kahulogan sa kolor ug simbolo, ug kultura.")
content(3, "Reflection Circle — Closing", ["Standing circle — portfolios in hand", "Volunteers share ONE reflection line", "'Our work shows ___ tradition when ___.'"], TEAL,
        "Circle: one reflection line each, volunteers first.",
        "We close the week standing, sharing one line each. Listening is part of the work.", "Who will share first?", "Point at the frame line.",
        "Circle time")
check(3, "Final Check Point", ["1 · Name the five portfolio contents in order.", "2 · Which reflection forms count? (Three!)", "3 · Judgement needs strength + weakness + what?"],
        "Five contents: plan, sketches, drawing, Feldman sheet, reflection.",
        "Final check. Contents in order. Three reflection forms all count. Judgement needs evidence.")
content(3, "Week 11 Preview — Synthesis", ["Next week: look back at the WHOLE term", "Your portfolio is your memory + your proof", "Bring it — the term's story is inside it"], NAVY,
        "Week 11: synthesis. Bring your portfolio.",
        "Next week we put the whole term together. Your portfolio does the remembering.", "Why must you bring the portfolio?", "Point at the preview lines.",
        "Next week")
content(3, "Portfolio, Not Scrapbook", ["A scrapbook keeps only the PRETTY parts", "A portfolio keeps the TRUE story — rough sketches too", "Honest records are worth more than pretty ones"], RED,
        "Portfolio keeps the true story, not only the pretty parts.",
        "Do not hide the rough work. The rough sketch and the honest Judgement are the most valuable pages.", "Which is worth more to an artist: a pretty lie or a true record?", "Point at the true-story line.",
        "True story")
content(3, "Retrieval Round — Say It From Memory", ["Feldman's order? · The Fixable Test's 3 questions?", "The 5 portfolio contents? · The 4 fix types?"], TEAL,
        "Retrieval: order, test, contents, fix types — from memory.",
        "Close your notes. Say the answers from memory, groups together.", "Which list is hardest to say from memory?", "Point at each question as groups answer.",
        "From memory")
content(3, "Paalam Muna, Class", ["You judged honestly, fixed one thing, kept the proof", "That is what real artists do", "See you in Week 11 — bring your portfolio"], GOLD,
        "Great work: judged, fixed, kept. See you in Week 11.",
        "Close the week with the three verbs: judged, fixed, kept.", "Say the three verbs with me!", "Point at the three closing lines.",
        "Paalam")

prs.save(f"{BASE}/lesson-ppt.pptx")
print("slides:", len(prs.slides.__iter__.__self__._sldIdLst))
