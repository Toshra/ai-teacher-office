#!/usr/bin/env python3
"""Tanghal deck builder — MAPEH 7 Term 3 Week 3. All text runs >=24pt.
Notes on EVERY slide: SAY / ASK / POINT AT + WRITE THIS + NON-READER ROUTE;
BISAYA BRIDGE lines where flagged."""
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

NAVY = RGBColor(0x14, 0x2B, 0x4D); BG = RGBColor(0x10, 0x20, 0x36)
TEAL = RGBColor(0x0E, 0x7C, 0x86); GOLD = RGBColor(0xF2, 0xB8, 0x05)
WHITE = RGBColor(0xFF, 0xFF, 0xFF); LIGHT = RGBColor(0xDC, 0xE6, 0xF0)
RED = RGBColor(0xC0, 0x39, 0x2B)

prs = Presentation()
prs.slide_width = Inches(13.333); prs.slide_height = Inches(7.5)
BLANK = prs.slide_layouts[6]

# (session, title, bullets, visual_label, write_this, bridge?)
S = []
def add(sess, title, bullets, vis, wt, bridge=False): S.append((sess, title, bullets, vis, wt, bridge))

add("WEEK 3", "Old Roots, New Art", ["How tradition lives inside today's arts", "MAPEH 7 · Music and Arts · Term 3 · Week 3", "Philippines and Southeast Asia"], "ROOT → NEW ART", "Old Roots, New Art — Week 3", True)
add("STANDARDS", "Our Standards", ["Content: The learners demonstrate understanding of the interrelationships among integrative Music and Arts of the Philippines and selected Southeast Asian countries.", "Performance: The learners integrate their informed understanding of the customs and traditions of the Philippines and selected Southeast Asian countries using relevant conventional, contemporary, and/or emerging concepts, processes, and/or practices in Music and Arts."], "TWO STANDARDS", "Copy the two standards", True)
add("WEEK 3", "Our Competency This Week", ["Discuss the influence of traditional concepts, principles, beliefs, traditions, and/or ideas on contemporary performing and visual art forms.", "In short: find the OLD ROOT inside the NEW ART"], "ROOT → CHANGE", "Competency 2: discuss the influence of tradition on today's arts")
add("REVIEW", "Remember: Integrative Art", ["Integrative art, also referred to as interdisciplinary art, is a form of artistic expression that blends two or more traditionally separate art forms to create a unified whole.", "It can combine painting, sculpture, and architecture — or dance, music, and theater."], "MANY ARTS, ONE WORK", "Integrative art = two or more art forms blended into one whole")
add("TOOLS", "Our Four Lenses", ["1 · Medium and materials — what is it made of?", "2 · Performance styles and techniques — how is it done?", "3 · Visual elements and symbolism — what do the designs mean?", "4 · Cultural and historical context — what beliefs and history are inside?"], "FOUR LENSES", "The four lenses: medium · performance · visual meaning · cultural context")
add("TOOLS", "This Week's Move: Root → Change", ["ROOT: the traditional concept, belief, or tradition inside a work", "CHANGE: what today's artists added or changed", "EVIDENCE: one lesson fact that proves the link"], "ROOT → CHANGE → EVIDENCE", "Root → Change → Evidence", True)
add("WORDS", "Words to Own This Week", ["Contemporary = of today, happening now", "Fusion = mixing traditional music with modern styles", "Sampling = using a recorded piece of old music in a new track", "Improvisation = inventing music on the spot"], "WORD BANK", "Contemporary = of today · Fusion = old + new mixed", True)
# ---- S1
add("SESSION 1", "Session 1: Tradition in Today's Performing Arts", ["Music fusion: old instruments, new beats", "New dance and theater with old roots", "Khmeropedies II · Rak of Aegis · Sinulog today"], "S1 ROADMAP", "Session 1: tradition in today's performing arts")
add("SESSION 1", "Hook: An Old Sound, a New Beat", ["Listen: a pattern of gongs — an old sound", "Now the same pattern with drums and keyboard", "The old sound did not disappear. It joined the new beat."], "OLD + NEW = FUSION", "In fusion, the old sound stays", True)
add("SESSION 1", "What Is Music Fusion?", ["Fusion mixes traditional music with modern styles", "Modern styles: pop, EDM, jazz", "The traditional instruments are KEPT in the mix", "Hybridization is another word for this mixing"], "FUSION MIX", "Fusion = traditional + modern, old instruments kept")
add("SESSION 1", "Hybridization: Old + New = New Sound", ["Hybri-dization (hi-brid-eye-ZAY-shun): mixing two kinds", "Old melody + new rhythm can make a new sound", "The root stays alive inside the new music"], "OLD + NEW", "Hybridization = mixing old and new")
add("SESSION 1", "Instruments That Stay in the Mix", ["Philippines: kulintang, gandingan, agung", "Indonesia: gamelan", "Laos and Thailand: khene", "These old instruments play inside today's music"], "INSTRUMENT MAP", "PH: kulintang, gandingan, agung · ID: gamelan · LA/TH: khene")
add("SESSION 1", "Kulintang — Philippines", ["A row of small gongs on a rack", "Played with two sticks", "From the peoples of Mindanao and Sulu", "Today: heard in fusion bands and modern recordings"], "KULINTANG: GONG ROW", "Kulintang — small gongs, Philippines")
add("SESSION 1", "Gandingan and Agung — Philippines", ["Gandingan: four big hanging gongs", "Agung: a large, deep gong", "They carry messages and rhythm in tradition", "Fusion bands keep their deep sound today"], "BIG GONGS", "Gandingan = four gongs · Agung = one big deep gong")
add("SESSION 1", "Gamelan — Indonesia", ["An orchestra of gongs and metal bars", "Plays for wayang and dance in tradition", "Today: gamelan sounds mix with pop and jazz"], "GAMELAN ORCHESTRA", "Gamelan — orchestra of gongs, Indonesia")
add("SESSION 1", "Khene — Laos and Thailand", ["A mouth organ made of bamboo pipes", "The player breathes in and out to play", "Today: khene plays inside pop and fusion songs"], "KHENE: BAMBOO PIPES", "Khene — bamboo mouth organ, Laos and Thailand")
add("SESSION 1", "Move and Match!", ["Stand with your instrument card", "Find your country card partner", "Kulintang, gandingan, agung → Philippines", "Gamelan → Indonesia · Khene → Laos/Thailand"], "MATCH GAME", "Match: instrument → country", True)
add("SESSION 1", "Sampling and Remixing", ["Sampling: take a recorded piece of a traditional song or chant", "Remixing: build a new track around it", "The old voice is really there — inside the new song"], "OLD VOICE, NEW TRACK", "Sampling = recorded old music inside a new track")
add("SESSION 1", "Improvisation", ["Improvisation: inventing music on the spot", "No paper, no plan — the music is born while playing", "Many indigenous (native) traditions improvise this way", "Fusion musicians still improvise today"], "MUSIC ON THE SPOT", "Improvisation = music invented on the spot")
add("SESSION 1", "Check Point: Fusion", ["Which instruments are KEPT in fusion? Name two", "What is sampling?", "What is improvisation?", "Answers may be oral — tell your partner"], "CHECK POINT", "Fusion keeps old instruments · sampling · improvisation", True)
add("SESSION 1", "A Bridge Artist: Heri Dono", ["From Yogyakarta, Indonesia", "His art grows from wayang — shadow puppetry", "Tomorrow (Session 2) we study his paintings", "Today, remember: old root, new art"], "WAYANG → TODAY", "Heri Dono — wayang root, Indonesia")
add("SESSION 1", "Khmeropedies II — Cambodia", ["Amrita Performing Arts, June 2010", "Choreographer (the person who creates the dance): Emmanuèle Phuon", "Contemporary dance rebuilt from classical Khmer forms", "Made after the Khmer Rouge period, when the old arts nearly died"], "OLD DANCE, NEW DANCE", "Khmeropedies II — Cambodia, 2010, Phuon", True)
add("SESSION 1", "A Dialogue of Generations", ["A master teacher holds the classical forms", "Young dancers learn them — then rebuild them", "The new dance speaks with the old dance", "That speaking-together is called a dialogue"], "TEACHER ↔ YOUNG DANCERS", "Khmeropedies II = dialogue: master teacher + young dancers")
add("SESSION 1", "Rak of Aegis — Philippines", ["PETA, 2014 — a contemporary musical", "A neighborhood story in a flooded street", "Told through the songs of the band Aegis", "The people help each other to survive"], "NEIGHBORHOOD MUSICAL", "Rak of Aegis — PETA, 2014, Aegis songs")
add("SESSION 1", "The Root Inside Rak of Aegis", ["Bayanihan: the community helps together", "No one is left behind in the flood", "An old Filipino value — inside a new musical", "Root: bayanihan · Change: a rock musical stage"], "BAYANIHAN ROOT", "Rak of Aegis root = bayanihan", True)
add("SESSION 1", "Sinulog Today", ["Cebu honors the Santo Niño", "Street-dancing competitions every year", "Groups create NEW choreography", "But the root step and the devotion stay"], "NEW STEPS, OLD ROOT", "Sinulog today = new choreography, old root")
add("SESSION 1", "Try the Sulog Step", ["Two steps forward, one step back", "Sulog means the flow of the river current", "Dancers hold the Santo Niño with care", "Stand — let us try it together, slowly"], "SULOG STEP", "Sulog step: two forward, one back", True)
add("SESSION 1", "Session 1: Root → Change Table", ["Fusion music → root: traditional instruments → change: pop/EDM/jazz mix", "Khmeropedies II → root: classical Khmer dance → change: new contemporary dance", "Rak of Aegis → root: bayanihan → change: rock musical", "Sinulog → root: sulog step + devotion → change: new choreography"], "S1 TABLE", "Copy the S1 root → change table")
add("SESSION 1", "Exit Check — Session 1", ["1 · Name one traditional instrument kept in fusion music", "2 · Name the traditional root of ONE work from today", "Write it, or say it to your teacher", "Score 0–2 · formative only"], "EXIT CHECK S1", "Exit check S1: instrument + one root")
add("SESSION 1", "Fusion Around Southeast Asia", ["Thailand: khene sounds inside pop songs", "Indonesia: gamelan meeting jazz", "Philippines: kulintang with modern bands", "Different countries, same move: keep the root, add the new"], "FUSION MAP", "Fusion lives across Southeast Asia")
add("SESSION 1", "Session 1 Recap", ["Fusion keeps the old instruments in the mix", "Sampling, remixing, improvisation keep old music alive", "New dance and theater carry old roots", "Next: tradition in today's VISUAL arts"], "S1 RECAP", "S1 recap: old roots inside new performing arts")
# ---- S2
add("SESSION 2", "Session 2: Tradition in Today's Visual Arts", ["Heri Dono: wayang figures meet robots", "Ramakien: an old epic becomes 3D animation", "Ikat: an old weaving still worn today"], "S2 ROADMAP", "Session 2: tradition in today's visual arts")
add("SESSION 2", "Hook: Spot the Puppet", ["Card A: a flat leather figure with long arms", "Card B: the same figure — with a robot head and a TV", "Same family. One is old, one is new. Who made the new one?"], "SPOT THE PUPPET", "Same figure family: old wayang, new art", True)
add("SESSION 2", "Who Is Heri Dono?", ["A contemporary artist from Yogyakarta, Indonesia", "Contemporary = an artist of today", "First Indonesian to break into the international art scene", "That happened in the early 1990s"], "HERI DONO", "Heri Dono — Yogyakarta, Indonesia, contemporary artist")
add("SESSION 2", "His Root: Wayang", ["Wayang = Javanese shadow puppetry", "Flat figures move behind a lit screen", "Their stories teach about good and evil, kings and clowns", "Dono grew up with these figures — they live in his art"], "WAYANG ROOT", "Dono's root = wayang shadow puppetry")
add("SESSION 2", "What He Added: Robots, TV, Machines", ["His wayang-like figures stand beside robots", "Televisions and machines join the old figures", "Old root + new things = his own new art", "The figures still look like wayang — that is the point"], "FIGURES + ROBOTS", "Dono adds robots, television, machines")
add("SESSION 2", "His Message: Socio-Political Themes", ["Socio-political (so-see-oh-po-LIT-i-kal) = about society and people's lives", "His art talks about ordinary people and those with power", "The old clown figures of wayang also joked about the powerful", "The message is old. The robots are new."], "OLD MESSAGE, NEW FORM", "Socio-political = about society and ordinary people", True)
add("SESSION 2", "Heri Dono Through the Four Lenses", ["Medium: paint, figures, machines, screens", "Style: wayang shapes and humor", "Symbolism: robots = today's world pressing on tradition", "Context: Indonesia today, its society and politics"], "DONO × 4 LENSES", "Dono through the four lenses")
add("SESSION 2", "Remember the Ramakien", ["The Ramakien is Thailand's great epic", "A long hero story of kings, monkeys, and battles", "For ages it lived in books, dance, and paintings", "In 2019, it jumped onto a new screen"], "EPIC → SCREEN", "Ramakien — Thailand's epic")
add("SESSION 2", "Ramakien in 3D Animation (2019)", ["The traditional epic retold as computer animation", "3D animation = moving pictures made by computer, with depth", "Heroes now move in a digital world", "The story stayed. The medium changed."], "EPIC IN 3D", "Ramakien 3D animation — Thailand, 2019")
add("SESSION 2", "The Animator: Chinnawat Prayoonrat", ["Asst. Prof. Chinnawat Prayoonrat", "Of Sripatum University, Thailand", "His work: 'The Integration of Thai Multi Arts into 3D-Animation Ramakien'", "Many Thai arts joined inside one animation"], "THE ANIMATOR", "Animator: Chinnawat Prayoonrat, Sripatum University")
add("SESSION 2", "Careful: Not Ramavatar!", ["Ramavatar (2019) is a DIFFERENT work by different makers", "Our lesson's work is the Ramakien animation of Prayoonrat", "Same year, similar name — do not mix them", "Names are evidence. Get them right."], "TWO WORKS, TWO NAMES", "Ramakien animation ≠ Ramavatar", True)
add("SESSION 2", "Animation: What Stayed, What Changed", ["STAYED: the epic story, its heroes, Thai arts inside it", "CHANGED: the medium — now computer animation", "CHANGED: young viewers meet the epic on a screen", "Root → Change works for visual art too"], "STAYED / CHANGED", "Ramakien: story stayed, medium changed")
add("SESSION 2", "Ikat: Cloth With a Plan", ["Ikat is cloth with designs made BEFORE weaving", "The design is planned in the threads themselves", "No printing on top — the pattern is inside the cloth", "Practiced for ages in Sulu and Cambodia"], "PATTERN INSIDE CLOTH", "Ikat = design made in the threads before weaving")
add("SESSION 2", "Ikat Step 1: TIE", ["Threads are tied tightly in bundles", "The tied parts will resist the dye", "The weaver plans the design now — with knots", "Tie — say it with me"], "STEP 1 · TIE", "Ikat step 1: TIE the threads")
add("SESSION 2", "Ikat Step 2: DYE", ["The tied threads go into color — dye", "Untied parts drink the color; tied parts stay light", "Untie, re-tie, dye again for more colors", "Dye — say it with me"], "STEP 2 · DYE", "Ikat step 2: DYE the threads")
add("SESSION 2", "Ikat Step 3: WEAVE", ["The dyed threads go onto the loom", "Thread by thread, the cloth is woven", "The planned design appears like magic", "Weave — the pattern was inside all along"], "STEP 3 · WEAVE", "Ikat step 3: WEAVE the cloth")
add("SESSION 2", "Double Ikat of Sulu", ["Sulu, in the Philippines, is famous for double ikat", "Double = BOTH thread sets are tied and dyed", "Warp and weft both carry the design — very hard to make", "A treasured tradition, still practiced"], "DOUBLE IKAT · SULU", "Double ikat — Sulu, Philippines")
add("SESSION 2", "Cambodian Ikat", ["Cambodia also weaves ikat, in silk and cotton", "Old designs carry meanings and blessings", "Weavers still make it by hand today", "People wear it at festivals and ceremonies"], "CAMBODIAN IKAT", "Cambodian ikat — still woven today")
add("SESSION 2", "Ikat Worn Today", ["Ikat cloth is worn today — not kept only in museums", "Designers use ikat in modern clothes and bags", "The technique is traditional; the practice is contemporary", "A living tradition: old craft, today's life"], "LIVING TRADITION", "Ikat today = traditional technique, contemporary practice", True)
add("SESSION 2", "Session 2: Root → Change Table", ["Heri Dono → root: wayang figures → change: robots, TV, machines", "Ramakien animation → root: the Thai epic → change: 3D computer animation", "Ikat today → root: tie-dye-weave technique → change: modern clothes and designs"], "S2 TABLE", "Copy the S2 root → change table")
add("SESSION 2", "Lens Practice: A Robot With a Wayang Face", ["Medium: a figure of metal and paint", "Style: the flat shape of a wayang puppet", "Symbolism: today's machines wearing tradition's face", "Context: an Indonesian artist speaking about today"], "LENS PRACTICE", "Lens practice: medium · style · symbolism · context")
add("SESSION 2", "Exit Check — Session 2", ["1 · Name the wayang root in Heri Dono's work — or the Ramakien as the animation's root", "2 · Say one true step of ikat: tie, dye, or weave", "Write it, or say it to your teacher", "Score 0–2 · formative only"], "EXIT CHECK S2", "Exit check S2: one root + one ikat step")
add("SESSION 2", "Why Artists Keep the Root", ["The root gives the new work its identity — its own face", "Without the root, a robot figure is just a robot", "With the root, it speaks about a people's story", "Audiences feel both: the familiar and the new"], "WHY ROOTS MATTER", "The root gives new art its identity", True)
add("SESSION 2", "Session 2 Recap", ["Heri Dono: wayang figures + robots and TV", "Ramakien: old epic, new 3D animation (not Ramavatar)", "Ikat: tie, dye, weave — still worn today", "Next: YOU trace a root and defend the link"], "S2 RECAP", "S2 recap: old roots inside new visual arts")
# ---- S3
add("SESSION 3", "Session 3: Trace the Root, Defend the Link", ["Pick one contemporary work", "Trace it to its traditional root", "Defend the link with evidence", "Start your Roots Tracker performance task"], "S3 ROADMAP", "Session 3: trace the root, defend the link")
add("SESSION 3", "The Defend-the-Link Frame", ["1 · ROOT: name the traditional concept inside the work", "2 · CHANGE: name what today's form added or changed", "3 · EVIDENCE: give one lesson fact", "Root → Change → Evidence. Every time."], "THE FRAME", "Defend the link: root → change → evidence")
add("SESSION 3", "Sentence Frames — Say Them With Me", ["\"The root of ___ is ___.\"", "\"It changed because ___.\"", "\"I know this because the lesson showed ___.\"", "Frames are tools. Use them in talk and in writing."], "SENTENCE FRAMES", "Copy the three sentence frames", True)
add("SESSION 3", "The Work Menu: Pick One", ["Heri Dono's wayang-and-robots art", "Khmeropedies II · Rak of Aegis", "Today's Sinulog choreography", "Ramakien 3D animation · Ikat worn today · A fusion performance"], "WORK MENU", "Pick ONE work for your Roots Tracker")
add("SESSION 3", "Root Card: Heri Dono", ["Work: paintings and figures, Indonesia", "Root: wayang shadow puppetry", "Change: robots, television, machines added", "Evidence: Yogyakarta · early 1990s international scene"], "ROOT CARD 1", "Dono: root wayang → robots/TV added")
add("SESSION 3", "Root Card: Khmeropedies II", ["Work: contemporary dance, Cambodia, 2010", "Root: classical Khmer dance forms", "Change: rebuilt into new contemporary dance", "Evidence: choreographer Emmanuèle Phuon · Amrita Performing Arts"], "ROOT CARD 2", "Khmeropedies II: root classical Khmer dance")
add("SESSION 3", "Root Card: Rak of Aegis", ["Work: musical, PETA, Philippines, 2014", "Root: bayanihan — community helping", "Change: told as a rock musical with Aegis songs", "Evidence: a flooded neighborhood that helps each other"], "ROOT CARD 3", "Rak of Aegis: root bayanihan")
add("SESSION 3", "Root Card: Sinulog Today", ["Work: street-dancing competitions, Cebu", "Root: sulog step + Santo Niño devotion", "Change: new formations and choreography", "Evidence: two steps forward, one step back"], "ROOT CARD 4", "Sinulog: root sulog step + devotion")
add("SESSION 3", "Root Card: Ramakien Animation", ["Work: 3D animation, Thailand, 2019", "Root: the Ramakien epic", "Change: computer animation as the new medium", "Evidence: Chinnawat Prayoonrat, Sripatum University"], "ROOT CARD 5", "Ramakien animation: root the epic")
add("SESSION 3", "Root Card: Ikat Today", ["Work: woven cloth worn today, Sulu and Cambodia", "Root: tie-and-dye thread technique", "Change: modern clothes and designs", "Evidence: tie → dye → weave, still done by hand"], "ROOT CARD 6", "Ikat: root the tie-dye-weave technique")
add("SESSION 3", "Root Card: Fusion Performance", ["Work: a band mixing old and new sounds", "Root: traditional instruments and melodies", "Change: pop, EDM, or jazz around them; sampling; improvisation", "Evidence: kulintang, gamelan, or khene kept in the mix"], "ROOT CARD 7", "Fusion: root traditional instruments")
add("SESSION 3", "Roots Tracker: See a Finished One", ["A drawing of the work, with labels", "The root named in big letters", "What changed — in the learner's own words", "One evidence fact · oral explanation is allowed"], "TRACKER DEMO", "Tracker = drawing + labels + root + change + evidence")
add("SESSION 3", "Roots Tracker: Your Steps", ["1 · Pick your work from the menu", "2 · Draw it and label the parts", "3 · Write or say: root → change → evidence", "4 · Show it and answer the root question"], "TRACKER STEPS", "Tracker steps: pick · draw · explain · show", True)
add("SESSION 3", "Rubric at a Glance — 20 Points", ["Root identified — 5 points", "Influence explained (how the root shaped the work) — 5", "Lesson evidence used — 5", "Clarity of tracker — 5", "Four criteria, four levels each"], "RUBRIC /20", "Rubric: root 5 · influence 5 · evidence 5 · clarity 5")
add("SESSION 3", "Structured Talk: The Rules", ["Speaker: use the frame — root, change, evidence", "Listeners: ask the root question", "\"What is the old root, and what changed?\"", "Everyone speaks. Everyone listens. One voice at a time."], "TALK RULES", "Talk rule: one voice, root question ready")
add("SESSION 3", "Talk Practice: Pairs", ["Partner A presents a root card in 30 seconds", "Partner B asks the root question", "Switch roles", "Use the sentence frames — they are on your notes"], "PAIR TALK", "Pair talk: present · ask · switch", True)
add("SESSION 3", "Strong Link or Weak Link?", ["WEAK: \"Heri Dono is famous. I like robots.\"", "STRONG: \"Dono's root is wayang. He changed it by adding robots and TV. The lesson showed his figures keep the wayang shape.\"", "Strong = root + change + evidence"], "STRONG vs WEAK", "Strong link = root + change + evidence")
add("SESSION 3", "Retrieval Mix: Quick Fire", ["Which country? Kulintang — Gamelan — Khene", "Which root? Rak of Aegis — Khmeropedies II", "Which steps? Ikat in order", "Answer aloud with your pair"], "QUICK FIRE", "Quick fire: countries · roots · ikat steps", True)
add("SESSION 3", "Week 3 Synthesis Table", ["Performing arts: fusion, Khmeropedies II, Rak of Aegis, Sinulog", "Visual arts: Heri Dono, Ramakien animation, ikat", "One skill for all: trace the root, name the change, prove it", "That skill IS Competency 2"], "SYNTHESIS", "Copy the Week 3 synthesis table")
add("SESSION 3", "Exit Check — Session 3", ["1 · State one work's traditional root", "2 · State what changed, with a \"because\" reason", "Write it, or say it to your teacher", "Score 0–2 · formative only"], "EXIT CHECK S3", "Exit check S3: root + change with because")
add("SESSION 3", "Next Week: Your Own Creative Work", ["This week you traced other artists' roots", "Next week you begin planning YOUR integrative work", "Bring your Roots Tracker — it is your starting map", "Finish it for the performance task grade (PT 60%)"], "NEXT WEEK", "Next week: plan your own integrative work")
add("SESSION 3", "You Can Discuss the Influence Now", ["You can name the root inside today's art", "You can name what changed", "You can defend the link with evidence", "Old roots. New art. Alive because artists carry them."], "COMPETENCY MET", "I can discuss how tradition influences today's arts")
add("SESSION 3", "Salamat, Class!", ["Thank you for tracing roots with care", "Keep your notes and your tracker safe", "See you next week — Week 4", "Padayon! Keep going!"], "SALAMAT", "Salamat — see you in Week 4", True)

assert len(S) == 78, len(S)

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
    textbox(sl, 0.5, 0.25, 9.5, 0.5, f"{sess} · MAPEH 7 · WEEK 3", 24, GOLD, True)
    textbox(sl, 11.0, 0.25, 1.8, 0.5, f"{i+1} / 78", 24, LIGHT, False, PP_ALIGN.RIGHT)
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
print("slides:", len(prs.slides.__iter__.__self__._sldIdLst))
