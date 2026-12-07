#!/usr/bin/env python3
"""Tanghal — MAPEH 7 PE&Health Term 3 Week 1 weekly deck (First Aid Basics).
Design system (defined before slide 1, per playbook rule 13):
 palette: NAVY #1B2A4A (titles/text), RED #C0392B (first-aid accent), TEAL #148F77
 (correct/steps), BG #FDFEFE, STRIP #1B2A4A w/ white text, CHECK bg #FEF9E7.
 type: titles 36pt bold, body 24-28pt, strip 24pt bold. All runs explicit size.
"""
import os
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

BASE = os.path.expanduser("~/workspace/teacher-office-trial/mapeh7-term3-week1-pe-health")
AST = f"{BASE}/assets"
NAVY = RGBColor(0x1B, 0x2A, 0x4A); RED = RGBColor(0xC0, 0x39, 0x2B)
TEAL = RGBColor(0x14, 0x8F, 0x77); WHITE = RGBColor(0xFF, 0xFF, 0xFF)
BG = RGBColor(0xFD, 0xFE, 0xFE); CHK = RGBColor(0xFE, 0xF9, 0xE7)
LBLUE = RGBColor(0xD6, 0xEA, 0xF8); DARK = RGBColor(0x2C, 0x3E, 0x50)

prs = Presentation()
prs.slide_width = Inches(13.333); prs.slide_height = Inches(7.5)
BLANK = prs.slide_layouts[6]

def tb(slide, x, y, w, h):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame; tf.word_wrap = True
    return tf

def para(tf, text, size, color=NAVY, bold=False, first=False, align=PP_ALIGN.LEFT, space_after=10):
    p = tf.paragraphs[0] if first else tf.add_paragraph()
    p.alignment = align; p.space_after = Pt(space_after)
    r = p.add_run(); r.text = text
    r.font.size = Pt(size); r.font.bold = bold; r.font.color.rgb = color
    r.font.name = "Arial"
    return p

def bg_fill(slide, color):
    slide.background.fill.solid(); slide.background.fill.fore_color.rgb = color

def pic(slide, name, x, y, w):
    slide.shapes.add_picture(f"{AST}/{name}.png", Inches(x), Inches(y), Inches(w), Inches(w))

def notes(slide, say, ask, point):
    slide.notes_slide.notes_text_frame.text = f"SAY: {say}\nASK: {ask}\nPOINT AT: {point}"

def strip(slide, text):
    sh = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.5), Inches(6.55), Inches(12.33), Inches(0.72))
    sh.fill.solid(); sh.fill.fore_color.rgb = NAVY; sh.line.fill.background()
    tf = sh.text_frame; tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    para(tf, "✎ WRITE THIS:  " + text, 24, WHITE, bold=True, first=True, space_after=0)

def content(title, visual, bullets, say, ask, point, write=None, title_color=NAVY, bgc=BG, bsize=27):
    s = prs.slides.add_slide(BLANK); bg_fill(s, bgc)
    tf = tb(s, 0.5, 0.3, 8.4, 1.1); para(tf, title, 36, title_color, bold=True, first=True, space_after=0)
    tf = tb(s, 0.5, 1.5, 7.9, 4.9)
    for i, b in enumerate(bullets):
        para(tf, b, bsize, DARK, first=(i == 0), space_after=14)
    if visual: pic(s, visual, 8.9, 1.6, 3.9)
    if write: strip(s, write)
    notes(s, say, ask, point)
    return s

def big(title, visual, center_line, say, ask, point, bgc=BG, tcolor=NAVY):
    s = prs.slides.add_slide(BLANK); bg_fill(s, bgc)
    tf = tb(s, 0.7, 0.5, 11.9, 1.2); para(tf, title, 40, tcolor, bold=True, first=True, align=PP_ALIGN.CENTER, space_after=0)
    if visual: pic(s, visual, 4.67, 1.9, 4.0)
    tf = tb(s, 0.7, 6.0, 11.9, 1.1); para(tf, center_line, 28, DARK, first=True, align=PP_ALIGN.CENTER, space_after=0)
    notes(s, say, ask, point)
    return s

def check(title, question, options, say, ask, point):
    s = prs.slides.add_slide(BLANK); bg_fill(s, CHK)
    tf = tb(s, 0.5, 0.3, 12.3, 1.0); para(tf, "✔ CHECK: " + title, 36, RED, bold=True, first=True, space_after=0)
    tf = tb(s, 0.5, 1.45, 12.3, 5.4)
    para(tf, question, 30, NAVY, bold=True, first=True, space_after=16)
    for o in options:
        para(tf, o, 27, DARK, space_after=12)
    notes(s, say, ask, point)
    return s

def divider(num, title, line):
    s = prs.slides.add_slide(BLANK); bg_fill(s, NAVY)
    tf = tb(s, 0.8, 2.2, 11.7, 2.6)
    para(tf, f"SESSION {num}", 32, RGBColor(0xF9, 0xE7, 0x9F), bold=True, first=True, space_after=8)
    para(tf, title, 44, WHITE, bold=True, space_after=8)
    para(tf, line, 26, RGBColor(0xD6, 0xEA, 0xF8), space_after=0)
    notes(s, f"Today is Session {num}: {title}.", "What do you remember from our last meeting?", "The session title — this is our map for today.")
    return s

# ================= TITLE =================
s = prs.slides.add_slide(BLANK); bg_fill(s, BG)
tf = tb(s, 0.7, 0.6, 11.9, 2.2)
para(tf, "FIRST AID BASICS", 48, RED, bold=True, first=True, align=PP_ALIGN.CENTER, space_after=6)
para(tf, "Helping Safely in Common Emergencies", 30, NAVY, align=PP_ALIGN.CENTER, space_after=0)
pic(s, "kit", 4.67, 2.6, 4.0)
tf = tb(s, 0.7, 6.75, 11.9, 0.6)
para(tf, "MAPEH 7 · PE and Health · Term 3 · Week 1", 24, DARK, first=True, align=PP_ALIGN.CENTER, space_after=0)
notes(s, "This week we learn first aid — the help we give in the first minutes of an emergency.", "Have you ever seen someone get hurt at school?", "The first aid kit — our symbol for the whole week.")

# ================= SESSION 1 =================
divider(1, "What First Aid Is", "The 3 P's · Principles · The Good First Aider")
content("Our Standards for This Term", None, [
    "Content standard: “The learners demonstrate understanding of first aid, road and water safety, and dances in promoting societal wellness for active and healthy living.”",
    "Performance standard: “The learners participate in first aid and injury prevention practices and dances in promoting societal wellness for active and healthy living.”"],
    "These are the DepEd standards for our term. Read them with me.", "Which three topics does the content standard name?", "The words first aid, road and water safety, and dances — first aid is our topic this week.",
    bsize=26)
content("What You Will Learn Today", "checklist", [
    "1. Define first aid in your own words",
    "2. State the 3 P's — the objectives of first aid",
    "3. Name at least three principles of first aid",
    "4. Describe the qualities of a good first aider"],
    "By the end of the session, you can do these four things.", "Which one sounds hardest?", "Number 2 — the 3 P's are the heart of today.")
content("Hook: Recess Time (Card A)", "hook", [
    "Marco runs across the corridor… trips… and lands on his knee.",
    "The skin is scraped and bleeding a little. He is awake and crying.",
    "A crowd gathers."],
    "Listen to Card A. Marco tripped in the corridor and scraped his knee.", "What would you do in the FIRST minute?", "Marco's scraped knee — that is where our help begins.")
big("Your First-Minute Answers", "question", "Teacher writes your answers on the board — no corrections yet!",
    "Tell me everything you would do in the first minute. I will write them all.", "Who has a different idea?", "The board — every answer stays up for now.")
content("Sorting Our Answers: HELPS ✔", "checklist", [
    "Keep Marco seated and calm",
    "Send one person to call the teacher or the clinic",
    "Press a clean cloth on the scrape"],
    "These answers HELP. They protect Marco while real help is coming.", "Why does keeping him seated help?", "Each line — these are real first aid moves.")
content("Sorting: DOES NOT HELP / DANGEROUS ✘", "donts", [
    "Pouring alcohol straight on the wound",
    "Carrying Marco and running to the clinic",
    "Crowding around and shouting advice"],
    "These do not help — some can even harm. First aid must never add a new injury.", "Which one surprised you?", "The alcohol line — a common home habit we will correct today.")
check("Danger Spotter", "Which action is DANGEROUS for Marco's scraped knee?",
    ["A. Press a clean cloth on the scrape", "B. Pour alcohol on the wound", "C. Keep him seated and calm", "D. Send a classmate to call the teacher"],
    "Read the question. Think quietly for ten seconds, then share with your seatmate.", "Which letter — and why?", "Option B — pouring alcohol on an open wound harms tissue and is not first aid.")
content("What Is First Aid?", "kit", [
    "First aid is the IMMEDIATE and TEMPORARY care given to an injured or ill person…",
    "…BEFORE professional medical help arrives."],
    "Here is our definition. First aid is immediate — it happens right away. It is temporary — it does not finish the treatment.", "What are the two key words in this definition?", "IMMEDIATE and TEMPORARY — say them with me.",
    write="First aid = immediate and temporary care given before professional medical help arrives.")
content("First Aid Is a Bridge", "bridge", [
    "The injured person is on one side.",
    "The clinic or hospital is on the other side.",
    "First aid is the BRIDGE that keeps the person safe until professionals take over."],
    "Picture a bridge. First aid connects the accident to the clinic — it is not the destination.", "What happens if the bridge is missing?", "The person crossing — first aid carries them safely to professional care.",
    write="First aid is a bridge to professional care — not a replacement for it.")
check("True or False?", "“First aid replaces the clinic or hospital.”",
    ["TRUE — first aid finishes the treatment", "FALSE — first aid is only the bridge until professionals take over"],
    "Thumbs up for true, thumbs down for false.", "True or false — show me your thumbs.", "FALSE — first aid never replaces professional care.")
content("Misconception Check: “Only Nurses and Doctors…”", "book", [
    "MYTH ✘ “Only nurses or doctors are allowed to give first aid.”",
    "FACT ✔ Any calm, willing person can give BASIC first aid — within what they know — while help is on the way.",
    "That person can be YOU."],
    "One more myth. First aid is not reserved for professionals — basic first aid belongs to everyone who has learned it.", "Who gave first aid in Card A — a nurse, or a classmate?", "The FACT line — basic help, within what you know.")
big("The Objectives of First Aid", "fingers", "Three objectives — we call them the 3 P's. Hold up three fingers!",
    "Every first aid action serves one of three objectives — the 3 P's.", "How many objectives are there?", "Your three fingers — one finger per P.")
content("P1 — PRESERVE Life", "heart", [
    "The first and most important objective.",
    "Keep the person alive: check breathing, control severe bleeding, keep the person safe."],
    "P number one: PRESERVE life. Nothing matters more than this.", "Why must life come first, before comfort?", "The heart — preserving life is objective number one.",
    write="P1 — Preserve life.")
content("P2 — PREVENT Problems from Worsening", "shield", [
    "PREVENT the condition from getting worse.",
    "Example: pressure on a wound stops bleeding from growing worse; cooling a burn stops the damage from spreading."],
    "P number two: PREVENT the condition from worsening. First aid also stops small problems from becoming big ones.", "What could get worse if nobody helps Marco?", "The shield — we protect the person from more harm.",
    write="P2 — Prevent the condition from worsening.")
content("P3 — PROMOTE Recovery", "sprout", [
    "PROMOTE recovery — help the person start getting better.",
    "Reassuring the casualty and keeping them comfortable both promote recovery."],
    "P number three: PROMOTE recovery. Calm, comfort, and correct care help healing begin.", "How does reassuring a person promote recovery?", "The sprout — recovery growing after our help.",
    write="P3 — Promote recovery.")
content("The 3 P's — Memory Cue", "fingers", [
    "Finger 1 — PRESERVE life",
    "Finger 2 — PREVENT the condition from worsening",
    "Finger 3 — PROMOTE recovery"],
    "Say the 3 P's with your three fingers. Again — louder!", "Cover the slide: can you say all three from memory?", "Each finger as you say each P.",
    write="The 3 P's: Preserve life · Prevent worsening · Promote recovery.")
check("Which Is NOT a P?", "Which of the following is NOT one of the 3 P's?",
    ["A. Preserve life", "B. Prevent the condition from worsening", "C. Promote recovery", "D. Provide a final cure"],
    "Three of these are objectives of first aid. One is not.", "Which letter is NOT a P — and why not?", "Option D — a final cure is the hospital's job, not first aid's.")
big("The Principles of First Aid", "checklist", "Six principles guide every move a first aider makes.",
    "Objectives tell us WHY. Principles tell us HOW to behave while helping.", "How many principles will we meet?", "The checklist — six principles, coming one by one.")
content("Principle 1 — Stay Calm", "calm", [
    "Take a breath. A calm helper thinks clearly.",
    "Panic spreads to the casualty and the crowd."],
    "Principle one: stay calm. Your calm is contagious — in a good way.", "Why does the helper's panic make things worse?", "The calm face — be this person in an emergency.")
content("Principle 2 — Check the Scene Is Safe", "safe", [
    "Before touching the casualty, look around.",
    "If the scene is dangerous, do not become the next casualty."],
    "Principle two: check that the scene is safe — first, before helping. A hurt helper helps nobody.", "What dangers could hide in a scene?", "The warning sign — safety first, always.")
content("Principle 3 — Call or Send for Help", "phone", [
    "Send one specific person: “You — call the teacher / go to the clinic.”",
    "Helping and calling for help happen together."],
    "Principle three: call or send for help — and point to one specific person when you send them.", "Why point to one person instead of shouting to the crowd?", "The phone — professional help must be on its way.")
content("Principle 4 — Do No Further Harm", "stop", [
    "Never do anything that makes the injury worse.",
    "Unsure about a move? Do not do it."],
    "Principle four: do no further harm. If a move might hurt, stop.", "Which of our sorted answers broke this principle?", "The raised hand — stop before harming.")
content("Principle 5 — Reassure the Casualty", "reassure", [
    "Talk calmly: “I am here. Help is coming.”",
    "A reassured casualty breathes easier and cooperates."],
    "Principle five: reassure the casualty. Your voice is also first aid.", "What words could you say to Marco?", "The speech bubble with a heart — kind words help healing.")
content("Principle 6 — Act Within What You Know", "book", [
    "Give only the first aid you have learned.",
    "Basic help done correctly beats advanced help done wrong."],
    "Principle six: act within what you know. Students CAN give first aid — the basic kind we are learning.", "Does a first aider need to be a nurse or a doctor?", "The book — what you have learned is what you may do.",
    write="Principles: stay calm · scene safe · call for help · do no harm · reassure · act within what you know.")
content("Activity: Principle Sorting", "checklist", [
    "In pairs, get six scenario strips.",
    "Sort each strip: FOLLOWS a principle ✔ or BREAKS a principle ✘.",
    "Be ready to name the principle for each strip."],
    "Pairs, sort your six strips. For every strip, name the principle it follows or breaks.", "Which strip was hardest to judge?", "Your two piles — follows and breaks.")
big("Expected Output — Sorting Key", "checklist", "✔ follows = calm, safe, calls help, careful · ✘ breaks = panic, rushing in, harmful moves, guessing",
    "Check your piles against the key. A strip follows a principle when the helper is calm, safe, and careful.", "Which pile did your pair disagree on?", "The key line — compare it with your strips.")
big("The Principles in Action — Marco Revisited", "hook", "Calm ✔ · Scene checked ✔ · Help sent ✔ · Clean cloth, no alcohol ✔ · Reassuring words ✔",
    "Watch the principles work on Card A: the helper stayed calm, checked the scene, sent for help, used a clean cloth, and reassured Marco.", "Which principle is missing from this list — there are six!", "Each check — one principle per line. The missing one: act within what you know.")
content("Qualities of a Good First Aider", "calm", [
    "CALM — thinks clearly under pressure",
    "OBSERVANT — notices the injury and the scene",
    "RESOURCEFUL — uses what is available (a clean cloth, a jacket)",
    "GENTLE — handles the casualty with care",
    "QUICK TO CALL FOR HELP — knows first aid is a bridge"],
    "From the principles grow the qualities. A good first aider is calm, observant, resourceful, gentle, and quick to call for help.", "Which quality do you already have?", "Each quality — they come straight from our six principles.",
    write="A good first aider is calm, observant, resourceful, gentle, and quick to call for help.")
content("Word Bank — Post These Words", "wordbank", [
    "FIRST AID — immediate, temporary care before professional help",
    "FIRST AIDER — the person giving first aid",
    "CASUALTY — the injured or ill person",
    "EMERGENCY — a sudden situation needing quick action"],
    "Four words for our word bank. You will use them all week.", "Who can use CASUALTY in a sentence?", "Each word as I read its meaning.")
s = prs.slides.add_slide(BLANK); bg_fill(s, CHK)
tf = tb(s, 0.5, 0.3, 12.3, 1.0); para(tf, "EXIT CHECK — Session 1", 36, RED, bold=True, first=True, space_after=0)
tf = tb(s, 0.5, 1.5, 12.3, 4.8)
para(tf, "1. Define first aid in one sentence.", 28, DARK, first=True, space_after=14)
para(tf, "2. List the 3 P's.", 28, DARK, space_after=14)
para(tf, "3. Name one quality of a good first aider — and say why it matters.", 28, DARK, space_after=0)
pic(s, "exit", 10.3, 4.6, 2.2)
notes(s, "Answer the three exit items in your notebook. This tells me what to reteach.", "Finished early? Add one principle you remember.", "Item 2 — if the 3 P's are shaky, we drill them at the start of Session 2.")
big("Session 1 Recap", "fingers", "First aid = immediate, temporary care · 3 P's · 6 principles · Next session: the actual STEPS for five conditions.",
    "Today: what first aid is, the 3 P's, the principles, and the qualities. Next session, we learn the hands-on steps.", "Say the 3 P's one last time — with your fingers!", "The three fingers — our cue until Week 2.")

# ================= SESSION 2 =================
divider(2, "First Aid Procedures for Common Conditions", "Bleeding · Burns · Fainting · Nosebleed · Sprain")
content("Recall: The 3 P's Cue", "fingers", [
    "Hold up three fingers. Name all three P's from memory.",
    "Then name ONE principle from Session 1."],
    "Retrieval first. Three fingers up — say the 3 P's.", "Who can add a principle without looking?", "Your fingers — our memory cue from Session 1.")
content("Recall Bridge: Twisted Ankle", "ankle", [
    "“Your groupmate twists an ankle in PE.”",
    "Which condition is this? Which P applies first?"],
    "Read the scenario line. Pairs: name the condition, and the P that applies.", "Condition? P? Tell your partner.", "The ankle — this is one of today's five conditions.")
content("Today's Five Conditions", "props", [
    "1. Wounds / bleeding",
    "2. Burns and scalds",
    "3. Fainting",
    "4. Nosebleed",
    "5. Sprain"],
    "Five common conditions, five procedures. I demonstrate each one; you follow on your step strips.", "Which of these have you seen at home or school?", "The list — we take them in this order.")
content("How the Demos Work", "checklist", [
    "Watch the teacher demonstrate the FULL procedure first.",
    "Follow each step on the strip on your desk.",
    "Keep the strip — you will use it in guided practice."],
    "Watch first, then follow on your strips. The strips stay on your desks all session.", "What do you do if you lose your place in the steps?", "The checklist — watch, follow, keep the strip.")

def procedure(title, visual, line, say, ask, point):
    return big(title, visual, line, say, ask, point, bgc=LBLUE, tcolor=RED)

def step(cond, n, total, text, visual, say, ask, point, write=None):
    return content(f"{cond} — Step {n} of {total}", visual, [text], say, ask, point, write=write)

procedure("Procedure 1: Wounds & Bleeding", "pressure", "A cut that keeps bleeding — like a finger cut on a can lid.",
    "Procedure one: wounds and bleeding. Watch the whole sequence, step by step.", "What is the very first thing we do?", "The cloth pressed on the wound — step one is coming.")
step("Bleeding", 1, 4, "Apply DIRECT PRESSURE on the wound with a clean cloth or gauze.", "pressure",
    "Step one: press a clean cloth directly on the wound. Firm, steady pressure.", "Why a CLEAN cloth?", "My hand pressing the cloth — pressure slows and stops the bleeding.")
step("Bleeding", 2, 4, "ELEVATE the injured part if possible — raise it above the level of the heart.", "elevate",
    "Step two: elevate the injured part if you can.", "How does raising the part help the pressure?", "The raised arm with the arrow — up, above the heart.")
step("Bleeding", 3, 4, "KEEP the pressure on. If blood soaks through, ADD another cloth on top — do NOT remove the first cloth.", "layers",
    "Step three: keep pressing. Blood soaking through? Add cloth on top — never remove the first cloth.", "Why must the first cloth stay?", "The stacked cloths — add on top, never peel off.")
step("Bleeding", 4, 4, "SEEK HELP — send for the teacher or bring the casualty to the clinic if the bleeding does not stop.", "helpflag",
    "Step four: seek help. Bleeding that does not stop is beyond first aid alone.", "When is bleeding beyond first aid?", "The red flag — professional help takes over.",
    write="Bleeding: PRESS → ELEVATE → KEEP PRESSURE (add cloth on top) → SEEK HELP.")
check("Order the Steps", "What is the correct order for bleeding first aid?",
    ["A. Elevate → seek help → pressure → add cloth", "B. Pressure → elevate → keep pressure, add cloth on top → seek help", "C. Seek help → wash → elevate → pressure", "D. Add cloth → remove cloth → pressure → elevate"],
    "Use your step strip if you need it. Which letter shows the steps in order?", "Which letter — read the sequence aloud.", "Option B — pressure first, always.")

procedure("Procedure 2: Burns & Scalds", "water", "Hot water spilled on a forearm during a cooking activity.",
    "Procedure two: burns and scalds. The first step surprises many people.", "What does your family usually put on a burn?", "The faucet — cool running water is the star of this procedure.")
step("Burns", 1, 3, "Cool the burn under COOL RUNNING WATER for about 10–20 minutes.", "water",
    "Step one: cool running water, ten to twenty minutes. Not ice water — cool, running, patient.", "Why running water, for so long?", "The water flowing over the arm — this removes heat and stops the damage.",
    write="Burns first step: cool running water for about 10–20 minutes.")
step("Burns", 2, 3, "Remove jewelry or tight items near the burn — if it is easy to do — before swelling starts.", "ring",
    "Step two: take off rings or tight items near the burn, gently and only if easy — swelling is coming.", "Why must the ring come off early?", "The ring — off before the swelling traps it.")
step("Burns", 3, 3, "COVER the burn loosely with a clean cloth. Then seek help for big or serious burns.", "cover",
    "Step three: cover loosely with a clean cloth. Loose — never pressed tight.", "Why loose, not tight?", "The bandage roll — a loose, clean cover protects the burn.")
content("Burns — The DON'Ts", "donts", [
    "✘ NO toothpaste on a burn",
    "✘ NO soy sauce or other home pastes",
    "✘ NO ice directly on the burn",
    "✔ YES: cool running water, 10–20 minutes"],
    "Now the don'ts. Toothpaste does not cool a burn — it traps heat and dirt. Ice can damage burned skin.", "Who has seen toothpaste used on a burn at home?", "The crossed-out tube — remember this slide at home.",
    write="Burns: NO toothpaste, NO ice. Cool running water instead.")
check("Burn Don'ts", "Your groupmate spills hot water on her arm. Which action is CORRECT?",
    ["A. Spread toothpaste on the burn", "B. Press ice directly on the burn", "C. Run cool water over the burn for 10–20 minutes", "D. Leave the burn completely alone"],
    "Three of these are home habits. Only one is correct first aid.", "Which letter — and what makes the others wrong?", "Option C — cool running water is the correct first step.")

procedure("Procedure 3: Fainting", "lying", "A student feels dizzy during flag ceremony — and faints.",
    "Procedure three: fainting. The person is on the ground. What now?", "What do people usually do wrong when someone faints?", "The person lying flat — position is the key idea here.")
step("Fainting", 1, 3, "LAY the person FLAT on the back, on the ground or floor.", "lying",
    "Step one: lay the person flat on their back. Flat — not sitting, not carried.", "Why flat, and not on a chair?", "The flat position — blood can reach the brain evenly.")
step("Fainting", 2, 3, "ELEVATE the legs, and LOOSEN tight clothing (collar, belt, tie).", "legsup",
    "Step two: raise the legs a little, and loosen anything tight — collar, belt, tie.", "How do raised legs help a fainted person?", "The legs on the pillow and the loosened collar — both moves help blood flow.")
step("Fainting", 3, 3, "Keep the person lying down until FULLY recovered. If the person does not recover quickly, SEEK HELP.", "helpflag",
    "Step three: keep them lying down until fully recovered — and get help if recovery is slow.", "When must you call for help instead of waiting?", "The flag again — slow recovery means professional help.")
content("Fainting — The DON'Ts", "donts", [
    "✘ NO shaking or slapping to “wake” the person",
    "✘ NO food or drink while the person is still groggy",
    "✘ NO carrying the person while unconscious",
    "✔ YES: flat, legs up, loosen clothing, wait for full recovery"],
    "The don'ts for fainting. A groggy person given a drink can choke. Shaking helps nothing.", "Why is a drink dangerous for a groggy person?", "The crossed-out items — flat and patient is the correct way.",
    write="Fainting: lay flat, elevate legs, loosen clothing. No food or drink until fully recovered.")
check("Fainting Response", "A student faints during flag ceremony. What should you do?",
    ["A. Shake his shoulders and slap his cheeks", "B. Sit him on a chair and give a soft drink", "C. Lay him flat, elevate his legs, loosen tight clothing", "D. Carry him to the clinic while unconscious"],
    "Remember the procedure. Choose the full correct response.", "Which letter matches our three steps?", "Option C — flat, legs elevated, clothing loosened.")

procedure("Procedure 4: Nosebleed", "forward", "A nose starts bleeding during a basketball game on a hot afternoon.",
    "Procedure four: nosebleed — the procedure where the home habit is exactly backwards.", "What does your family say to do for a nosebleed?", "The leaning head — watch its direction carefully.")
step("Nosebleed", 1, 3, "SIT the person down. Sitting — not lying down, not standing.", "rest",
    "Step one: sit the person down. Sitting keeps the head above the heart.", "Why sitting, not lying flat?", "The seated position — head up, calm down.")
step("Nosebleed", 2, 3, "Lean FORWARD — never back. Let the blood flow out, not down the throat.", "forward",
    "Step two — the most important slide today: lean FORWARD. Never back. Leaning back sends blood down the throat.", "Forward or back? Say it with me.", "The arrow pointing forward — burn this direction into memory.",
    write="Nosebleed: sit, lean FORWARD (never back), pinch the soft part of the nose.")
step("Nosebleed", 3, 3, "PINCH the soft part of the nose for about 10 minutes. Breathe through the mouth. Still bleeding after ~20 minutes? SEEK HELP.", "pinch",
    "Step three: pinch the soft part — the soft part, below the bone — for about ten minutes. Breathe through the mouth.", "Show me on your own nose: where is the soft part?", "The pinching fingers — soft part, about ten minutes.")
content("Myth vs Fact: Nosebleed", "forward", [
    "MYTH ✘ “Lean your head back so the blood stops.”",
    "FACT ✔ Leaning back only hides the blood — it flows down the throat and can make the person vomit or choke.",
    "FACT ✔ Lean forward and pinch — the bleeding really stops."],
    "Myth versus fact. The myth feels right because the blood disappears — into the throat. The fact actually stops it.", "Why does the myth fool people?", "The FACT lines — forward and pinch is the real stop.")
check("Nosebleed Action", "Your classmate's nose is bleeding. What is the correct first aid?",
    ["A. Sit down, lean the head back, and wait", "B. Lie flat and blow the nose hard", "C. Sit down, lean forward, and pinch the soft part of the nose", "D. Stand up and tilt the head to one side"],
    "This is the exact misconception we corrected. Choose carefully.", "Which letter — forward or back?", "Option C — sit, lean forward, pinch the soft part.")

procedure("Procedure 5: Sprain", "ankle", "A player lands badly after a rebound and cannot put weight on one ankle.",
    "Procedure five: sprain — a twisted ankle from sports, like our recall bridge.", "Which P are we mostly serving here?", "The swollen ankle — rest is the first medicine.")
step("Sprain", 1, 3, "REST the injured part. Stop the activity — no “playing through” a sprain.", "rest",
    "Step one: rest. Stop the game for that ankle. Playing on makes the injury worse.", "Why is 'just one more play' a bad idea?", "The seated player — the activity stops now.")
step("Sprain", 2, 3, "Apply a COLD PACK on the injured part, and ELEVATE it. Avoid putting weight on it.", "coldpack",
    "Step two: cold pack on the ankle, raise it up, and keep weight off it.", "What does the cold do for the swelling?", "The cold pack with snowflakes — cold plus elevation fights swelling.")
step("Sprain", 3, 3, "SEEK HELP if the pain or swelling is severe, or the person cannot move the part.", "helpflag",
    "Step three: severe pain or swelling is a clinic case — seek help.", "Which signs tell us a sprain is severe?", "The flag — severe means professional care.",
    write="Sprain: REST the part · COLD PACK · ELEVATE · seek help if severe.")
check("Sprain Decision", "A player twists an ankle but says, “I can still play!” What is the correct first aid?",
    ["A. Let him finish the game, then rest", "B. Rest the ankle, apply a cold pack, and elevate it", "C. Massage the ankle hard to loosen it", "D. Wrap it tightly and put full weight on it"],
    "The player wants to keep playing. What does first aid say?", "Which letter protects the ankle?", "Option B — rest, cold pack, elevate. Playing on worsens a sprain.")
content("When Is It Beyond First Aid?", "helpflag", [
    "Call an adult / professional right away when:",
    "• Bleeding does not stop after pressure",
    "• A burn is large, or on the face/hands",
    "• A fainted person does not recover quickly",
    "• A nosebleed lasts beyond about 20 minutes",
    "• Pain or swelling is severe"],
    "First aid has limits. These five signals mean: beyond first aid — an adult or professional must take over.", "Which signal matches the procedure you practiced?", "Each line — one per condition we learned.",
    write="Beyond first aid? Call an adult or professional — that IS part of first aid.")
content("Procedure Map — All Five on One Page", "checklist", [
    "BLEEDING: press → elevate → keep pressure → seek help",
    "BURNS: cool running water → remove tight items → cover loosely",
    "FAINTING: lay flat → legs up + loosen → wait for full recovery",
    "NOSEBLEED: sit → lean FORWARD → pinch soft part ~10 min",
    "SPRAIN: rest → cold pack + elevate → help if severe"],
    "The whole session on one page. Read each line with your step strip — they must match.", "Which line is your pair's Card B scenario?", "Your line — memorize its arrows before practice.", bsize=25)
content("Guided Practice — Setup (Card B)", "props", [
    "Work in PAIRS. Draw ONE Card B scenario.",
    "Partner A performs the procedure (no real pressure on “injuries”).",
    "Partner B checks every step against the step strip, then you SWAP."],
    "Now you perform. Pairs draw one scenario card. One performs, one checks against the strip — then swap.", "What does the checker hold in their hand?", "The kit props and the strips — your tools for practice.")
content("Card B — The Five Scenarios", "wordbank", [
    "1. BLEEDING — a finger cut on a can lid in the canteen",
    "2. BURN — newly boiled water spilled on a forearm",
    "3. FAINTING — a student faints during flag ceremony",
    "4. NOSEBLEED — a nosebleed during a basketball game",
    "5. SPRAIN — a bad landing after a rebound"],
    "Five cards, five conditions — the same five we demonstrated.", "Which card does your pair hope to draw?", "Find your scenario number — that is your performance task.")
big("Expected Output — Partner Checklist", "checklist", "Every step in order ✔ · Strip used while checking ✔ · Helper calm and reassuring ✔",
    "A finished performance has all steps in order, the strip used for checking, and a calm, reassuring helper.", "What will I look for as I walk around?", "The three checks — steps, strip, calm.")
s = prs.slides.add_slide(BLANK); bg_fill(s, CHK)
tf = tb(s, 0.5, 0.3, 12.3, 1.0); para(tf, "EXIT CHECK — Session 2", 36, RED, bold=True, first=True, space_after=0)
tf = tb(s, 0.5, 1.5, 12.3, 4.8)
para(tf, "1. Write the four bleeding steps in correct order.", 28, DARK, first=True, space_after=14)
para(tf, "2. A classmate's nose is bleeding. Write the correct actions.", 28, DARK, space_after=14)
para(tf, "3. Name one burn DON'T — and the correct action instead.", 28, DARK, space_after=0)
pic(s, "exit", 10.3, 4.6, 2.2)
notes(s, "Three exit items, in your notebook. Missed conditions get re-demonstrated at the start of Week 2.", "Use your step strips — this check is about order, not memory tricks.", "Item 1 — the bleeding order is the one I watch most.")
content("Week 1 Wrap-Up", "coast", [
    "You can now: define first aid · say the 3 P's · name the principles · perform five procedures.",
    "Week 2: competency 6 continues — then road and WATER SAFETY.",
    "Bislig is a coastal city: our own beaches and rivers will be our classroom examples."],
    "Week 1 complete. Next week we continue — and because Bislig is a coastal city, water safety will use our own beaches and rivers.", "Which procedure do you want to practice more in Week 2?", "The coast — a first look at where Week 2 will take us.")
s = prs.slides.add_slide(BLANK); bg_fill(s, BG)
tf = tb(s, 0.5, 0.4, 12.3, 1.0); para(tf, "References", 36, NAVY, bold=True, first=True, space_after=0)
tf = tb(s, 0.5, 1.6, 12.3, 5.4)
for i, r in enumerate([
    "DepEd. Budget of Work for Learning Competencies — MAPEH Grade 7, Term 3 (Competency 6, PE and Health).",
    "DepEd. Lesson Exemplar for PE and Health Grade 7, Quarter 4, Lesson 1 (Weeks 1–2), SY 2024–2025.",
    "Philippine Red Cross. First Aid Manual, Version 5 (Revised February 2020).",
    "Mayo Clinic. First aid guides — burns, nosebleeds, fainting, bleeding, sprains (mayoclinic.org/first-aid)."]):
    para(tf, "•  " + r, 24, DARK, first=(i == 0), space_after=12)
notes(s, "Our sources: the DepEd exemplar line and the Philippine Red Cross manual, with Mayo Clinic guides.", "Questions about sources? See me after class.", "The Red Cross manual line — our quotable first aid source.")

prs.save(f"{BASE}/lesson-ppt-weekly.pptx")
print("slides:", len(prs.slides.__iter__.__self__._sldIdLst))
