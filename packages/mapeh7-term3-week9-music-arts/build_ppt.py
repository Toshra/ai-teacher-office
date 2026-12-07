#!/usr/bin/env python3
"""Tanghal deck builder — MAPEH 7 Term 3 Week 9: The Showcase.
All text runs >=24pt. Notes on EVERY slide: SAY / ASK / POINT AT + WRITE THIS
+ NON-READER ROUTE; BISAYA BRIDGE lines where flagged. No fake pictures of
named artworks: No named real artworks are pictured."""
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

NAVY = RGBColor(0x14, 0x2B, 0x4D); BG = RGBColor(0x10, 0x20, 0x36)
TEAL = RGBColor(0x0E, 0x7C, 0x86); GOLD = RGBColor(0xF2, 0xB8, 0x05)
WHITE = RGBColor(0xFF, 0xFF, 0xFF); LIGHT = RGBColor(0xDC, 0xE6, 0xF0)

prs = Presentation()
prs.slide_width = Inches(13.333); prs.slide_height = Inches(7.5)
BLANK = prs.slide_layouts[6]

S = []
def add(sess, title, bullets, vis, wt, bridge=False): S.append((sess, title, bullets, vis, wt, bridge))
# Opening
add("WEEK 9","It's Showtime: The Showcase",["Week 9 is SHOWCASE week — the term's big finale","Every group presents its FINISHED integrative creative work","MAPEH 7 · Music and Arts · Term 3 · Week 9"],"IT'S SHOWTIME","Week 9 = the showcase",True)
add("STANDARDS","Our Standards",["Content: The learners demonstrate understanding of the interrelationships among integrative Music and Arts of the Philippines and selected Southeast Asian countries.","Performance: The learners integrate their informed understanding of the customs and traditions of the Philippines and selected Southeast Asian countries using relevant conventional, contemporary, and/or emerging concepts, processes, and/or practices in Music and Arts."],"TWO STANDARDS","Copy the two standards",True)
add("WEEK 9","Our Competency This Week",["Produce integrative creative works using relevant conventional, contemporary, and/or emerging concepts, processes, and/or practices in Music and Arts","...showing an informed understanding of the customs and traditions of the Philippines and selected Southeast Asian countries","In short: SHOW the work — and let the tradition shine inside it"],"SHOW THE WORK","Competency 5: produce integrative creative works")
add("REVIEW","Remember: Integrative Art",["Integrative art, also referred to as interdisciplinary art, is a form of artistic expression that blends two or more traditionally separate art forms to create a unified whole.","It can combine painting, sculpture, and architecture — or dance, music, and theater."],"MANY ARTS, ONE WORK","Integrative art = 2+ art forms blended into one")
add("REVIEW","Our Four Lenses (Week 1)",["1 · Medium and materials — what is it made of?","2 · Performance styles and techniques — how is it done?","3 · Visual elements and symbolism — what do the designs mean?","4 · Cultural and historical context — what beliefs and history are inside?"],"FOUR LENSES","Four lenses: medium · performance · meaning · context")
add("REVIEW","Feldman's Four Steps (Week 5)",["1 Description — list what you see and hear","2 Analysis — how the parts are arranged","3 Interpretation — the meaning, from evidence","4 Judgement — strengths, with support"],"FELDMAN'S STEPS","Feldman: Describe · Analyze · Interpret · Judge",True)
add("REVIEW","The Four Pairs (Week 1)",["Musical plays: Komedya (PH) / Hát Bội (Vietnam)","Epics: Biag ni Lam-Ang (PH) / Ramakien (Thailand)","Shadow puppetry: Carillo (PH) / Wayang Kulit (Indonesia)","Festivals: Sinulog (PH) / Thingyan (Myanmar)"],"FOUR PAIRS","Pairs: plays · epics · puppets · festivals")
add("REVIEW","Where We Are: The Term Road",["Weeks 1–4: we studied, researched, and planned","Week 5: we learned to judge fairly (Feldman)","Weeks 6–8: production, revision, trailers","Week 9 (now): THE SHOWCASE — It's Showtime!"],"TERM ROAD","W9 = showcase, after production W6–W8")
add("WEEK 9","This Week in Three Moves",["MOVE 1 (S1): Set the stage — room, order, agreements, final polish","MOVE 2 (S2): The showcase — every group performs","MOVE 3 (S3): Judge kindly (Feldman) + certificates + reflection"],"THREE MOVES","S1 set up · S2 showcase · S3 evaluate + celebrate")
add("WEEK 9","Words of the Week",["SHOWCASE: a public showing of finished works","PROGRAM: the order of the show, announced by the host","TRAILER: a short preview that makes viewers want to watch","AUDIENCE: the people who watch — with a real job to do"],"WORD WALL","Showcase · program · trailer · audience",True)
# Session 1
add("SESSION 1","Session 1: Set the Stage",["Today: we arrange the room for the show","We post the program order and learn it","We agree how a good audience watches","Each group gets one last short polish slot"],"SET THE STAGE","S1: room · order · agreements · polish")
add("SESSION 1","What Is a Showcase?",["A showcase is a public showing of FINISHED works","Not a practice. Not a contest. A showing.","Each group shows the work it planned and built","The audience's job: watch, enjoy, respond kindly"],"A REAL SHOWING","Showcase = public showing of finished works",True)
add("SESSION 1","Showcase Is NOT a Contest",["There is no single winner in our showcase","Every group's finished work is honored","The rubric judges each WORK against the criteria","Groups are never ranked against each other"],"EVERY WORK HONORED","Showcase ≠ contest; every work honored",True)
add("SESSION 1","The Room: Two Areas",["PERFORMANCE AREA: clear floor, marked with tape","DISPLAY AREA: tables for works, costumes, props","Audience seats face the performance area","Safety lanes stay open — no bags, no blocking"],"TWO AREAS","Areas: performance floor + display tables")
add("SESSION 1","Set-Up Jobs for Everyone",["Chairs team: rows straight, aisles open","Tape team: mark the performance area","Display team: tables ready, works placed gently","Everyone has a job. Fast hands, quiet voices."],"EVERYONE HELPS","Set-up: chairs · tape · display")
add("SESSION 1","Safety on Show Day",["Floor clear in the performance area","Sound: loud enough to hear, never to hurt","Props stay at the display tables until your slot","Stop signal: raised hand + FREEZE = bodies still"],"SAFE SHOW","Safety: floor · sound · props · freeze")
add("SESSION 1","The Program Order",["The order of groups is posted BEFORE the show","Big slot NUMBER + group COLOUR + work TITLE","Teacher reads the whole order ALOUD","Nobody must read silently to follow the show"],"PROGRAM ORDER","Order posted as a picture schedule",True)
add("SESSION 1","Find Your Slot",["Look at the picture schedule with your group","Say your slot number and colour aloud","Know who performs BEFORE you — that is your warning","Be on standby during their slot"],"KNOW YOUR SLOT","My slot: number + colour (say it aloud)")
add("SESSION 1","The Host",["The TEACHER hosts the show, with a program script","The host announces every group and title aloud","The host reminds us of the agreements","The host thanks every group after its work"],"THE HOST","Host = teacher with the program script")
add("SESSION 1","Audience Agreements",["1 · WATCH FULLY: eyes and ears on the work","2 · APPLAUD every group at the end","3 · SPEAK KINDLY AND USEFULLY after — never during","We practise all three today"],"AGREEMENTS","Agreements: watch · applaud · speak kindly",True)
add("SESSION 1","Practise: Applause",["On the count: a warm, full applause — three seconds","Applause says: we saw you, thank you","Every group gets the same warm applause","Try it now — for the group beside you!"],"APPLAUSE","Applause = we saw you, thank you")
add("SESSION 1","Practise: One Kind Sentence",["After a work, we may say ONE kind, true sentence","Start with: 'I saw…' or 'I heard…'","Example: 'I heard the drum copy the rain.'","That is Description — Feldman's step 1"],"KIND SENTENCES","Kind sentence: 'I saw… / I heard…'")
add("SESSION 1","What an Audience Never Does",["No talking during a performance","No laughing at a work — ever","No walking through the performance area","No phones out during the show"],"AUDIENCE NEVER","Never: talk · laugh at · walk through")
add("SESSION 1","The Slot: 6 Minutes",["TRAILER: 1 minute — the live preview (Week 8)","WORK: 4 minutes — the full finished piece","CHANGEOVER: 1 minute — applause, next group ready","1 + 4 + 1 = 6 minutes per group"],"SLOT = 6 MIN","Slot: 1 trailer + 4 work + 1 changeover",True)
add("SESSION 1","Trailer vs Work",["The TRAILER is the preview — 60 seconds only","The WORK is the full piece — the real showing","A trailer makes viewers WANT to watch","The trailer never replaces the work"],"PREVIEW ≠ WORK","Trailer = preview; work = the full piece")
add("SESSION 1","Final Polish Slots",["Each group: ONE short slot in the performance area","Fix ONE last thing only — the most important one","Waiting groups: silent final check at your tables","Timer rules the slot — when it ends, we stop"],"ONE LAST FIX","Polish slot: fix one last thing only")
add("SESSION 1","Choose Your One Fix",["Ask: what will the audience notice most?","A messy start? A missing sound? A loose costume?","Fix that ONE thing in your slot","Ten small fixes finish none of them"],"ONE FIX ONLY","Choose the fix the audience will notice")
add("SESSION 1","Costume and Prop Check",["Costumes complete? Nothing torn or missing?","Sound makers ready and working?","Props at the display table, in slot order","Check today — show day is too late"],"READY CHECK","Check: costumes · sound makers · props")
add("SESSION 1","Nervous? That Is Normal",["Even real performers feel nervous before a show","Breathe slowly: in for 4, out for 4","You rehearsed for three weeks — trust the work","Your class is your team, not your judges"],"BREATHE","Nervous is normal — trust the rehearsal",True)
add("SESSION 1","Quick Fire: Show Day",["What week is the showcase? Week 9!","A slot is how long? Six minutes!","Trailer length? Sixty seconds!","Audience agreement one? Watch fully!"],"QUICK FIRE","Quick fire: week · slot · trailer · watch")
add("SESSION 1","Exit Check — Session 1",["1 · Name the three audience agreements","2 · Say your group's slot number and its one final fix","Say it to your teacher, or write it with your partner","Score 0–2 · practice only — not graded"],"EXIT CHECK S1","Exit S1: 3 agreements + slot & fix")
# Session 2
add("SESSION 2","Session 2: The Showcase",["Today is the day — IT'S SHOWTIME!","The teacher hosts; groups perform in order","Trailers open each slot where the flow allows","Audience: our agreements are ON"],"SHOWTIME","S2: the showcase — every group performs")
add("SESSION 2","Opening of the Show",["Host: 'Welcome to It's Showtime — our Week 9 Showcase!'","Host recalls the three agreements","First group on standby — everyone else seated","Quiet bodies, ready eyes, warm hands for applause"],"OPENING","Opening: welcome + agreements recall")
add("SESSION 2","How a Slot Runs",["1 · Host announces the group and its title","2 · The group's 60-second live trailer","3 · The full work — 4 minutes","4 · Applause + one spoken 'I saw / I heard' + changeover"],"ANATOMY OF A SLOT","Slot: announce · trailer · work · applaud")
add("SESSION 2","Performers: Your Moment",["Enter when the host calls your group","Begin together. End together. Hold the ending.","Bow together after the applause","Leave the area clean for the next group"],"YOUR MOMENT","Perform: begin together, bow together")
add("SESSION 2","If Something Goes Wrong",["A prop falls? Keep going — the show continues","Forgot a step? Breathe, watch your group, rejoin","Real performers recover — they do not stop","The audience supports you. Always."],"KEEP GOING","Mistake? Recover and keep going",True)
add("SESSION 2","Audience During the Show",["Eyes on the work. Ears on the music.","Bodies still; voices off until the applause","Watch for things you can describe later","Your attention is a gift to the performers"],"WATCH FULLY","During: eyes · ears · still · silent")
add("SESSION 2","After Each Work",["Full applause — every group, every time","Host asks: 'One thing you saw or heard?'","One voice answers with a true Description","Then the next group is announced"],"AFTER EACH WORK","After: applaud · describe · next group")
add("SESSION 2","Description, Live",["Say only what you really SAW or HEARD","'I saw red and gold costumes.' 'I heard a slow drum.'","No 'beautiful', no 'ugly' in Description","Value words wait for Judgement (Session 3)"],"DESCRIBE IT","Live Description: saw/heard only",True)
add("SESSION 2","Changeover Minute",["Performing group exits with its props","Next group enters and sets up — quickly, quietly","Audience stays seated and watches kindly","One minute only — the timer is running"],"CHANGEOVER","Changeover: out, in, set — 1 minute")
add("SESSION 2","Display Works Speak Too",["Some works are displayed, not performed live","The group presents: what it is, what tradition, how made","Same slot, same applause, same respect","A displayed work is a full showcase work"],"DISPLAY WORKS","Display groups present their works too")
add("SESSION 2","The Host's Script",["The host follows the program script, line by line","Announce · thank · ask for one Description · announce next","The script keeps the show fair and on time","If time slips, the host protects every group's slot"],"HOST SCRIPT","Script keeps the show fair and on time")
add("SESSION 2","Time Honesty",["Six groups × 6 minutes = 36 minutes of show","Plus opening 5 and closing 4 = 45 minutes","If we had more groups, the show would continue in S3","Every group performs — the clock never eats a group"],"TIME MATH","6 groups × 6 min + 9 = 45 minutes",True)
add("SESSION 2","Closing of the Show",["Host thanks ALL groups by number and colour","Works stay on display for Session 3","Tomorrow: we judge kindly — and certificates for all","Performers, bow once more — together!"],"CLOSING","Closing: thanks to all + S3 preview")
add("SESSION 2","Quick Fire: The Show",["Who hosts? The teacher, with the script!","Trailer first or work first? Trailer first!","After the work? Applause + one Description!","Showcase is a…? Showing, not a contest!"],"QUICK FIRE","Quick fire: host · trailer · applause")
add("SESSION 2","Exit Check — Session 2",["1 · Name one work you watched today","2 · Give ONE true thing you saw or heard in it","Say it to your teacher or your partner","Score 0–2 · practice only — not graded"],"EXIT CHECK S2","Exit S2: one work + one true Description")
# Session 3
add("SESSION 3","Session 3: Judge Kindly, Celebrate",["Today: we evaluate ONE other group's work","Feldman's four steps — spoken first, scribe writes","Then: certificates for EVERY group","We close with the reflection circle"],"JUDGE + CELEBRATE","S3: Feldman evaluation · certificates · circle")
add("SESSION 3","Why We Evaluate After",["During the show we only described — one line each","Today we do the FULL four steps, calmly","Evaluation is feedback — a gift to the makers","Formative: it helps; it is not the PT grade"],"FEEDBACK TIME","Evaluation = formative feedback gift",True)
add("SESSION 3","Your Assigned Work",["Each learner evaluates ONE other group's work","Not your own group — fresh eyes only","Host groups receive the sheets after","Your words will be READ by the makers — be kind and true"],"ONE OTHER WORK","Evaluate one other group's work")
add("SESSION 3","Speak First, Scribe Writes",["Say each step ALOUD to your partner first","The scribe writes the words you said","No reading is needed to evaluate — your voice leads","Teacher reads any sheet aloud on request"],"ORAL-FIRST","Speak the steps; scribe writes them",True)
add("SESSION 3","Step 1: Description",["List ONLY what you see and hear in the work","Costumes, colours, materials, sounds, movements","NO value words — no beautiful, no ugly","If you did not see or hear it, do not write it"],"DESCRIBE ONLY","Step 1: only what is seen/heard")
add("SESSION 3","Step 2: Analysis",["How are the parts ARRANGED?","Does the music fit the movement? Do starts match?","What pattern do colours and symbols make?","Arrangement is the question of step 2"],"ANALYZE ARRANGEMENT","Step 2: how parts are arranged")
add("SESSION 3","Step 3: Interpretation",["What does the work MEAN? What story does it tell?","Frame: 'It makes me think/feel ___ because I see/hear ___'","The because-part is your evidence","A guess without evidence is not interpretation"],"MEANING + BECAUSE","Step 3: meaning with because-evidence",True)
add("SESSION 3","Step 4: Judgement",["Name the work's STRENGTHS — its best parts","Support each strength with description or analysis","Judgement is NOT 'I like it'","Judgement = strengths + support"],"STRENGTHS + SUPPORT","Step 4: strengths with support")
add("SESSION 3","Sentence Starters",["'I see… / I hear…' (Description)","'The parts are arranged so that…' (Analysis)","'It makes me think/feel… because…' (Interpretation)","'Its strength is… because…' (Judgement)"],"STARTERS","Starters for each Feldman step",True)
add("SESSION 3","The Audience Sheet",["One sheet per learner: four boxes, four steps","Scribe writes; speaker checks the words are true","Sheets go to the host group after the session","Sign with your name or your pair's names"],"AUDIENCE SHEET","Sheet: 4 boxes = the 4 steps")
add("SESSION 3","Kind, True, Useful — Again",["KIND: speak to help, never to hurt","TRUE: only what you really saw and heard","USEFUL: name a strength the group can build on","The Week 7 feedback rules still rule today"],"KIND · TRUE · USEFUL","Evaluation must be kind, true, useful",True)
add("SESSION 3","Recognition Time",["Certificates of participation and completion","One for EVERY group — effort and completion honored","Host reads each group's name and title aloud","Full applause for every group, in order"],"CERTIFICATES","Certificates for every group",True)
add("SESSION 3","What the Certificate Honors",["You PLANNED a work (Week 4)","You PRODUCED and REVISED it (Weeks 6–8)","You PRESENTED it to a real audience (Week 9)","That full journey is what we honor"],"THE JOURNEY","Honored: plan · produce · revise · present")
add("SESSION 3","Reflection Circle",["One line each — spoken, never forced in writing","'Our work shows ___ (our tradition) because ___'","Listen to every voice; applaud every speaker","The circle closes the showcase together"],"REFLECTION","Circle: 'Our work shows… because…'")
add("SESSION 3","Photos and Display (Teacher's Choice)",["The teacher MAY photograph the works today","Works MAY stay on display for other classes","This is the teacher's option — not a requirement","Makers decide with the teacher what happens next"],"TEACHER'S OPTION","Photos/display: teacher's option only")
add("SESSION 3","Week 10 Preview",["Week 10: evaluate, revise, and build your PORTFOLIO","Bring your plan, sheets, snapshot, and this evaluation","Your portfolio tells the story of your work","Keep every paper safe — they are your evidence"],"WEEK 10 AHEAD","W10: portfolio — keep all papers safe")
add("SESSION 3","Quick Fire: Feldman",["First step? Description!","Meaning with evidence? Interpretation!","Judgement needs? Strengths with support!","Certificates go to…? Every group!"],"QUICK FIRE","Quick fire: steps + certificates")
add("SESSION 3","Week 9 Synthesis",["We set the stage and agreed how to watch","Every group performed its finished work","We evaluated kindly and honored every group","That is Competency 5: producing, with understanding"],"SYNTHESIS","Synthesis: set · show · judge · celebrate")
add("SESSION 3","Exit Check — Session 3",["1 · Say Feldman's four steps in order","2 · One reflection line: what does OUR work show?","Say it in the circle, or to your teacher/partner","Score 0–2 · practice only — not graded"],"EXIT CHECK S3","Exit S3: 4 steps + reflection line")
add("SESSION 3","You Are Showcase Artists Now",["You planned a work from a real tradition","You built it, revised it, and showed it live","You watched others with respect and judged fairly","That is what integrative artists do"],"ARTISTS NOW","I can plan, produce, present, evaluate")
add("SESSION 3","Salamat, Class!",["Thank you for a true showcase","Keep your sheets and certificates safe","See you in Week 10 — portfolio week","Padayon! Keep going!"],"SALAMAT","Salamat — see you in Week 10",True)
# Extra practice / drill slides (deck must be >=75)
add("SESSION 1","Drill: Agreements Chant",["Teacher leads; class answers together","'We watch…' — FULLY! 'We give…' — APPLAUSE!","'We speak…' — KINDLY AND USEFULLY!","Chant it twice — the show runs on these words"],"CHANT","Chant: watch · applaud · speak kindly")
add("SESSION 1","Drill: Freeze and Settle",["Music plays — class moves to set-up jobs","FREEZE! Bodies still, tools down, voices off","Count the settle: under ten seconds wins","Show day needs fast, calm settles"],"FREEZE DRILL","Freeze drill: settle in under 10 seconds")
add("SESSION 1","Picture Schedule Walk",["Walk to the posted schedule with your partner","Point at YOUR group's row: number, colour, title","Point at the group BEFORE you — your standby warning","Back to seats on the signal"],"SCHEDULE WALK","Walk: find your row + the group before you")
add("SESSION 1","Trailer Check",["Your trailer must fit 60 seconds — time it today","Too long? Cut a part — never speed up the music","The trailer shows the BEST small part of the work","End the trailer wanting more"],"TRAILER CHECK","Time the trailer: 60 seconds, best part")
add("SESSION 1","Tradition Spotlight",["Name your custom or tradition in one sentence","Point at THREE places a viewer can see it","Sound? Colour? Story? Movement?","Fewer than three? Say where you will strengthen it"],"TRADITION SPOT","Tradition visible in 3 places",True)
add("SESSION 1","Session 1 Wrap",["Room set. Order posted and read aloud.","Agreements learned and practised.","One final fix chosen per group.","Tomorrow: IT'S SHOWTIME."],"WRAP S1","Wrap S1: set · posted · agreed · fixed")
add("SESSION 2","Standby Routine",["One group before yours? Your group stands by","Costumes on, props in hand, voices off","Watch the performing group — learn and support","When the host calls you: walk in together"],"STANDBY","Standby: ready, quiet, watching")
add("SESSION 2","Bow Together",["Work ends — hold the final pose, count 3","Step forward together on the applause","Bow once, together, smiling","Walk out together with your props"],"BOW","Bow: hold · step · bow · walk out")
add("SESSION 2","Audience Eyes Game",["During one work, hunt with your eyes:","One COLOUR with a meaning · one SOUND of the tradition","One MOVEMENT that tells the story","You will describe one of them after the work"],"EYES GAME","Hunt: colour · sound · movement")
add("SESSION 2","Session 2 Wrap",["Every group performed its finished work","The audience watched, applauded, described","Works stay displayed, safe and labelled","Tomorrow: Feldman + certificates"],"WRAP S2","Wrap S2: performed · watched · displayed")
add("SESSION 3","Demo: Teacher Evaluates",["Watch the teacher evaluate one work aloud","Four steps, in order, with starters","Scribes: write the teacher's words as practice","Questions after — this demo is your model"],"WATCH THE DEMO","Demo: teacher speaks the 4 steps")
add("SESSION 3","Read-Back Check",["Pairs: read your sheet ALOUD to each other","Did the scribe catch the speaker's real words?","Fix any wrong word together, kindly","Makers will read these words — make them true"],"READ IT BACK","Read-back: words true before they travel",True)
add("SESSION 3","Thank-You Round",["Find the group you evaluated — say thank you","They say thank you back — feedback is a gift both ways","One strength spoken aloud, face to face","Kind words close the showcase"],"THANK YOU","Thank-you round: strength spoken aloud",True)
add("SESSION 3","Store the Works",["Works stored flat, dry, labelled with group names","Costumes folded; sound makers in the group box","Certificates go home or into the portfolio folder","Week 10 needs these works — keep them safe"],"STORE IT RIGHT","Store: flat · dry · labelled")

assert len(S) >= 75, len(S)

def textbox(sl, x, y, w, h, text, size, color=WHITE, bold=False, align=PP_ALIGN.LEFT):
    tb = sl.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame; tf.word_wrap = True
    p = tf.paragraphs[0]; p.text = text; p.alignment = align
    for r in p.runs: r.font.size = Pt(size); r.font.bold = bold; r.font.color.rgb = color; r.font.name = "Calibri"
    return tb

def notes_for(sess, title, bullets, wt, bridge):
    say = f"SAY: Teach the slide in simple words, slowly. Key line: {bullets[0]}"
    ask = "ASK: Ask one pair to answer aloud; accept Bisaya or Taglish answers, then bridge to the English term."
    point = f"POINT AT: Point at the visual panel ({title}) while you say the key line."
    n = f"{say}\n{ask}\n{point}\nWRITE THIS: {wt}\nNON-READER ROUTE: Teacher reads all instructions and choices aloud; learners may answer orally or through their standing pair partner (partner reads/scribes). No step on this slide requires silent reading."
    if bridge: n += "\nBISAYA BRIDGE: Pause here. Explain the hard idea in Bisaya in one or two short sentences, give a local example, then return to the English term on the slide."
    return n

for i, (sess, title, bullets, vis, wt, bridge) in enumerate(S):
    sl = prs.slides.add_slide(BLANK)
    bg = sl.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
    bg.fill.solid(); bg.fill.fore_color.rgb = BG; bg.line.fill.background(); bg.shadow.inherit = False
    textbox(sl, 0.5, 0.25, 9.5, 0.5, f"{sess} · MAPEH 7 · WEEK 9", 24, GOLD, True)
    textbox(sl, 11.0, 0.25, 1.8, 0.5, f"{i+1} / {len(S)}", 24, LIGHT, False, PP_ALIGN.RIGHT)
    textbox(sl, 0.5, 0.85, 12.3, 1.1, title, 40, WHITE, True)
    import math as _m
    full = (title == "Our Standards")
    y = 2.05
    for b in bullets:
        wch = 118 if full else 54
        lines = max(1, _m.ceil(len(b) / wch))
        textbox(sl, 0.7, y, 12.3 if full else 8.6, lines * 0.44 + 0.1, "• " + b, 24, LIGHT)
        y += lines * 0.44 + 0.24
    if full:
        panel = sl.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.5), Inches(6.1), Inches(12.33), Inches(0.14))
        panel.fill.solid(); panel.fill.fore_color.rgb = TEAL; panel.line.fill.background(); panel.shadow.inherit = False
        panel = sl.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(-5), Inches(-5), Inches(0.1), Inches(0.1))
    else:
        panel = sl.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(9.6), Inches(2.0), Inches(3.2), Inches(3.4))
    panel.fill.solid(); panel.fill.fore_color.rgb = TEAL; panel.line.fill.background(); panel.shadow.inherit = False
    tf = panel.text_frame; tf.word_wrap = True
    p = tf.paragraphs[0]; p.text = vis; p.alignment = PP_ALIGN.CENTER
    for r in p.runs: r.font.size = Pt(24); r.font.bold = True; r.font.color.rgb = WHITE; r.font.name = "Calibri"
    strip = sl.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.5), Inches(6.55), Inches(12.33), Inches(0.62))
    strip.fill.solid(); strip.fill.fore_color.rgb = GOLD; strip.line.fill.background(); strip.shadow.inherit = False
    tf = strip.text_frame; tf.word_wrap = True
    p = tf.paragraphs[0]; p.text = "WRITE THIS: " + wt; p.alignment = PP_ALIGN.LEFT
    for r in p.runs: r.font.size = Pt(24); r.font.bold = True; r.font.color.rgb = NAVY; r.font.name = "Calibri"
    sl.notes_slide.notes_text_frame.text = notes_for(sess, title, bullets, wt, bridge)

prs.save("lesson-ppt.pptx")
print("slides:", len(S))
