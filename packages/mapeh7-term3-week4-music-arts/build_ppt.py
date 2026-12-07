#!/usr/bin/env python3
"""Tanghal deck builder — MAPEH 7 Term 3 Week 4. All text runs >=24pt.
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

add("WEEK 4", "Plan It, Then Make It", ["Planning our own integrative creative work", "MAPEH 7 · Music and Arts · Term 3 · Week 4", "Philippines and Southeast Asia"], "PLAN → MAKE", "Plan It, Then Make It — Week 4", True)
add("STANDARDS", "Our Standards", ["Content: The learners demonstrate understanding of the interrelationships among integrative Music and Arts of the Philippines and selected Southeast Asian countries.", "Performance: The learners integrate their informed understanding of the customs and traditions of the Philippines and selected Southeast Asian countries using relevant conventional, contemporary, and/or emerging concepts, processes, and/or practices in Music and Arts."], "TWO STANDARDS", "Copy the two standards", True)
add("WEEK 4", "Our Competency This Week", ["Select appropriate subjects, themes, concepts, mediums, processes, techniques, and/or practices in making a creative work.", "In short: CHOOSE WELL, then plan the work"], "CHOOSE WELL", "Competency 3: select appropriate subjects and themes")
add("REVIEW", "Remember: Integrative Art", ["Integrative art, also referred to as interdisciplinary art, is a form of artistic expression that blends two or more traditionally separate art forms to create a unified whole.", "It can combine painting, sculpture, and architecture — or dance, music, and theater."], "MANY ARTS, ONE WORK", "Integrative art = two or more art forms blended into one whole")
add("TOOLS", "Our Four Lenses", ["1 · Medium and materials — what is it made of?", "2 · Performance styles and techniques — how is it done?", "3 · Visual elements and symbolism — what do the designs mean?", "4 · Cultural and historical context — what beliefs and history are inside?"], "FOUR LENSES", "Four lenses: medium · performance · meaning · context")
add("WEEK 4", "This Week's Product: The Plan", ["By Friday, every group has a Creative-Work Plan", "The plan has 8 components — 8 boxes to fill", "In Weeks 6–8, your group will MAKE the work in the plan", "A good plan makes the making easy"], "8 BOXES, 1 PLAN", "Our product: the Creative-Work Plan, 8 components")
add("WORDS", "Words to Own This Week", ["Subject = what the work shows", "Theme = the message the work carries", "Concept = the big idea that joins them", "Medium = the form the work is made in"], "WORD BANK", "Subject · theme · concept · medium", True)
# ---- S1
add("SESSION 1", "Session 1: Choose the Subject and Theme", ["Your Week 2 groups stay together", "Pick a subject: a studied custom or tradition", "Pick a theme: the message your work will carry"], "S1 ROADMAP", "Session 1: choose the subject and theme")
add("SESSION 1", "Hook: Same Festival, Two Messages", ["Poster 1 shows the Sinulog dance — message: thankfulness", "Poster 2 shows the Sinulog dance — message: a city that celebrates together", "Same subject. Different themes.", "Today you will choose both — on purpose"], "ONE SUBJECT, TWO THEMES", "Same subject can carry different themes", True)
add("SESSION 1", "Subject: What the Work Shows", ["The subject is what or who the work shows", "Examples: the Sinulog festival, Lam-Ang the hero, a shadow-puppet story", "You can point at a subject. It is a thing, a person, an event.", "Our subjects come from the traditions we studied"], "SUBJECT = WHAT IT SHOWS", "Subject = what or who the work shows")
add("SESSION 1", "Theme: The Message It Carries", ["The theme is the message or value inside the work", "Examples: bravery, thankfulness, helping each other, care for nature", "You cannot point at a theme. You FEEL it and LEARN it.", "A theme is a sentence, not one word on a poster"], "THEME = THE MESSAGE", "Theme = the message or value the work carries", True)
add("SESSION 1", "Concept: The Big Idea That Joins Them", ["The concept is the big idea or plan for the work", "It joins the subject + the theme + the medium", "Example: retell the sulog river step as a journey of thanks", "Subject, theme, concept — three different jobs"], "SUBJECT + THEME + MEDIUM", "Concept = the big idea joining subject, theme, medium")
add("SESSION 1", "Worked Example: A Sinulog Dance", ["SUBJECT: the Sinulog festival tradition of Cebu", "THEME: thankfulness keeps a community together", "CONCEPT: dance + chant + a drawn river backdrop, telling a journey of thanks", "MEDIUM: dance performance with visual art"], "THE EXAMPLE", "Example: Sinulog · thankfulness · river journey")
add("SESSION 1", "Sort Game: Subject or Theme?", ["Stand if it is a SUBJECT. Sit if it is a THEME.", "The komedya play · Bravery · The Santo Niño · Helping each other", "Lam-Ang · Care for nature · A water festival · Respect for elders", "Move with your answer — teacher reads each one aloud"], "STAND = SUBJECT", "Subject = a thing/event · theme = a message", True)
add("SESSION 1", "The Subject Menu: Five Doors", ["Door 1: Komedya — musical play, Philippines", "Door 2: Epics — Lam-Ang and the Ramakien", "Door 3: Shadow puppetry — carillo and wayang kulit", "Door 4: Festivals — Sinulog and Thingyan", "Door 5: Fusion music — old instruments, new beats"], "FIVE DOORS", "Subject menu: komedya · epics · puppetry · festivals · fusion")
add("SESSION 1", "Door 1: Komedya (Philippines)", ["A musical play with verse dialogue — lines spoken like a poem", "A brass band plays the music", "Costume colors carry meaning: dark and red sides", "Played at patron-saint fiestas; roots in Spain's comedia"], "KOMEDYA", "Komedya: verse dialogue, brass band, fiesta play")
add("SESSION 1", "Door 2: Epics — Lam-Ang and Ramakien", ["Biag ni Lam-Ang: Ilocos hero; a white rooster and a dog go with him", "Written version credited to Pedro Bucaneg, 17th century", "Ramakien: Thailand's epic, a version of the Ramayana", "Epics carry bravery, loyalty, and duty"], "EPICS", "Epics: Lam-Ang (PH) · Ramakien (Thailand)")
add("SESSION 1", "Door 3: Shadow Puppetry", ["Carillo (Philippines): cardboard figures on sticks, on a small cart", "Wayang kulit (Indonesia): leather figures, the dalang narrates", "A lit screen; the audience watches the shadows", "Stories: epics and old tales of heroes"], "SHADOW PUPPETS", "Carillo = cardboard (PH) · wayang kulit = leather (Indonesia)")
add("SESSION 1", "Door 4: Festivals — Sinulog and Thingyan", ["Sinulog (Cebu): honors the Santo Niño; two steps forward, one back", "Thingyan (Myanmar): New Year water festival", "Water in Thingyan means cleansing and a fresh start", "Festivals are traditions a whole town celebrates"], "FESTIVALS", "Sinulog (PH) · Thingyan (Myanmar)")
add("SESSION 1", "Door 5: Fusion Music", ["Old instruments kept inside new styles: pop, EDM, jazz", "Kulintang, gandingan, agung — Philippines", "Gamelan — Indonesia · Khene — Laos and Thailand", "Sampling, remixing, improvisation keep old sounds alive"], "FUSION MUSIC", "Fusion: old instruments + new styles")
add("SESSION 1", "Your Groups: The Week 2 Groups Stay", ["You work with your Week 2 form-group", "Roles: leader, scribe, materials keeper, presenter, time-keeper", "The scribe writes what the group says — drawing counts too", "Every member speaks in the pitch"], "GROUPS + ROLES", "Week 2 groups stay · five group roles")
add("SESSION 1", "How to Choose a Subject: 3 Steps", ["Step 1: Each member names one door they like — and why", "Step 2: The group asks: can we really MAKE this?", "Step 3: Vote. The leader writes the choice on the plan sheet", "Teacher reads the steps aloud. Follow them in order."], "3 STEPS", "Choose: name · test · vote", True)
add("SESSION 1", "The Theme Frame", ["\"Our work will show ___ so that people feel/learn ___.\"", "First blank: the subject. Second blank: the message grows.", "Say it aloud as a group before you write it", "If the second half is not a message, try again"], "THEME FRAME", "Copy the theme frame", True)
add("SESSION 1", "Theme Bank: Messages to Choose From", ["Bravery when times are hard", "Thankfulness keeps a community together", "Helping each other — bayanihan", "Care for nature and the sea", "Respect for elders · A fresh start and hope"], "THEME BANK", "Theme bank: bravery · thanks · bayanihan · hope")
add("SESSION 1", "The Five Choice Criteria", ["Criteria are the tests a choice must pass. All five must pass:", "1 · It fits the tradition", "2 · It is clear to the audience", "3 · We can make it with available local materials", "4 · We can finish it in Weeks 6–8", "5 · Our group has the skills to do it"], "FIVE CRITERIA", "Five criteria: tradition · clear · materials · time · skills")
add("SESSION 1", "Criteria 1–2: Tradition and Clarity", ["FITS THE TRADITION: the real step, story, or sound stays in the work", "CLEAR TO THE AUDIENCE: a viewer can say what the work is about", "If the root is removed, the choice fails criterion 1", "If nobody can explain it, it fails criterion 2"], "CRITERIA 1–2", "Criterion 1 fits tradition · criterion 2 clear to audience", True)
add("SESSION 1", "Criteria 3–5: Materials, Time, Skills", ["MATERIALS: local and gettable — free or near-free", "TIME: the work fits Weeks 6, 7, and 8 — no more", "SKILLS: steps your group can really do, or learn in class", "A beautiful plan you cannot make is NOT appropriate"], "CRITERIA 3–5", "Criterion 3 materials · 4 time · 5 skills")
add("SESSION 1", "Criteria Test: The Worked Example", ["Sinulog dance plan — tradition? The real sulog step stays ✓", "Clear? The theme is stated in the introduction ✓", "Materials? Cloth scraps, cardboard, bamboo ✓", "Time? One short dance, three weeks ✓ · Skills? Simple steps, taught in class ✓"], "5 ✓ TEST", "Worked example passes all five criteria")
add("SESSION 1", "Check Point: Subject and Theme", ["Tell your partner: one subject from the menu", "Now tell one theme — as a message, not a topic", "Partner asks: which criterion is hardest for your group?", "Answers may be oral"], "CHECK POINT", "Check: subject named · theme is a message", True)
add("SESSION 1", "Exit Check — Session 1", ["1 · State your group's subject", "2 · State your group's theme — as a message", "Write it, or say it to your teacher", "Score 0–2 · formative only"], "EXIT CHECK S1", "Exit check S1: subject + theme")
add("SESSION 1", "Session 1 Recap", ["Subject = what the work shows", "Theme = the message it carries", "Concept = the big idea joining them", "Next: mediums, materials, techniques — what you will make it WITH"], "S1 RECAP", "S1 recap: subject · theme · concept · five criteria")
# ---- S2
add("SESSION 2", "Session 2: Mediums, Materials, Techniques", ["Mediums: the forms your work can take", "Materials: low-cost and local — the DepEd rule", "Techniques and processes: how you will make it", "Plus: your first sketch"], "S2 ROADMAP", "Session 2: mediums, materials, techniques, sketch")
add("SESSION 2", "Hook: One Puppet, Three Materials", ["A puppet of leather — strong, but hard to get", "A puppet of cardboard — free, from old boxes", "A puppet of cloth scraps — soft, easy to sew", "Same puppet idea. The MATERIAL changes what you can do."], "ONE IDEA, 3 MATERIALS", "Materials change what a group can make", True)
add("SESSION 2", "Medium: The Form of the Work", ["A medium is the form a work is made or performed in", "Shadow puppetry is a medium. So are poster, dance, and song.", "A work can join two mediums — that is integrative art", "Your concept tells you which medium fits"], "MEDIUM = THE FORM", "Medium = the form the work is made or performed in")
add("SESSION 2", "The Medium Menu", ["Poster or painting · Mask · Puppet play", "Dance piece · Song or fusion rhythm piece", "Costume or headdress · Backdrop or mural", "Pick the medium that fits your subject and theme — not the easiest poster by default"], "MEDIUM MENU", "Medium menu: poster · mask · puppets · dance · song")
add("SESSION 2", "The Materials Rule (DepEd Exemplar)", ["\"Any available local (natural and synthetic) materials\"", "LOCAL: found near your home or school", "AVAILABLE: your group can really get it, free or near-free", "If you cannot get it, it is not a material — it is a wish"], "THE RULE", "Materials rule: any available local materials", True)
add("SESSION 2", "Natural Materials", ["Bamboo — strong and light; grows near our homes", "Leaves and coconut shell — free from the yard", "Clay and stones — from the ground", "Natural materials come from nature, not from a factory"], "FROM NATURE", "Natural: bamboo · leaves · coconut shell · clay")
add("SESSION 2", "Synthetic Materials", ["Synthetic means man-made — made by people in factories", "Examples: acrylic paint, plastic bottles, nylon string", "They are allowed by the exemplar — if they are local and available", "Cheap and near beats expensive and far"], "MAN-MADE", "Synthetic = man-made: paint · plastic · nylon string")
add("SESSION 2", "Recycled Materials", ["Cardboard from old boxes — the carillo's own material", "Cloth scraps from old clothes", "Bottles, cans, and caps — washed and safe", "Recycled: used again instead of thrown away"], "USE IT AGAIN", "Recycled: cardboard · cloth scraps · bottles · cans")
add("SESSION 2", "Natural Dyes: Turmeric", ["A dye is a color you put on cloth or paper", "Turmeric (luyang dilaw) gives YELLOW", "Boil it in water; dip the cloth; dry it in the sun", "Our grandparents colored cloth this way"], "TURMERIC = YELLOW", "Turmeric dye = yellow")
add("SESSION 2", "Natural Dyes: Annatto, Charcoal, Clay", ["Annatto (achuete) seeds give ORANGE-RED", "Charcoal gives BLACK", "Clay gives BROWN and earth colors", "Three colors, all free, all from nature"], "3 FREE COLORS", "Annatto = orange-red · charcoal = black · clay = brown", True)
add("SESSION 2", "Materials Match Game", ["At your desks: match each material to its job", "BODY: cardboard, bamboo · COLOR: natural dyes, paint", "JOINING: string, paste, bamboo pins · SOUND: bottles, cans, bamboo", "Teacher reads the cards aloud. Hands on the real samples!"], "MATCH GAME", "Match: body · color · joining · sound")
add("SESSION 2", "Technique: A Special Way of Doing", ["A technique is a special skill or way of doing something", "Papier-mâché is a technique: paper + paste, layer by layer", "Tie-dye is a technique: tie, then dye", "You already know techniques from Weeks 1–3: the sulog step is one"], "TECHNIQUE", "Technique = a special way of doing")
add("SESSION 2", "Techniques Your Group Can Use", ["Sketching and painting · Papier-mâché", "Cutting and joining cardboard · Tie-dye", "Puppet moving behind a screen · Chanting and dance steps", "Choose only techniques your group can learn in class"], "TECHNIQUE LIST", "Techniques: papier-mâché · tie-dye · puppet moving · steps")
add("SESSION 2", "Process: The Steps in Order", ["A process is the steps of making, in order", "First, next, then, last — the order matters", "A good plan writes the process so anyone can follow it", "Wrong order = broken work (dye BEFORE you tie is not tie-dye)"], "STEPS IN ORDER", "Process = the steps, in order")
add("SESSION 2", "Process Example: A Shadow Play", ["1 · Research the story (source cards)", "2 · Sketch the puppets", "3 · Build puppets and screen", "4 · Rehearse with music", "5 · Present"], "5-STEP PROCESS", "Process: research · sketch · build · rehearse · present")
add("SESSION 2", "Sketch: Rough Is Right", ["A sketch is a rough drawing that plans the work", "Rough means fast and not perfect — that is CORRECT", "A sketch answers: what will it look like?", "Artists sketch before they build. So do we."], "ROUGH IS RIGHT", "Sketch = a rough drawing that plans the work", True)
add("SESSION 2", "Sketch Demo: Watch, Then Do", ["Step 1: Draw the big shapes first — no details", "Step 2: Add the main parts", "Step 3: Label every part with words or arrows", "Step 4: Show it to your group. Can they read the plan?"], "SKETCH STEPS", "Sketch steps: shapes · parts · labels · show")
add("SESSION 2", "Labels Carry the Meaning", ["A drawing alone can be a mystery", "Labels tell the reader what each part is", "Non-readers: draw, then DICTATE your labels to your partner scribe", "A labeled rough sketch beats a beautiful silent one"], "DRAW + LABEL", "Labels carry the meaning · dictate to your scribe if needed")
add("SESSION 2", "Draft 2: Revise One Thing", ["To revise means to change something to make it better", "Draft 2 = draft 1 + ONE marked change", "Mark the change with a star or a circle", "Small honest changes are how real artists work"], "DRAFT 1 → DRAFT 2", "Draft 2 = draft 1 + one marked change")
add("SESSION 2", "The Materials Fit Test", ["For every material, ask three questions:", "GETTABLE? Can we get it free or near-free, before Week 6?", "FITS? Does it fit our concept and medium?", "SAFE? Is it clean and safe to handle?", "Three yes answers — the material stays on the list"], "3 QUESTIONS", "Fit test: gettable? · fits? · safe?")
add("SESSION 2", "Group Workshop: Choose and Sketch", ["1 · Read your concept aloud in the group", "2 · Choose medium + materials using the fit test", "3 · List your techniques and process steps", "4 · Draw draft 1. Label it. Scribe helps readers and non-readers alike."], "WORKSHOP STEPS", "Workshop: concept · choose · list · sketch", True)
add("SESSION 2", "Check Point: Materials", ["Tell your partner one material your group chose", "Say WHY it fits — gettable, fits, or safe", "Name one technique your work needs", "Answers may be oral"], "CHECK POINT", "Check: material + why it fits + one technique", True)
add("SESSION 2", "Exit Check — Session 2", ["1 · Name one material your group chose", "2 · Say why it fits your concept", "Write it, or say it to your teacher", "Score 0–2 · formative only"], "EXIT CHECK S2", "Exit check S2: material + why it fits")
add("SESSION 2", "Session 2 Recap", ["Medium = the form · Materials = local and available", "Technique = a special way · Process = steps in order", "Sketch rough, label well, revise once", "Next: finish all 8 components and pitch your plan"], "S2 RECAP", "S2 recap: medium · materials · technique · process · sketch")
# ---- S3
add("SESSION 3", "Session 3: Complete the Plan and Pitch It", ["Concept development: grow the theme into scenes", "Research notes from Weeks 1–3 source cards", "Project timeline for Weeks 6–8", "Pitch carousel: every group pitches, every group gives feedback"], "S3 ROADMAP", "Session 3: complete the plan + pitch")
add("SESSION 3", "The 8 Components of the Plan", ["1 · Introduction selection — 2 · Media and materials", "3 · Sketches and Drafts — 4 · Concept Development", "5 · Techniques and Processes — 6 · Research Notes", "7 · Project Timeline — 8 · Theme Selection"], "8 COMPONENTS", "Copy the 8 components")
add("SESSION 3", "Component 1: Introduction Selection", ["Your introduction tells: what the work is, and why you chose it", "Two or three short lines are enough", "It is the first thing a reader or listener meets", "Write it LAST if you like — when the rest is clear"], "COMPONENT 1", "Introduction: what it is + why we chose it")
add("SESSION 3", "Component 4: Concept Development", ["Concept development = growing your theme into scenes, images, and sounds", "Start from the theme line. Ask: what will the audience SEE and HEAR?", "Each scene or image must carry the theme", "If a part does not carry the theme, cut it or change it"], "GROW THE THEME", "Concept development = theme grown into scenes/images/sounds")
add("SESSION 3", "Grow the Concept With the Four Lenses", ["Medium & materials: what carries each scene?", "Performance style: how will it be performed?", "Visual meaning: what will the colors and shapes say?", "Context: which belief or tradition lives inside?"], "LENSES × CONCEPT", "Check the concept with the four lenses", True)
add("SESSION 3", "Component 6: Research Notes", ["Research notes come from your Weeks 1–3 source cards", "Four parts, always: FORM · COUNTRY · TRADITION · ONE KEY FACT", "Short words or drawings are fine — copying whole cards is not research", "Notes prove your subject is a real studied tradition"], "RESEARCH NOTES", "Research notes: form · country · tradition · key fact")
add("SESSION 3", "Research Notes: A Worked Example", ["FORM: Wayang kulit · COUNTRY: Indonesia", "TRADITION: Hindu epic stories told through shadows", "KEY FACT: the dalang narrates while the gamelan plays", "Four parts. One minute to write. That is a research note."], "EXAMPLE NOTE", "Example note: wayang kulit, Indonesia, epics, dalang + gamelan")
add("SESSION 3", "Your Source Cards Are Your Library", ["Weeks 1–3 gave you cards for every studied form", "Komedya, epics, puppetry, festivals, fusion — all on cards", "The teacher will read your group's card aloud", "Listen for your four parts: form, country, tradition, key fact"], "SOURCE CARDS", "Source cards = our library from Weeks 1–3", True)
add("SESSION 3", "Component 7: The Project Timeline", ["A timeline says what happens in each week", "Every week needs three things: a TASK, a PRODUCT, WHO does it", "Week 6: gather + start · Week 7: continue + practice · Week 8: finish + present", "A timeline with everything in Week 8 is a plan to fail"], "TIMELINE", "Timeline: each week = task + product + who")
add("SESSION 3", "Timeline Example: A Shadow Play", ["Week 6: Gather cardboard and cloth — puppets cut out (all members)", "Week 7: Build the screen, rehearse the story (presenter + movers)", "Week 8: Final rehearsal, then present to the class (whole group)", "Task, product, who — in every row"], "EXAMPLE TIMELINE", "Timeline: W6 start · W7 practice · W8 present")
add("SESSION 3", "Feasible: It Can Really Be Done", ["Feasible (FEE-zi-bul) means: it can really be done", "Done with YOUR materials, YOUR skills, YOUR three weeks", "A giant stage musical in three weeks is NOT feasible", "A short, strong scene IS feasible — and can be excellent"], "FEASIBLE", "Feasible = it can really be done", True)
add("SESSION 3", "Plan Sheet Tour: All 8 Boxes", ["Box 1 Introduction · Box 2 Media & materials", "Box 3 Sketches (draft 1 + draft 2) · Box 4 Concept development", "Box 5 Techniques & processes · Box 6 Research notes", "Box 7 Timeline · Box 8 Theme selection + criteria ticks", "An empty box = an unfinished plan"], "PLAN SHEET", "Plan sheet: 8 boxes, none empty")
add("SESSION 3", "The Pitch: A Short, Brave Talk", ["A pitch is a short talk that presents your plan", "Two minutes only: subject, theme, medium, materials, timeline", "Every group member says at least one part", "Speaking from your plan sheet is allowed — it is not a memory test"], "THE PITCH", "Pitch: 2 minutes, all members speak")
add("SESSION 3", "Pitch Carousel: The Rules", ["Your group pitches to ONE partner group — not the whole class", "Each round is 5 minutes: 2 pitch + 2 feedback + 1 to move and settle", "Three rounds. Three audiences. Three sets of feedback.", "Teacher moves around with the checklist. One voice at a time."], "CAROUSEL RULES", "Carousel: pitch 2 min + feedback 2 min, 3 rounds", True)
add("SESSION 3", "The Feedback Checklist", ["Subject clear? · Theme is a message?", "Materials can really be gathered? · Timeline fits Weeks 6–8?", "Finish with: one STRENGTH and one FIX", "Listeners: be honest and kind. Both are required."], "CHECKLIST", "Feedback: one strength + one fix")
add("SESSION 3", "Weak Feedback, Strong Feedback", ["WEAK: \"Your plan is nice. Good job.\"", "STRONG: \"Your silk material cannot be gathered — cloth scraps fit your concept and cost nothing.\"", "Strong feedback names the part and gives a fix", "Weak feedback helps no one"], "STRONG vs WEAK", "Strong feedback = names the part + gives a fix")
add("SESSION 3", "Fix One Part: The Last Step", ["Read your feedback. Choose ONE fix your group agrees on.", "Make the fix on the plan sheet — cross out, write over, mark it", "The FIXED plan is the one your teacher scores", "A plan that improved is a plan that worked"], "FIX ONE PART", "Fix one part from feedback — the fixed plan is scored")
add("SESSION 3", "Retrieval Mix: Quick Fire", ["Subject or theme? The Ramakien — Bravery — A mask", "Which dye? Yellow — Orange-red — Black", "Which week? Gather — Practice — Present", "Answer aloud with your group"], "QUICK FIRE", "Quick fire: subjects/themes · dyes · timeline weeks", True)
add("SESSION 3", "Week 4 Synthesis Table", ["Choices: subject, theme, concept, medium", "Making words: materials, technique, process, sketch, revise", "Plan: 8 components, timeline for Weeks 6–8", "One skill for all: choose APPROPRIATE — and prove it with the criteria"], "SYNTHESIS", "Copy the Week 4 synthesis table")
add("SESSION 3", "Exit Check — Session 3", ["1 · State one feedback point your group received", "2 · Name the plan part it fixes", "Write it, or say it to your teacher", "Score 0–2 · formative only"], "EXIT CHECK S3", "Exit check S3: feedback point + plan part it fixes")
add("SESSION 3", "Next: Weeks 5 to 8", ["Week 5: we evaluate creative works — including plans like yours", "Weeks 6–8: your group MAKES the work in this plan", "Keep your plan sheet safe. It is your map.", "No plan, no production — your plan is done, so you are ready"], "NEXT WEEKS", "Next: Week 5 evaluate · Weeks 6–8 produce")
add("SESSION 3", "You Can Select and Plan Now", ["You can tell subject, theme, and concept apart", "You can choose mediums, materials, and techniques that fit", "You can complete a plan and defend it in a pitch", "Choose well. Plan well. Then make it well."], "COMPETENCY MET", "I can select appropriate choices and plan a creative work")
add("SESSION 3", "Salamat, Class!", ["Thank you for planning with care", "Keep your notes and your plan sheet safe", "See you next week — Week 5", "Padayon! Keep going!"], "SALAMAT", "Salamat — see you in Week 5", True)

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
    textbox(sl, 0.5, 0.25, 9.5, 0.5, f"{sess} · MAPEH 7 · WEEK 4", 24, GOLD, True)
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
