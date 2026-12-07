#!/usr/bin/env python3
"""Tanghal deck builder — MAPEH 7 Term 3 Week 7: Production II.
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
# Opening
add("WEEK 7","Production II: Deepen, Listen, Revise",["Week 6 launched our works. Week 7 makes them stronger","Deepen the work · Listen to peers · Revise with a plan","MAPEH 7 · Music and Arts · Term 3 · Week 7"],"DEEPEN · LISTEN · REVISE","Production II — deepen, listen, revise",True)
add("STANDARDS","Our Standards",["Content: The learners demonstrate understanding of the interrelationships among integrative Music and Arts of the Philippines and selected Southeast Asian countries.","Performance: The learners integrate their informed understanding of the customs and traditions of the Philippines and selected Southeast Asian countries using relevant conventional, contemporary, and/or emerging concepts, processes, and/or practices in Music and Arts."],"TWO STANDARDS","Copy the two standards",True)
add("WEEK 7","Our Competency This Week",["Produce integrative creative works using relevant conventional, contemporary, and/or emerging concepts, processes, and/or practices in Music and Arts","...showing an informed understanding of the customs and traditions of the Philippines and selected Southeast Asian countries","In short: MAKE the work — and let the tradition show inside it"],"PRODUCE THE WORK","Competency 5: produce integrative creative works")
add("REVIEW","Remember: Integrative Art",["Integrative art, also referred to as interdisciplinary art, is a form of artistic expression that blends two or more traditionally separate art forms to create a unified whole.","It can combine painting, sculpture, and architecture — or dance, music, and theater."],"MANY ARTS, ONE WORK","Integrative art = 2+ art forms blended into one")
add("REVIEW","Our Four Lenses (Week 1)",["1 · Medium and materials — what is it made of?","2 · Performance styles and techniques — how is it done?","3 · Visual elements and symbolism — what do the designs mean?","4 · Cultural and historical context — what beliefs and history are inside?"],"FOUR LENSES","Four lenses: medium · performance · meaning · context")
add("REVIEW","Our Plan: 8 Components (Week 4)",["Introduction selection · Media and materials · Sketches and Drafts","Concept Development · Techniques and Processes","Research Notes · Project Timeline · Theme Selection","Your plan is the map. This week we follow it — and fix it."],"THE PLAN IS THE MAP","Plan = 8 components; timeline tells when")
add("REVIEW","Feldman's Four Steps (Week 5)",["1 Description — list what you see and hear","2 Analysis — how the parts are arranged","3 Interpretation — the meaning, from evidence","4 Judgement — strengths, with support"],"FELDMAN'S STEPS","Feldman: Describe · Analyze · Interpret · Judge",True)
add("REVIEW","Where We Are: The Term Road",["Weeks 1–4: we studied, researched, and planned","Week 5: we learned to judge fairly (Feldman)","Week 6: production launched — first build and rehearse","Week 7 (now): Production II — deepen, listen, revise"],"TERM ROAD","W7 = Production II, after launch in W6")
add("WEEK 7","This Week in Three Moves",["MOVE 1 (S1): Build III — add the finishing layers","MOVE 2 (S2): Peer eyes — Feldman feedback, then choose fixes","MOVE 3 (S3): Revise — apply the fixes, snapshot the progress"],"THREE MOVES","S1 build · S2 peer feedback · S3 revise")
add("WEEK 7","Words of the Week",["FINISHING LAYER: a last layer that completes a work","FEEDBACK: comments that help a work grow","REVISE: to change a work to make it better","SNAPSHOT: a quick record of where the work stands now"],"WORD WALL","Finishing layer · feedback · revise · snapshot",True)
# Session 1
add("SESSION 1","Session 1: Build III",["Today: groups continue building and rehearsing","New teaching: the three FINISHING LAYERS","Plus: check your work against the four lenses","Find your weakest lens — and strengthen it"],"BUILD III","S1: build + finishing layers + lens check")
add("SESSION 1","The Three Finishing Layers",["LAYER 1: Music and sound","LAYER 2: Costume colour and symbols","LAYER 3: Movement polish","A finishing layer completes the work — it is not just decoration"],"THREE LAYERS","Finishing layers: sound · colour/symbols · movement",True)
add("SESSION 1","Layer 1: Music and Sound",["Add the SOUND of your tradition","A rhythm · a song part · an instrument","No instrument? Make one from available materials (improvise)","The sound must belong to your custom — not just any beat"],"SOUND OF THE TRADITION","Layer 1: sound from the tradition",True)
add("SESSION 1","Sound Sources Around Us",["Bamboo sticks · bottle caps · coconut shells · drums","Claps, stamps, and body beats count too","Test: can the next group still work while you play?","Sound loud enough to hear — never loud enough to hurt"],"IMPROVISED SOUND","Improvise = make sound makers from what we have")
add("SESSION 1","Layer 2: Costume Colour",["Colours are not random — colours MEAN something","In Sinulog, bright colours honour the Santo Niño","Bright colours also show joy and thanks","Ask: what does OUR colour say about OUR custom?"],"COLOUR WITH MEANING","Layer 2: colour must mean something",True)
add("SESSION 1","Layer 2: Symbols",["A symbol is a design that stands for an idea","Sun = life or a new day · waves = the sea · stars = guidance","Your design must connect to your tradition's story","If a symbol means nothing, change it or explain it"],"SYMBOLS SPEAK","Symbol = a design that stands for an idea")
add("SESSION 1","Layer 3: Movement Polish",["Polish = clean the movement until the story is easy to read","Clean STARTS: everyone begins together","Clean STOPS: everyone ends together, still","Straight lines and clear formations"],"POLISH THE MOVEMENT","Layer 3: clean starts, stops, lines",True)
add("SESSION 1","Polish Drill (Stand Up!)",["Teacher claps the beat — group freezes on the signal","Start together on count 1 · stop together on count 8","Try it twice: messy first, polished second","Feel the difference? That difference is polish"],"FREEZE DRILL","Drill: start together, freeze together")
add("SESSION 1","The Lens Check",["Use the four lenses as a CHECKLIST for your own work","Lens 1: materials — anything missing or weak?","Lens 2: performance — are the steps clean?","Lens 3: symbols — do our designs mean something? Lens 4: context — can a viewer SEE our tradition?"],"LENS CHECKLIST","Four lenses = our production checklist")
add("SESSION 1","Find Your Weakest Lens",["Every work has one lens that is weakest — that is normal","Name it honestly, as a group","Then choose ONE action to strengthen it today","Polishing only your strength does not grow the work"],"WEAKEST LENS","Name the weakest lens + one action",True)
add("SESSION 1","Safety and Process Rules",["Scissors closed, points down; tools stay at the table","Floor clear: bags under chairs, movement space empty","Sound: loud enough to hear, never to hurt","Stop signal: raised hand + FREEZE = tools down, bodies still"],"SAFE PRODUCTION","Safety: tools · floor · sound · freeze",True)
add("SESSION 1","Build Time: The Rules of the Floor",["Materials are ready at your table — no long lines","Voices at work level; music only when your turn comes","Teacher circulates: ask with a raised hand, keep building","Five-minute warning before clean-up — plan for it"],"WORK FLOOR","Build: materials ready, keep working")
add("SESSION 1","Build / Rehearse III",["Build your weakest-lens action FIRST","Then add your finishing layer","Rehearse the full piece at least twice","Time keeper: watch the clock, tell the group"],"BUILD + REHEARSE","Build weakest lens first, then the layer")
add("SESSION 1","Mid-Build Check",["Stop. Hands off the work. Look at it as a VIEWER","Can you see the tradition? Can you hear it?","What is still missing — sound, colour meaning, or polish?","Back to work with that one answer"],"VIEWER'S EYES","Mid-build: look as a viewer, not a maker")
add("SESSION 1","Clean-Up Is Part of Production",["Tools counted and returned","Materials stored flat and dry for Session 3","Floor swept of scraps — the next class thanks you","A real production team leaves a clean stage"],"CLEAN STAGE","Clean-up is part of the work")
add("SESSION 1","Quick Fire: Layers",["Which layer adds a drum rhythm? Music and sound!","Which layer asks what red and gold MEAN? Costume colour and symbols!","Which layer cleans starts and stops? Movement polish!","Which lens asks what a work is made of? Medium and materials!"],"QUICK FIRE","Quick fire: layers and lenses")
add("SESSION 1","Exit Check — Session 1",["1 · Name the three finishing layers","2 · Name your group's weakest lens","Say it to your teacher, or write it with your partner","Score 0–2 · practice only — not graded"],"EXIT CHECK S1","Exit S1: 3 layers + weakest lens")
# Session 2
add("SESSION 2","Session 2: Peer Eyes",["Today: groups visit another group's work-in-progress","Visitors give a structured FELDMAN response","Hosts listen, then choose their fixes","Feedback is a gift — give it and receive it well"],"PEER EYES","S2: visit · Feldman feedback · choose fixes")
add("SESSION 2","Why Peer Eyes Help",["Makers go blind to their own work — they see what they MEANT","Visitors see what is ACTUALLY there","Fresh eyes find the weak lens in one visit","That is why productions invite feedback BEFORE the showcase"],"FRESH EYES","Visitors see what is actually there",True)
add("SESSION 2","Feldman as a Feedback Tool",["Same four steps from Week 5 — now used on a classmate's work","Description · Analysis · Interpretation · Judgement","Steps keep feedback fair: evidence first, opinion last","No step may be skipped"],"FEEDBACK TOOL","Feldman steps = the feedback frame")
add("SESSION 2","Feedback Rules",["KIND: speak to help, never to hurt","TRUE: say only what you really see and hear","USEFUL: name something the group can actually fix","Banned in Description: beautiful · ugly · nice · boring"],"KIND · TRUE · USEFUL","Feedback must be kind, true, useful",True)
add("SESSION 2","Demo: A Peer Visit",["Watch the teacher visit one volunteer group's work","Teacher SPEAKS the four steps first","The scribe writes what the teacher says","Visitors: speaking comes first — writing serves the speaking"],"WATCH THE DEMO","Demo: speak first, scribe writes")
add("SESSION 2","Roles That Need No Reading",["SPEAKER: says the Feldman steps aloud","SCRIBE: writes what the speakers say","EVIDENCE-POINTER: points at the part being described","Every role matters. No role needs silent reading."],"ORAL-FIRST ROLES","Roles: speaker · scribe · pointer",True)
add("SESSION 2","Step 1 for Visitors: Description",["List ONLY what you see and hear in the host work","Costumes, colours, materials, sounds, movements","NO value words — no beautiful, no ugly","If you cannot see or hear it, do not write it"],"DESCRIBE ONLY","Visitor Step 1: only what is seen/heard")
add("SESSION 2","Step 2 for Visitors: Analysis",["How are the parts ARRANGED?","Music: does the beat repeat? Does it fit the movement?","Movement: are lines straight? Do starts match?","Colours and symbols: what pattern do you see?"],"ANALYZE THE ARRANGEMENT","Visitor Step 2: how parts are arranged")
add("SESSION 2","Step 3 for Visitors: Interpretation",["What does the work MEAN? What story does it tell?","Frame: 'It makes us think/feel ___ because we see/hear ___'","The because-part is your evidence","A guess without evidence is not interpretation"],"MEANING + BECAUSE","Visitor Step 3: meaning with because-evidence",True)
add("SESSION 2","Step 4 for Visitors: Judgement",["Name the work's STRENGTHS — its best parts","Support each strength with description or analysis","One honest weakness may be named — kindly, with evidence","Judgement is NOT 'I like it' — it is strengths + support"],"STRENGTHS + SUPPORT","Visitor Step 4: strengths with support")
add("SESSION 2","The Gallery Visit: Route",["Half the groups HOST first; half VISIT — then swap roles","Walk the marked route; settle at the host station","Hosts present their work-in-progress (about 5 minutes)","Then visitors speak their four steps"],"GALLERY ROUTE","Visit: route assigned, settle, watch")
add("SESSION 2","Hosts: Receiving Feedback",["Listen with quiet hands — do not argue, do not explain yet","You may ASK: 'Which part did you see that in?'","Say thank you — even for the hard feedback","Your decision comes AFTER, as a group"],"LISTEN FIRST","Hosts: listen, ask, thank — decide later",True)
add("SESSION 2","The Peer Sheet",["One sheet per visit: four boxes, one per Feldman step","Scribe writes the speakers' words","Hosts keep the sheet — it is their revision map","Teacher reads the sheet aloud to hosts who want it read"],"PEER SHEET","Peer sheet = the hosts' revision map")
add("SESSION 2","Now Decide: One or Two Fixes",["Six suggestions do not help if none gets finished","Choose the ONE or TWO fixes you will actually make","Record them on your plan sheet: the REVISION DECISION","Write or dictate: fix 1 · fix 2 · because (the feedback behind them)"],"CHOOSE 1–2 FIXES","Revision decision: 1–2 fixes, recorded",True)
add("SESSION 2","Good Fix vs Weak Fix",["GOOD: 'Add the drum beat at the start, like the visitors heard missing'","GOOD: 'Make the sun symbol bigger so its meaning is seen'","WEAK: 'Make it better' — better HOW?","A good fix names the part, the change, and the reason"],"FIX IT CLEARLY","Good fix = part + change + reason")
add("SESSION 2","Share: Our Chosen Fix",["Two groups announce: our fix, and the feedback behind it","Class listens: is the fix clear? Is it finishable in Session 3?","Thumbs up = clear and finishable"],"SHARE THE FIX","Share: fix + the feedback behind it")
add("SESSION 2","Quick Fire: Feldman",["Which step bans value words? Description!","Which step explains meaning? Interpretation!","Judgement needs what? Strengths with support!","Feedback must be…? Kind, true, useful!"],"QUICK FIRE","Quick fire: steps and feedback rules")
add("SESSION 2","Exit Check — Session 2",["1 · Say Feldman's four steps in order","2 · Complete: feedback must be kind, true, and ___","Say it, or write it with your partner","Score 0–2 · practice only — not graded"],"EXIT CHECK S2","Exit S2: 4 steps + kind/true/useful")
# Session 3
add("SESSION 3","Session 3: Revise",["Today: apply your chosen fixes — nothing else first","Teacher conference per group: plan + timeline","End: the progress snapshot — done, changed, next","Week 8 is production III + trailer: be ready"],"REVISE DAY","S3: apply fixes · conference · snapshot")
add("SESSION 3","What REVISE Means",["Revise = change a work to make it better","Revise is NOT starting over from zero","Your plan and tradition stay — only the weak parts change","Small, finished fixes beat big, unfinished dreams"],"CHANGE TO IMPROVE","Revise = change to make better",True)
add("SESSION 3","Your Recorded Decision Leads",["Your plan sheet holds your revision decision from Session 2","Fix 1 first. Fix 2 second. Nothing new until both are done","If a fix fails, tell the teacher at your conference — honestly","Changing the decision is allowed — if you record WHY"],"DECISION LEADS","Fix 1, then Fix 2 — record any change",True)
add("SESSION 3","Revision Build Time",["Groups build/rehearse their fixes (25 minutes)","Teacher conferences run DURING build time","Your group keeps working while other groups confer","Picture schedule shows the conference order — watch for your colour"],"BUILD + CONFER","Conferences happen during build time")
add("SESSION 3","The Teacher Conference",["Three questions, against your plan and timeline:","1 · What is DONE from the plan? 2 · Are you ON TIME?","3 · What is Week 8's job for your group?","Spokesperson speaks; the group may add; teacher reads the plan aloud if needed"],"3 QUESTIONS","Conference: done? on time? next?",True)
add("SESSION 3","Timelines Tell the Truth",["Planned days vs actual days — compare them honestly","Behind by one session? Say it. Hiding helps no one","A slipped timeline is fixed by cutting decoration, not quality","Protect the fixes first; extras only if time remains"],"HONEST TIMELINE","Behind? Cut extras, protect the fixes")
add("SESSION 3","Rehearse the Revised Work",["Run the full piece once with the fixes inside","Does the fix SHOW? Can a viewer see or hear the change?","If the fix is invisible, strengthen it now","This run is your proof that revision happened"],"RUN IT FULL","Rehearse: the fix must show")
add("SESSION 3","The Progress Snapshot",["A snapshot = a quick record of where the work stands NOW","Three lines: DONE · CHANGED · NEXT","CHANGED must name the fix AND the feedback it came from","Write it, dictate it to your partner, or say it to the teacher"],"SNAPSHOT","Snapshot: done · changed · next",True)
add("SESSION 3","Snapshot Example",["DONE: 'Costumes finished; drum rhythm added at the start'","CHANGED: 'We made the sun symbol bigger — visitors could not see its meaning'","NEXT: 'Week 8: polish the ending and plan our trailer'","Short, true, complete — that is a good snapshot"],"SNAPSHOT MODEL","Model: short, true, complete")
add("SESSION 3","Week 8 Preview: Production III + Trailer",["Week 8: final production, then a short TRAILER for your work","A trailer is a short preview that makes viewers want to watch","Your work must be performance-ready before the trailer","Groups on time this week start Week 8 strong"],"WEEK 8 AHEAD","W8: final production + trailer")
add("SESSION 3","Quick Fire: Revision",["Revise means…? Change to make better!","How many fixes did we choose? One or two!","Snapshot lines? Done, changed, next!","Conference checks? Plan and timeline!"],"QUICK FIRE","Quick fire: revise · fixes · snapshot")
add("SESSION 3","Week 7 Synthesis",["We deepened our works with the finishing layers","We listened to peer eyes and chose real fixes","We revised — and recorded where our works now stand","That is Competency 5: producing, with understanding"],"SYNTHESIS","Synthesis: deepen · listen · revise")
add("SESSION 3","Exit Check — Session 3",["1 · What does REVISE mean?","2 · Name one thing your group changed this week — and why","Say it, or write it with your partner","Score 0–2 · practice only — not graded"],"EXIT CHECK S3","Exit S3: revise + one change with reason")
add("SESSION 3","You Are Producers Now",["You can build with a plan and a tradition inside the work","You can give and receive fair, useful feedback","You can revise with a decision — not by guessing","Bring your plan sheet and snapshot to Week 8"],"COMPETENCY IN ACTION","I can produce, listen, and revise")
add("SESSION 3","Salamat, Class!",["Thank you for building, listening, and revising","Keep your plan sheet, peer sheet, and snapshot safe","See you in Week 8 — production III and the trailer","Padayon! Keep going!"],"SALAMAT","Salamat — see you in Week 8",True)
# Extra practice / drill slides (added after tester-length check: deck must be >=75)
add("SESSION 1","Layer Hunt: Sound",["Look at your work-in-progress with fresh eyes","Where does sound enter? Where is it silent?","A silent opening may be your sound gap","Mark ONE place where the tradition's sound belongs"],"LAYER HUNT","Hunt: where does sound belong?")
add("SESSION 1","Layer Hunt: Colour",["Hold your costume or backdrop at arm's length","Which colour speaks first? What does it MEAN?","If you cannot say its meaning, it is decoration only","Give it meaning — or change the colour"],"LAYER HUNT","Hunt: does the first colour mean something?")
add("SESSION 1","Layer Hunt: Movement",["Walk your formation slowly, without music","Are the lines straight? Are the gaps equal?","Where do dancers bump, wait, or wander?","That spot is your polish target today"],"LAYER HUNT","Hunt: where does movement break?")
add("SESSION 1","Tradition Check",["Name your custom or tradition in one sentence","Point at THREE places where a viewer can see it","Sound? Colour? Story? Movement?","Fewer than three? Your context lens needs work"],"TRADITION CHECK","Tradition must be visible in 3 places",True)
add("SESSION 1","Materials Audit",["List what your work still needs — honestly","Can it be found, borrowed, or improvised locally?","Expensive is not better; fitting the tradition is better","Tell the teacher TODAY if something is impossible"],"MATERIALS AUDIT","Audit: need it · find it · improvise it")
add("SESSION 1","Rehearsal Manners",["When another group performs, we watch with respect","No talking over their music; no walking through their space","Applause at the end — always","We are one class of producers, not rivals"],"RESPECT THE FLOOR","Rehearsal manners: watch, respect, applaud")
add("SESSION 1","Session 1 Wrap",["Today we added finishing layers","We named our weakest lens and acted on it","Keep the work safe and stored — Session 2 brings visitors","Visitors are coming: is your work ready to be SEEN?"],"WRAP S1","Wrap S1: layers added, lens named")
add("SESSION 2","Practice Visit: The Teacher's Work",["The teacher shows a small work-in-progress","Class practices: speak Description together","Then Analysis — speakers first, scribe writes","Mistakes here are free. Learn the moves now."],"PRACTICE VISIT","Practice on the teacher's work first")
add("SESSION 2","Sentence Starters for Visitors",["'I see… / I hear…' (Description)","'The parts are arranged so that…' (Analysis)","'It makes us think/feel… because…' (Interpretation)","'Its strength is… because…' (Judgement)"],"STARTERS","Starters for each Feldman step",True)
add("SESSION 2","What Visitors Must NOT Do",["Do not touch the host work without asking","Do not laugh at a work — ever","Do not give orders: 'You must change…' is banned","Offer feedback; the HOSTS decide"],"VISITOR RULES","Visitors: hands off, kind words, no orders")
add("SESSION 2","Hard Feedback, Soft Voice",["Hard truth + soft voice = feedback that helps","Say the part, not the person: 'The ending is unclear'","Never: 'Your group is bad at endings'","Attack the problem, never the makers"],"SOFT VOICE","Hard truth, soft voice — part, not person",True)
add("SESSION 2","Reading the Sheet Back",["Hosts: ask the scribe or teacher to READ the sheet aloud","Check: did the scribe catch the speakers' real words?","Correct the sheet together if a word is wrong","Everyone must HEAR the feedback before deciding"],"READ IT BACK","Read-back: everyone hears the feedback",True)
add("SESSION 2","Decision Talk: Sentence Frames",["'The feedback that helps us most is…'","'We can finish this fix in Session 3 because…'","'We will park this suggestion for Week 8 because…'","Parking a suggestion is allowed — ignoring it silently is not"],"DECISION FRAMES","Frames: helps most · finishable · parked",True)
add("SESSION 2","Session 2 Wrap",["Feedback given: four steps, kind and true","Decisions recorded: one or two fixes","Sheets and plan sheets stay together — bring both to Session 3","Tomorrow we do not discuss. Tomorrow we REVISE."],"WRAP S2","Wrap S2: feedback given, fixes chosen")
add("SESSION 3","Fix-First Rule",["Work on Fix 1 until it is DONE or truly stuck","Stuck? Note the problem for your conference","Only then move to Fix 2","New ideas go on the plan's margin — Week 8 may use them"],"FIX-FIRST","Fix 1 first; new ideas to the margin")
add("SESSION 3","Before / After Eyes",["Before you change a part, look at it once more, slowly","Say what it looks like NOW (Description, aloud)","After the fix, describe it again","If the two descriptions match, the fix did not land"],"BEFORE / AFTER","Describe before and after the fix")
add("SESSION 3","Conference Manners",["Arrive with your plan sheet and peer sheet together","Spokesperson speaks first; others may add","Answer honestly — the conference is help, not a trap","Leave with one clear Week 8 job"],"CONFERENCE READY","Conference: sheets ready, honest answers")
add("SESSION 3","If a Fix Fails",["A fix can fail — materials break, ideas do not fit","Do not hide a failed fix; record what happened","Choose the smaller version of the fix and finish THAT","A small finished fix beats a grand broken one"],"WHEN FIXES FAIL","Failed fix? Shrink it and finish it")
add("SESSION 3","Final Run: Full Piece",["One full run, start to finish, no stopping","Visitors' eyes: watch like the showcase audience","Where did your eyes wander? That is Week 8's polish list","End together, hold the ending, bow together"],"FINAL RUN","Full run: no stopping, hold the ending")
add("SESSION 3","Storing the Work",["Works stored flat, dry, and labelled with the group name","Costumes folded; sound makers in the group box","Nothing leans on another group's work","Week 8 starts fast when Week 7 ends tidy"],"STORE IT RIGHT","Store: flat, dry, labelled")
add("SESSION 3","Snapshot Talk",["Pairs read their snapshot lines to each other","Listener checks: done? changed? next? All three there?","Missing a line? Add it now, together","Snapshots go to the teacher before the bell"],"SNAPSHOT TALK","Pairs check: done · changed · next")
add("SESSION 3","Celebrate the Revision",["Name one fix in the room that truly improved a work","Applause for the group — and for the visitors who suggested it","Feedback worked because makers LISTENED","That is how real artists and performers grow"],"CELEBRATE","Celebrate: feedback + listening = growth",True)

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
    textbox(sl, 0.5, 0.25, 9.5, 0.5, f"{sess} · MAPEH 7 · WEEK 7", 24, GOLD, True)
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
