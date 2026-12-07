#!/usr/bin/env python3
"""Tanghal deck builder — MAPEH 7 Term 3 Week 6: Production I.
All text runs >=24pt. Notes on EVERY slide: SAY / ASK / POINT AT + WRITE THIS
+ NON-READER ROUTE; BISAYA BRIDGE lines where flagged. No fake pictures of
named artworks: The Starry Night and the Lam-Ang scene appear only as
word-pictures and labeled schematic diagrams."""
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

# Week 6 slide data — appended into the W5 builder shell (add() calls)
add("WEEK 6", "Production I: We Start Making Our Work", ["Weeks 6–8: we PRODUCE our group works", "MAPEH 7 · Music and Arts · Term 3 · Week 6", "Philippines and Southeast Asia"], "PLAN · MAKE · SHOW", "Production I — Week 6: we start making", True)
add("STANDARDS", "Our Standards", ["Content: The learners demonstrate understanding of the interrelationships among integrative Music and Arts of the Philippines and selected Southeast Asian countries.", "Performance: The learners integrate their informed understanding of the customs and traditions of the Philippines and selected Southeast Asian countries using relevant conventional, contemporary, and/or emerging concepts, processes, and/or practices in Music and Arts."], "TWO STANDARDS", "Copy the two standards", True)
add("WEEK 6", "Our Competency This Week", ["Produce integrative creative works using relevant conventional, contemporary, and/or emerging concepts, processes, and/or practices in Music and Arts, showing an informed understanding of the customs and traditions of the Philippines and selected Southeast Asian countries.", "In short: MAKE the work — and show the tradition inside it"], "PRODUCE THE WORK", "Competency 5: produce integrative creative works")
add("REVIEW", "Remember: Integrative Art", ["Integrative art, also referred to as interdisciplinary art, is a form of artistic expression that blends two or more traditionally separate art forms to create a unified whole.", "It can combine painting, sculpture, and architecture — or dance, music, and theater."], "MANY ARTS, ONE WORK", "Integrative art = 2+ art forms blended into one")
add("REVIEW", "Our Four Lenses (Week 1)", ["1 · Medium and materials — what is it made of?", "2 · Performance styles and techniques — how is it done?", "3 · Visual elements and symbolism — what do the designs mean?", "4 · Cultural and historical context — what beliefs and history are inside?"], "FOUR LENSES", "Four lenses: medium · performance · meaning · context")
add("REVIEW", "Remember: Your Week 4 Plan", ["In Week 4, every group finished a Creative-Work Plan", "8 components — the plan is finished, on paper", "This week the plan comes off the paper and into our hands", "Plan → Make → Show: Week 6 is MAKE, part 1"], "PLAN → MAKE → SHOW", "Week 4 planned · Week 6 starts making", True)
add("REVIEW", "The 8 Plan Components", ["1 Introduction selection · 2 Media and materials", "3 Sketches and Drafts · 4 Concept Development", "5 Techniques and Processes · 6 Research Notes", "7 Project Timeline · 8 Theme Selection"], "8 COMPONENTS", "Plan: 8 components — know your group's plan")
add("REVIEW", "Remember: Feldman's Steps (Week 5)", ["1 Description — list what you see", "2 Analysis — how the parts are arranged", "3 Interpretation — the meaning", "4 Judgement — strengths, with support", "In Session 3 we use Steps 1–2 on OUR OWN work"], "DESCRIBE · ANALYZE", "Feldman Steps 1–2 check our own work in S3", True)
add("WORDS", "Words to Own This Week", ["Production = making a work for real", "Blocking = where performers stand and move", "Cue = the signal to start a line, step, or sound", "Milestone = a check-point that shows how far the work has come"], "WORD BANK", "Production · blocking · cue · milestone", True)
add("WEEK 6", "The Week at a Glance", ["Session 1: plan out · roles · SAFETY · first parts", "Session 2: build and rehearse — the long making block", "Session 3: build more · Feldman self-check · milestone showing", "Every session ends with an exit check"], "3 SESSIONS", "S1 launch · S2 build · S3 check and show")
# ---- Session 1
add("SESSION 1", "Session 1: Production Launch", ["Plan sheet back out", "Roles and work areas set", "SAFETY briefing — before any tool moves", "First real parts started"], "S1 ROADMAP", "Session 1: launch — plan, roles, safety, first parts")
add("SESSION 1", "Step 1: The Plan Comes Back Out", ["Your group's Week 4 plan sheet returns to your table", "The leader (or teacher) reads the Theme aloud", "Point at your Sketches: this is what our hands will make", "No new plans today — we follow the plan we made"], "PLAN SHEET OUT", "Follow the Week 4 plan — no new plan today", True)
add("SESSION 1", "Check Your Plan: Does It Blend?", ["Count the art forms in your plan: 2 or more?", "Puppetry + music? Dance + costume + story?", "Can we see or hear your chosen tradition in it?", "If a form is missing, tell the teacher NOW — not in Week 8"], "COUNT THE FORMS", "Plan check: 2+ art forms + tradition visible")
add("SESSION 1", "Step 2: Group Roles", ["LEADER — holds the plan, speaks for the group", "MATERIALS KEEPER — checks materials, counts tools", "MAKERS — build the parts", "PERFORMERS — act, dance, sing, play", "TIMEKEEPER — watches the timeline"], "5 ROLES", "Roles: leader · keeper · makers · performers · timekeeper")
add("SESSION 1", "Every Role Matters — Reading or Not", ["Maker and performer roles need HANDS and HEART, not reading", "Materials keeper works by counting and looking", "The plan sheet is picture-led: sketches carry it", "Nobody sits out. Every member holds a real role."], "ALL HANDS IN", "No-reading roles are real roles — nobody sits out", True)
add("SESSION 1", "Step 3: Set Your Work Area", ["One table or floor space per group", "Materials box in the middle, plan sheet on top", "Tools stay INSIDE your area", "Walk — never run — between areas"], "WORK AREAS", "Area set: box in middle, plan on top, tools inside")
add("SESSION 1", "SAFETY FIRST — Before Tools Move", ["No tool is touched until the safety briefing ends", "Teacher shows each rule FIRST — demo-first", "Then the class repeats each rule aloud", "Safety is not a poster. Safety is how we work."], "SAFETY FIRST", "Safety briefing first — demo, then repeat", True)
add("SESSION 1", "Safety Rule 1: Cut Away, On a Board", ["Scissors and cutters cut AWAY from the body", "Always on a board or mat — never on a lap", "Teacher demo: watch the hands, watch the direction", "Say it with me: AWAY, ON A BOARD"], "AWAY · ON A BOARD", "Rule 1: cut away from the body, on a board")
add("SESSION 1", "Safety Rule 2: Hot Glue = Teacher Only", ["NO learner touches the hot glue gun", "Not the leader. Not the most careful maker. NO ONE.", "Part needs glue? Bring it to the TEACHER'S TABLE", "The teacher glues it. You hold nothing hot."], "GLUE = TEACHER ONLY", "Rule 2: hot glue — teacher only, no exceptions", True)
add("SESSION 1", "Safety Rule 3: Carry Closed, Points Down", ["Carry scissors CLOSED, points DOWN", "Walk. Never run with a tool in your hand", "Pass tools handle-first to your classmate", "Tools live in the group box when not in use"], "CLOSED · POINTS DOWN", "Rule 3: carry scissors closed, points down")
add("SESSION 1", "Safety Rule 4: Tools Down, Hands Up", ["When the teacher speaks: tools go DOWN", "Hands go UP, eyes on the teacher", "Sharp waste goes only in the TEACHER'S BIN", "Clean as you go — scraps in the group tray"], "TOOLS DOWN", "Rule 4: teacher speaks — tools down, hands up")
add("SESSION 1", "Chant the Rules", ["Cut away — ON A BOARD!", "Hot glue — TEACHER ONLY!", "Carry closed — POINTS DOWN!", "Teacher speaks — TOOLS DOWN!", "If you can chant it, you can do it."], "SAFETY CHANT", "Chant: away/board · glue/teacher · closed/down · tools down", True)
add("SESSION 1", "Step 4: Materials Check", ["Materials keeper: read the plan's Media and materials list", "Tick each item your group HAS, on the sheet", "Missing item? Report it to the teacher at once", "No material, no making — check first, build second"], "CHECK THE LIST", "Materials check: tick the plan list, report missing")
add("SESSION 1", "Step 5: First Parts — Making Groups", ["Open your Sketches and Drafts", "Start the FIRST real part: a puppet, a prop, a costume piece", "Small and finished beats big and broken", "Maker hands busy; keeper counts; leader ticks the sketch"], "FIRST PARTS", "Making groups: start the first part from the sketches")
add("SESSION 1", "Step 5: First Scenes — Performance Groups", ["Open your plan: which scene or steps come first?", "BLOCK it: who stands where, who moves where", "Say the cue aloud: the signal to start", "Run it once, slowly. Speed comes later."], "FIRST SCENES", "Performance groups: block scene 1, name the cue", True)
add("SESSION 1", "What If Something Is Missing?", ["Missing material? Tell the teacher — do not borrow in secret", "Part broke? That is normal in production. Note it, fix or adjust", "Behind already? Say so early — Week 6 honesty saves Week 8", "Problems named early are small problems"], "NAME IT EARLY", "Missing or broken? Tell the teacher early")
add("SESSION 1", "Exit Check — Session 1", ["1 · Say the two hard safety rules", "2 · Name YOUR role and your group's first part or scene", "Say it aloud, or write it with your partner's help", "Score 0–2 · formative only"], "EXIT CHECK S1", "Exit S1: 2 safety rules + my role and first part")
add("SESSION 1", "Session 1 Recap", ["Plan out · roles set · safety demoed and chanted", "Materials checked against the plan", "First parts and first scenes STARTED", "Next: the long building block — bring your energy"], "S1 RECAP", "S1 recap: launched — plan, roles, safety, first parts")
# ---- Session 2
add("SESSION 2", "Session 2: Build and Rehearse I", ["The long making block", "Plan sheet = your checklist", "Teacher circulates group by group", "Goal: reach today's timeline point"], "S2 ROADMAP", "Session 2: the main building and rehearsal block")
add("SESSION 2", "Today's Timeline Point", ["Every plan has a Project Timeline", "Find WEEK 6 on your timeline strip", "That point is today's target — say it aloud as a group", "Timekeeper: your job is to guard this point"], "TIMELINE POINT", "Today's target: our Week 6 timeline point", True)
add("SESSION 2", "Safety Chant — Fast Recall", ["Cut away — ON A BOARD!", "Hot glue — TEACHER ONLY!", "Carry closed — POINTS DOWN!", "Teacher speaks — TOOLS DOWN!", "Chant done? Tools may move."], "CHANT, THEN TOOLS", "Safety chant before tools move — every session")
add("SESSION 2", "How the Block Runs", ["Groups work in their own areas", "Teacher visits each group with ITS plan sheet", "Teacher asks: planned technique in use? Tradition visible?", "Midpoint: tools down, stand, stretch, reset — 1 minute"], "CIRCULATION", "Teacher checks each group against its own plan")
add("SESSION 2", "Technique: The Puppet Joint", ["A joint lets a puppet's arm or leg MOVE", "Two parts + one pin = one moving joint", "Test it gently — a joint that tears is too tight", "Joints come from your plan's Techniques and Processes"], "PUPPET JOINT", "Puppet joint: two parts + a pin = movement")
add("SESSION 2", "Technique: Stitch and Join", ["Stitch = joining cloth with needle and thread", "By rule: needle work is slow, seated, eyes on hands", "No needle? Your plan may use tying or folding instead", "Strong joins first — decoration later"], "STITCH · JOIN", "Stitch: join cloth slowly, seated, eyes on hands", True)
add("SESSION 2", "Technique: Pattern Repeat", ["A pattern repeats a shape, colour, or beat", "Repeat makes a design look planned, not random", "Count your repeats: 3 or more reads as a pattern", "Many Southeast Asian designs live on pattern repeat"], "PATTERN REPEAT", "Pattern repeat: same shape/colour/beat, 3+ times")
add("SESSION 2", "Technique: The Backdrop", ["The backdrop is the painted scene BEHIND the performers", "Big shapes first, small details last", "Paint flat on the table — never standing over a classmate", "The backdrop shows WHERE your story happens"], "BACKDROP", "Backdrop: the painted scene behind the performers")
add("SESSION 2", "Technique: Blocking That Works", ["Mark standing places with tape or chalk points", "Entrances: who comes in, from which side?", "No one's back to the audience for long", "Block it, walk it slowly, then run it"], "BLOCK · WALK · RUN", "Blocking: mark places, walk slow, then run it")
add("SESSION 2", "Technique: One Clear Cue", ["Choose ONE cue: a word, a clap pattern, a drum hit", "Everyone starts on the cue — no cue, no start", "Practice the cue three times before the scene", "A clear cue saves a performance"], "ONE CUE", "Cue: one signal — everyone starts together", True)
add("SESSION 2", "Technique: The Rhythm Pattern", ["A rhythm pattern is a beat that repeats", "Clap it: TA — TA — TA-TA — (rest)", "Your music makers keep the pattern steady", "Dancers and puppets move ON the pattern"], "RHYTHM PATTERN", "Rhythm pattern: a beat that repeats, steady")
add("SESSION 2", "Keep the Tradition Visible", ["Your work shows a custom or tradition — keep it in sight", "A design, a story part, a song, a way of moving", "If a visitor cannot see it, it is not in the work yet", "Tradition is not a label. It must be IN the parts."], "TRADITION INSIDE", "The tradition must be visible in the parts", True)
add("SESSION 2", "Keep the Blend Blended", ["Two art forms side by side is not yet blended", "Blended = the forms NEED each other in one work", "Puppet + its song. Dance + its costume story.", "Check: if we remove one form, does the work break? Then it is blended."], "FORMS NEED EACH OTHER", "Blended: remove one form and the work breaks")
add("SESSION 2", "Maker Talk: Ask the Plan", ["Stuck? Ask the plan sheet first", "What does the Sketch show? What does Techniques say?", "Still stuck? Ask the teacher on the circulation round", "Guessing wastes materials. The plan is the answer sheet."], "ASK THE PLAN", "Stuck? Check the sketch and techniques first")
add("SESSION 2", "Cooperation Is a Technique Too", ["Every member busy = a group that finishes", "Share tools by turns — keeper keeps the order", "Speak kindly; production is long and hands get tired", "A group that fights its members fights its timeline"], "WORK TOGETHER", "Cooperation: everyone busy, tools shared by turns")
add("SESSION 2", "Midpoint Reset", ["TOOLS DOWN. Stand. Shake your hands out.", "Roll your shoulders. Breathe in, breathe out.", "Look at your work from one step back", "Fresh eyes see the next step. Sit — back to work."], "RESET", "Midpoint: tools down, stand, stretch, look fresh", True)
add("SESSION 2", "Spot-Check: Show One Technique", ["Two groups show ONE technique from their plan", "Name it: joint? stitch? blocking? cue? rhythm?", "Class answers: which art forms are blended so far?", "Showing your technique teaches the whole class"], "SHOW AND NAME", "Spot-check: show one technique, name it aloud")
add("SESSION 2", "Timeline Check — Fingers Up", ["On point? Show 5 fingers", "One step behind? Show 2 fingers", "Honest fingers — no shame, only information", "Behind groups get the teacher's first visit next session"], "FINGERS UP", "Timeline check: 5 = on point · 2 = one step behind")
add("SESSION 2", "If You Are Behind: The Recovery Move", ["Tell the teacher honestly — early", "With approval, DROP one small planned detail", "Keep the main work whole and the tradition visible", "A smaller finished work beats a big broken one"], "RECOVERY MOVE", "Behind? Drop one small detail, with approval", True)
add("SESSION 2", "Exit Check — Session 2", ["1 · Name ONE technique your group used today — from your plan", "2 · Is your work on its timeline point? Answer honestly", "Say it aloud to the teacher on the way out", "Score 0–2 · formative only"], "EXIT CHECK S2", "Exit S2: one planned technique + timeline truth")
add("SESSION 2", "Session 2 Recap", ["Main parts built; first scenes run", "Techniques from the plan are in the work", "Tradition visible, forms blending", "Next: build more, then check our own work like Feldman"], "S2 RECAP", "S2 recap: built and rehearsed — techniques in use")
# ---- Session 3
add("SESSION 3", "Session 3: Build More, Then Check", ["First: keep building and rehearsing", "Then: Feldman self-check on OUR OWN work", "Name ONE fix for Week 7", "Show the milestone · store the work safely"], "S3 ROADMAP", "Session 3: build, self-check, one fix, milestone")
add("SESSION 3", "Build First — Groups Behind Go First", ["Teacher's first visits: groups that were behind", "Use your recovery move if you agreed one", "On-point groups: add the detail from your Research Notes", "Same safety rules. Same chant. Every session."], "BUILD FIRST", "S3 build: behind groups get help first", True)
add("SESSION 3", "Now We Judge Our Own Work — Fairly", ["Week 5: we judged other works with Feldman", "Today: the same fair tool turns on OUR work", "Only Steps 1 and 2 today — Description and Analysis", "No judging yet. Look first, like fair judges."], "FAIR SELF-CHECK", "Feldman on our own work: Steps 1–2 only")
add("SESSION 3", "Self-Check Step 1: Describe Your Work", ["List what your work SHOWS now: parts, colours, movements, sounds", "Only what is really there — not what you hope for", "NO value words: no beautiful, no ugly", "Point at each part as you name it"], "DESCRIBE IT", "Describe: list the real parts — no value words")
add("SESSION 3", "Self-Check Step 2: Analyze Your Work", ["How are the parts arranged? Do they work together?", "Which 2+ art forms are blended — really blended?", "Can we see or hear our chosen custom or tradition?", "What does the plan show that the work does NOT show yet?"], "ANALYZE IT", "Analyze: arrangement · blend · tradition · plan gaps", True)
add("SESSION 3", "Plan vs Work: Find the Gap", ["Lay the plan sheet beside the work", "Sketch says it — work has it? Tick it.", "Sketch says it — work lacks it? That is a GAP", "Gaps are not shame. Gaps are next week's map."], "FIND THE GAP", "Plan beside work: tick what matches, mark the gap")
add("SESSION 3", "Name ONE Fix", ["Each group names ONE fix for Week 7", "One — not five. The one that matters most.", "Use the frame: 'Next week we will fix ___ because ___.'", "Say it aloud. A partner may scribe it. Both count."], "ONE FIX", "One fix: 'We will fix ___ because ___.'", True)
add("SESSION 3", "Good Fix vs Weak Fix", ["WEAK: 'We will fix everything. It is ugly.'", "STRONG: 'We will fix the puppet's head because it falls when it moves.'", "Strong fix = one clear problem + the reason it matters", "Value words out. Real problems in."], "STRONG FIX", "Strong fix: one problem + why it matters")
add("SESSION 3", "The Milestone: Show Your Work-in-Progress", ["Each group shows its work at its own area — about 1 minute", "Hold up the parts, or show the blocked scenes in place", "Say: our work · our tradition · our ONE fix", "This showing is the week's performance task (PT)"], "MILESTONE SHOWING", "Milestone: show the work, name tradition + one fix")
add("SESSION 3", "How the Milestone Is Scored — 20 Points", ["Tradition shown in the work — 4 points", "Art forms genuinely integrated — 4 points", "Planned techniques actually used — 4 points", "Progress matches the timeline — 4 points", "Safe and cooperative work — 4 points", "Total: 20 points · judged against YOUR OWN plan"], "RUBRIC /20", "Milestone rubric: 5 × 4 = 20 points, vs own plan")
add("SESSION 3", "Watch Fairly, Classmates", ["While a group shows: eyes on the work, tools down", "Listen for the tradition and the one fix", "Kind faces — every group is mid-work, like you", "We judge work with steps, never people with feelings"], "WATCH FAIRLY", "Audience: watch with steps, listen for the fix", True)
add("SESSION 3", "Storage Routine: Step by Step", ["1 · Group number card ON the work", "2 · Small parts IN the group box", "3 · Box ON the storage shelf, number facing out", "4 · Tools returned to the teacher's table and COUNTED", "Nothing stored on the floor or under desks"], "STORE IT SAFE", "Storage: card on · parts in · box on shelf · tools counted")
add("SESSION 3", "Why Storage Matters", ["Weeks 7–8 continue this same work", "A lost part in Week 6 is a broken work in Week 8", "Labels and boxes are part of production, not chores", "Professionals store their work. So do we."], "STORE LIKE PROS", "Storage protects Weeks 7–8 — store like pros")
add("SESSION 3", "Quick Fire: Production Words", ["Hot glue belongs to…? THE TEACHER!", "Cut away, on a…? BOARD!", "Where performers stand and move? BLOCKING!", "The signal to start together? THE CUE!"], "QUICK FIRE", "Quick fire: glue · board · blocking · cue")
add("SESSION 3", "Week 6 Synthesis", ["We followed a real plan and started a real work", "We worked safely: rules demoed, chanted, kept", "We checked our own work fairly — Description, Analysis", "Every group leaves with ONE fix for Week 7"], "SYNTHESIS", "Synthesis: planned · made safely · checked fairly")
add("SESSION 3", "Exit Check — Session 3", ["1 · Say your group's ONE fix, with its because", "2 · Where is your work stored right now?", "Say it aloud, or write it with your partner's help", "Score 0–2 · formative only"], "EXIT CHECK S3", "Exit S3: our one fix + where our work is stored")
add("SESSION 3", "Next: Week 7 — Production II", ["Week 7 starts from YOUR one fix", "Then: finish the main parts and scenes", "Week 8: polish and full rehearsal", "Week 9: the showcase. Your work is on its way."], "NEXT WEEKS", "Week 7: start from the fix, finish the work")
add("SESSION 3", "You Are Producers Now", ["You can follow a plan and make real parts", "You can work with tools safely", "You can check your own work fairly and name a fix", "That is Competency 5 — producing integrative creative works"], "COMPETENCY MET", "I can produce — safely, by plan, with a fair check")
add("SESSION 3", "Salamat, Class!", ["Thank you for your energy and your careful hands", "Keep your plan sheets with your stored work", "See you in Week 7 — Production II", "Padayon! Keep going!"], "SALAMAT", "Salamat — see you in Week 7", True)
add("SESSION 1", "Demo: Watch the Teacher's Hands", ["Rule demo 1: cutting a card strip — away, on the board", "Rule demo 2: carrying scissors across the area — closed, down", "Rule demo 3: a part that needs glue walks to the teacher's table", "Your turn to copy each demo comes before tools are given out"], "WATCH · COPY · THEN TOOLS", "Demo first: watch, copy, then tools are given")
add("SESSION 1", "Tools Out — The Count", ["Keeper counts tools OUT of the box, aloud", "The count is written or tallied on the plan sheet", "Same number must come BACK at clean-up", "A missing tool stops clean-up until it is found"], "COUNT OUT · COUNT IN", "Tools counted out and in — same number")
add("SESSION 2", "Technique: The Costume Piece", ["A costume piece is ONE finished part of what a performer wears", "Fit it on the performer early — not on the last day", "Loose threads and sharp pins are fixed at once", "Costume carries the tradition: designs, colours, patterns"], "COSTUME PIECE", "Costume piece: fit early, fix pins and threads")
add("SESSION 2", "Technique: Puppet Body Basics", ["Body first, details second — head, body, then arms", "Cardboard and cloth: light materials move better", "Test the puppet's movement after every new part", "A puppet that cannot move cannot perform"], "BODY FIRST", "Puppet: body first, test movement every step", True)
add("SESSION 2", "Technique: Rehearse in Small Chunks", ["Rehearse ONE scene or 8 counts at a time", "Repeat the chunk three times before adding more", "Mistakes inside a chunk are fixed inside the chunk", "Chunks join into a full scene by Week 8"], "CHUNK BY CHUNK", "Rehearse in chunks: one scene, three times")
add("SESSION 2", "Technique: Song and Sound Makers", ["Songs and sounds are made, not wished for", "Practice the song line with the rhythm pattern under it", "Sound makers: keep instruments in the group box", "Music makers watch the cue like everyone else"], "SONG + SOUND", "Song practice rides on the rhythm pattern")
add("SESSION 2", "When a Part Breaks", ["Stop. Put tools down. Look at the break.", "Can it be joined again? Tape, tie, or re-stitch?", "Too broken? Make a smaller, stronger version", "Tell the leader — the fix goes on the plan sheet"], "STOP · LOOK · FIX", "Broken part: stop, look, fix or shrink it", True)
add("SESSION 3", "Technique Check: Say It From the Plan", ["Teacher points at a part: 'Which technique made this?'", "Answer FROM the plan's Techniques and Processes", "If the technique is not in the plan, say so honestly", "Honest answers earn the fix, not a scolding"], "NAME IT FROM THE PLAN", "Name each technique from the plan, honestly")
add("SESSION 3", "Peer Visit: Borrow One Good Idea", ["Pairs visit ONE other group's area for 2 minutes", "Look only — hands behind backs, no touching", "Bring back ONE good idea your group can use", "Ideas may travel. Parts and credit may not."], "LOOK · BORROW IDEAS", "Peer visit: look only, bring back one idea")
add("SESSION 3", "Clean-Up Is Part of Production", ["Last tools counted IN by the keeper", "Scraps in the tray, sharp waste in the teacher's bin", "Floor of your area clean before storage", "A clean area today is a fast start next session"], "CLEAN-UP", "Clean-up: count in, bin right, floor clean", True)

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
    textbox(sl, 0.5, 0.25, 9.5, 0.5, f"{sess} · MAPEH 7 · WEEK 6", 24, GOLD, True)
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
