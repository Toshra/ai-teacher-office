#!/usr/bin/env python3
"""Grade 7 MAPEH Term 3 Week 2 deck (>=75 slides).
Rules: every text run >=24pt; SAY/ASK/POINT AT notes on every slide;
WRITE THIS strips on content slides; original shape-built visuals only;
both standards verbatim on the standards slide."""
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

BASE = '/home/hatch/workspace/teacher-office-trial/mapeh7-term3-week2-music-arts'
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

def title(s, txt, color=NAVY):
    text(s, 0.6, 0.25, 12.1, 1.0, txt, 34, True, color)

def strip(s, txt):
    box(s, 0, 6.85, 13.333, 0.65, STRIP)
    text(s, 0.4, 6.97, 12.6, 0.5, "WRITE THIS:  " + txt, 24, True, DARK)

_notes_count = [0]
def notes(s, say, ask, point, extra=""):
    _notes_count[0] += 1
    n = s.notes_slide.notes_text_frame
    route = "" if _notes_count[0] == 1 else "\nNON-READER ROUTE: Read the prompt and the WRITE THIS strip aloud. Learners who cannot yet read may answer orally or through a pair scribe - same scoring."
    n.text = f"SAY: {say}\nASK: {ask}\nPOINT AT: {point}" + (f"\n{extra}" if extra else "") + route

BR=[0]
def content(sess, ttl, bullets, visual, write, say, ask, point, vlabel=None, bridge=None):
    """Standard content slide: bullets left, visual panel right."""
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

def lens_slide(sess, work, rows, write, say, ask):
    """Four-lens table slide: rows = 4 lenses."""
    s = slide()
    text(s, 0.6, 0.12, 12.1, 0.5, f"Session {sess} · Four Lenses", 24, True, TEAL)
    text(s, 0.6, 0.62, 12.1, 0.9, f"Four lenses: {work}", 34, True, NAVY)
    y = 1.62
    labels = ["1 · Medium & materials", "2 · Performance styles & techniques",
              "3 · Visual elements & symbolism", "4 · Cultural & historical context"]
    for lab, val in zip(labels, rows):
        box(s, 0.7, y, 4.1, 1.1, TEAL)
        text(s, 0.85, y + 0.12, 3.9, 0.95, lab, 24, True, WHITE)
        box(s, 4.9, y, 7.7, 1.1, SAND)
        text(s, 5.1, y + 0.12, 7.4, 0.95, val, 24, False, DARK)
        y += 1.28
    if write: strip(s, write)
    notes(s, say, ask, "Point at each lens row as you read it — left label, then the fact.", CREDIT)
    return s

# ================= WEEK 2 SLIDES =================
COMP = "Explain how relevant customs, principles, beliefs, traditions, and/or ideas from the different countries in Southeast Asia influenced the concepts, processes, techniques, and/or practices used in the integrative arts of Southeast Asian countries."
# ---- Opening
s = slide(NAVY)
text(s, 0.8, 1.0, 11.7, 1.5, "The Partner Forms", 48, True, GOLD, PP_ALIGN.CENTER)
text(s, 0.8, 2.4, 11.7, 1.0, "Hát Bội · Ramakien · Carillo · Sinulog", 32, True, WHITE, PP_ALIGN.CENTER)
text(s, 0.8, 3.8, 11.7, 1.2, "Grade 7 MAPEH · Music and Arts · Term 3, Week 2", 26, False, LBLUE, PP_ALIGN.CENTER)
for i, lbl in enumerate(["HÁT BỘI\nVietnam", "RAMAKIEN\nThailand", "CARILLO\nPhilippines", "SINULOG\nPhilippines"]):
    box(s, 0.9 + i * 3.1, 5.3, 2.7, 1.2, TEAL)
    text(s, 1.0 + i * 3.1, 5.45, 2.5, 1.0, lbl, 24, True, WHITE, PP_ALIGN.CENTER)
notes(s, "Last week we studied four forms with the teacher. This week, YOUR groups research the four partner forms and present them.",
      "Which Week 1 form do you remember best?", "Point at each of the four tiles as you name them.")

s = slide()
title(s, "Our standards (read them with me)")
text(s, 0.7, 1.4, 11.9, 2.2, "CONTENT STANDARD:\nThe learners demonstrate understanding of the interrelationships among integrative Music and Arts of the Philippines and selected Southeast Asian countries.", 26, True, NAVY)
text(s, 0.7, 3.9, 11.9, 2.6, "PERFORMANCE STANDARD:\nThe learners integrate their informed understanding of the customs and traditions of the Philippines and selected Southeast Asian countries using relevant conventional, contemporary, and/or emerging concepts, processes, and/or practices in Music and Arts.", 26, True, PURPLE)
strip(s, "Standards: SEA art links; customs in our work.")
notes(s, "Two promises: we understand how the arts of our region connect, and we use customs and traditions in work of our own — this week, your group presentation.",
      "What will your group DO this week to show the performance standard?", "Point at the content standard, then the performance standard.", CREDIT)

content(1, "Our competency this week (same as Week 1)",
        ["Explain HOW customs, principles, beliefs, traditions, and ideas of SEA countries influenced their integrative arts.",
         "Key word: INFLUENCED — a belief goes in, the art comes out shaped by it.",
         "Your group's closing line must name the belief AND the shaping."],
        TEAL, "Competency: explain how customs influenced SEA arts.",
        "Same competency as Week 1. New job: this time YOU find the influence, from your source card.",
        "What is the difference between listing facts and explaining influence?", "Point at the word INFLUENCED, then at the closing-line bullet.",
        bridge="Ipasabot sa Bisaya: 'unsa nga pagtuo o kostumbre ang nakapausab sa porma sa art.' (Explain in Bisaya: which belief or custom changed the shape of the art.)")

content(1, "The swap: Week 1 forms get partners",
        ["Musical play: Komedya (PH) → Hát Bội (Vietnam).",
         "Epic: Biag ni Lam-Ang (PH) → Ramakien (Thailand).",
         "Shadow puppetry: Wayang Kulit (Indonesia) → Carillo (PH).",
         "Festival: Thingyan (Myanmar) → Sinulog (PH)."],
        GOLD, "Four pairs complete: plays, epics, puppets, festivals.",
        "Every Week 1 category gets its partner form. Your group owns ONE partner form.",
        "Which partner form is from our own country? (Two: Carillo and Sinulog.)", "Point at each pair line as you read it.",
        bridge="Partner = 'kapares' — the other half of the pair.")

content(1, "What is integrative art? (recall)",
        ["Integrative art, also called interdisciplinary art, blends two or more separate art forms into one whole.",
         "It can combine painting, sculpture, and architecture.",
         "Or performance forms: dance, music, and theater."],
        RED, "Integrative art blends two or more art forms into one whole.",
        "Recall the DepEd definition from Week 1. All four partner forms blend arts — your job is to show the blend with the lenses.",
        "In Sinulog, which arts blend? (Dance, music, costume art, prayer.)", "Point at each line of the definition.")

content(1, "The four lenses — our analysis tool (recall)",
        ["Lens 1 · Medium & materials — what it is made of.",
         "Lens 2 · Performance styles & techniques — how it is done.",
         "Lens 3 · Visual elements & symbolism — what colors and designs mean.",
         "Lens 4 · Cultural & historical context — the beliefs and history inside it."],
        PURPLE, "Four lenses: medium, performance, symbolism, context.",
        "Same four lenses as Week 1. Learn them once, use them on every form.",
        "Which lens asks what a face color means? (Lens 3.)", "Point at the four lens lines in order.")

for ttl, bl, wr, say, ask in [
    ("Lens 1 · Medium & materials", ["Ask: what is it made of? What carries the art?", "Hát Bội: voice, costumes, face paint.", "Carillo: cardboard, screen, lamp light."], "Lens 1 asks: what is it made of?", "Medium is a plain word for what the art is made of and how it reaches us.", "What carries the carillo show? (Cardboard figures and light.)"),
    ("Lens 2 · Performance styles & techniques", ["Ask: how is it performed?", "Khon: masked dancers who do not speak; narrators chant.", "Sinulog: a set dance step, repeated in a parade."], "Lens 2 asks: how is it performed?", "Technique is the special way of doing it, learned and passed down.", "Who speaks in Khon — dancers or narrators? (Narrators.)"),
    ("Lens 3 · Visual elements & symbolism", ["Ask: what do colors, designs, and movements MEAN?", "Hát Bội: red face = loyal and brave.", "Sinulog: the step itself copies a river."], "Lens 3 asks: what do the colors and designs mean?", "Symbolism means a color or movement stands for an idea.", "A green face in Hát Bội means what? (Disloyal.)"),
    ("Lens 4 · Cultural & historical context", ["Ask: what did the people believe? What was happening then?", "This lens explains WHY the art looks and sounds that way.", "It is where our competency lives."], "Lens 4 asks: what beliefs and history shaped this?", "Context is the world around the art: beliefs, customs, history.", "Why does Sinulog honor the Santo Niño? (Faith of the people.)"),
]:
    content(1, ttl, bl, TEAL, wr, say, ask, "Point at each bullet as you read it.",
            bridge="Lens = 'panglantaw' — a way of looking at one part at a time.")

content(1, "How our research works (no internet needed)",
        ["Each group gets ONE printed source card with all the facts.",
         "Step 1: I read the card aloud. Everyone listens and follows.",
         "Step 2: Your group fills the four-lens research sheet.",
         "Step 3: Only card facts count — no invented facts."],
        TEAL, "Research = source card + four lenses. No internet needed.",
        "Demo-first: I read aloud, you follow with your eyes or ears. Then your group hunts the lens facts on the card.",
        "Where do all our facts come from this week? (The source card.)", "Point at the three steps in order.",
        bridge="Source card = 'kard nga tinubdan sa impormasyon' — the card where the facts come from.")

content(1, "Group roles — everyone has a job",
        ["READER — checks facts against the card.",
         "SCRIBE — writes on the sheet and cartolina.",
         "ARTIST — draws and letters.",
         "SPEAKER-LEADER — opens and closes the talk.",
         "TIMEKEEPER — watches the clock."],
        GOLD, "Roles: Reader, Scribe, Artist, Speaker, Timekeeper.",
        "Five roles, so nobody just watches. If reading is hard for you, be the Artist, Timekeeper, or demo Speaker — every role counts.",
        "Which role fits you best? Tell your group.", "Point at each role as you name it.")

# ---- Hát Bội (teacher demo form)
content(1, "HÁT BỘI — Vietnam's musical play (my demo)",
        ["Hát Bội (also called tuồng) is Vietnam's classical opera.",
         "Singing + dance + music in ONE play — integrative art.",
         "It was influenced by Chinese opera.",
         "It grew from folk art to the royal court, and plays at village temple festivals."],
        RED, "Hát Bội: Vietnam's opera; singing, dance, music in one.",
        "Watch me first. I will fill Hát Bội's four lenses from Card A, thinking aloud. Then your group does the same for your form.",
        "Which arts blend in Hát Bội? (Singing, dance, music, costume art.)", "Point at the blend line, then the court/festival line.",
        bridge="Classical = 'karaang porma nga ginarespeto' — an old, respected form.")

lens_slide(1, "Hát Bội (teacher demo)",
           ["Voice and music ensemble; elaborate costumes; face paint.",
            "Stylized singing and dance — set, patterned movements.",
            "Face colors: red = loyal and brave; green = disloyal; striped = hot-tempered.",
            "Chinese opera influence; court and temple festivals; loyalty and duty."],
           "Hát Bội lenses: paint + stylized moves; loyalty stories.",
           "This is the demo. Notice: every fact came from Card A. Your group's lens slide must work the same way.",
           "Which lens is the face-color row? (Lens 3.)")

content(1, "Hát Bội — read the face",
        ["RED face — dignified, brave, loyal.",
         "GREEN face — disloyal.",
         "STRIPED face — hot-tempered.",
         "GOLD — gods and fairies.",
         "Known before he sings!"],
        GOLD, "Face paint tells the character: red loyal, green disloyal.",
        "In Komedya we read the costume. In Hát Bội we read the FACE. Same lens 3 idea, new place.",
        "A hero enters with a red face. What do we know? (He is loyal and brave.)", "Point at each color line.")

content(1, "Hát Bội — the influence line (demo)",
        ["Belief: loyalty to the king and love of country (patriotic duty).",
         "Shaping: the stories praise loyal heroes; good wins over evil.",
         "Closing line: 'The belief in loyalty shaped Hát Bội: its stories praise loyal heroes.'"],
        PURPLE, "Influence = belief named + how it shaped the form.",
        "Every group's cartolina ends with this line. Copy the pattern, change the form.",
        "What two parts must the line have? (The belief, and how it shaped the form.)", "Point at the belief line, then the shaping line, then the closing line.",
        bridge="Influence = 'impluwensya' — how one thing shapes another.")

# ---- Ramakien
content(1, "RAMAKIEN — Thailand's national epic",
        ["The Ramakien is Thailand's version of the Indian Ramayana.",
         "Hero: Phra Ram (Rama), a good prince.",
         "Enemy: Thotsakan, the ten-faced demon king.",
         "Helper: Hanuman, the white monkey warrior."],
        TEAL, "Ramakien: Thailand's Ramayana; Rama vs Thotsakan.",
        "Group 2's form. An epic is a long hero story. Thailand took the Ramayana and made it Thai.",
        "Who is the hero? Who is the enemy?", "Point at the three character lines.",
        bridge="Epic = 'taas nga sugilanon sa bayani' — a long story about a hero.")

content(1, "Ramakien — the story in four beats",
        ["1 · Thotsakan takes Sida, Phra Ram's wife, to his city.",
         "2 · Phra Ram seeks help; Hanuman joins him.",
         "3 · A great war is fought — good against evil.",
         "4 · Good wins. Duty and loyalty are honored."],
        GREEN, "Ramakien story: Sida taken; war; good wins.",
        "Four beats only. The full epic is very long — murals of it cover the walls of Wat Phra Kaew in Bangkok.",
        "What values win at the end? (Loyalty and duty.)", "Point at the four beats in order.")

lens_slide(1, "Ramakien",
           ["Written epic verse; Khon masks and costumes; temple murals.",
            "Khon masked dance-drama; narrators chant, dancers do not speak; piphat music.",
            "Phra Ram = good and duty; ten-faced Thotsakan = evil power; Hanuman = loyal helper.",
            "From India's Ramayana, remade Thai; national epic; Rama I version, 1797."],
           "Ramakien lenses: epic + Khon masks; good over evil.",
           "Group 2: your card has every fact on this slide. Find each one on Card B.",
           "Which lens tells us the year 1797? (Lens 4.)")

content(1, "Ramakien on stage: Khon",
        ["Khon is the masked dance-drama that performs the Ramakien.",
         "Dancers wear masks and do NOT speak.",
         "Narrators chant the story; a piphat ensemble plays.",
         "Week 1 link: we met Khon with the Ramakien — now it is yours."],
        GOLD, "Khon performs the Ramakien: masks on, narrators chant.",
        "Remember Week 1's khon slide. This week Group 2 owns the whole story.",
        "Why don't the dancers speak? (The narrators chant for them.)", "Point at the narrator line.")

# ---- Carillo
content(1, "CARILLO — our own shadow play (Philippines)",
        ["Carillo is the Philippines' shadow puppetry — wayang's partner.",
         "From the time of Spanish rule in the Philippines.",
         "Its name comes from carrillo, the small cart that carried the show.",
         "First recorded carillo: 1879, Quiapo, Manila."],
        DARK, "Carillo: Philippine shadow play; small cart; 1879 Quiapo.",
        "Group 3's form is OURS. Before movies existed, this was the show that came to town — on a small cart.",
        "What carried the carillo show from place to place? (A small cart.)", "Point at the name line, then the 1879 line.",
        bridge="Shadow = 'anino'; puppet = 'manyika nga ginapalihok'.")

content(1, "Carillo — how the show works",
        ["Figures are cut from CARDBOARD, fixed on sticks.",
         "They move behind a white cloth screen, lit by a candle or lamp.",
         "The audience watches only the SHADOWS.",
         "One performer moves the figures and gives them voices, with narration and music."],
        TEAL, "Carillo: cardboard + sticks + screen + lamp = shadows.",
        "José Rizal himself staged a carillo with carton and a stick. Simple materials, strong magic.",
        "What does the audience actually see? (Shadows on the screen.)", "Point at the screen line, then the shadow line.")

lens_slide(1, "Carillo",
           ["Cardboard figures on sticks; white cloth screen; candle or lamp.",
            "One performer moves and voices the figures; narration and music; awit/korido stories.",
            "Black shadow shapes on a lit screen; heroes and villains known by shape and voice.",
            "Spanish colonial period; town fiestas and harvest nights; fun before cinema."],
           "Carillo lenses: cardboard shadows; fiesta nights.",
           "Group 3: compare this with Week 1's wayang lens slide — same family, different materials and stories.",
           "Which lens is the fiesta-nights row? (Lens 4.)")

content(1, "Partners compared: Carillo vs Wayang Kulit",
        ["BOTH: figures, a screen, light, shadows, a storyteller.",
         "CARILLO: cardboard figures; Filipino stories (awit, korido, saints).",
         "WAYANG: leather puppets; Hindu epics; gamelan orchestra.",
         "Same family of art — different homes, different stories."],
        PURPLE, "Carillo = cardboard + PH stories; wayang = leather + epics.",
        "This comparison is a favorite test idea. Materials and stories: that is the difference.",
        "Name one thing that is the SAME, and one that is DIFFERENT.", "Point at the BOTH line, then at each form's line.")

# ---- Sinulog
content(1, "SINULOG — Cebu's festival (Philippines)",
        ["Sinulog honors the Santo Niño (the Child Jesus) in Cebu City.",
         "It is held every January.",
         "Dancers carry the Santo Niño image or candles.",
         "The chant is 'Pit Señor!' — the dance is a prayer-offering (halad)."],
        RED, "Sinulog: Cebu, January, for the Santo Niño. Pit Señor!",
        "Group 4's form is close to home — Cebu is our neighbor in the Visayas. Many of you have seen Sinulog on TV or in person.",
        "Who does Sinulog honor? (The Santo Niño.)", "Point at the honor line, then the chant line.",
        bridge="Halad = offering; 'Pit Señor' is a Bisaya prayer call — 'Sangpit sa Señor.'")

content(1, "Sinulog — the step that copies a river",
        ["The step: TWO steps forward, ONE step back.",
         "It copies the SULOG — the current of the Pahina River.",
         "Sinulog comes from the word sulog.",
         "Stand up: let us try the step together — forward, forward, back."],
        GOLD, "Sinulog step: 2 forward, 1 back — like the river current.",
        "Movement break — this class learns by moving. Everyone stands; we do the step slowly, three times.",
        "What does the step copy? (The river current.)", "Point at the step line; demo the step as you say it.")

lens_slide(1, "Sinulog",
           ["Dance, drums, costumes; Santo Niño image and candles.",
            "Street parade and ritual dance; two steps forward, one step back; 'Pit Señor!' chant.",
            "The step copies the river current (sulog) — the dance itself is the symbol of the offering.",
            "Honors the Santo Niño, Cebu, every January; old dance; first parade 20 Jan 1980."],
           "Sinulog lenses: river step; faith offering; 1980 parade.",
           "Group 4: the step IS your lens 3. Be ready to demo it in your presentation.",
           "Which lens is the 1980 row? (Lens 4.)")

content(1, "Sinulog — old dance, young parade",
        ["The DANCE is old: first a native ritual dance.",
         "Later, the same dance was offered to the Santo Niño.",
         "The PARADE is young: first festival parade, 20 January 1980.",
         "Organized by David S. Odilao Jr.",
         "Ati-Atihan is the elder kin."],
        TEAL, "Dance = old. First parade = 20 Jan 1980. Ati-Atihan = older kin.",
        "Careful — this is the trap fact of the week. 1980 is the first PARADE, not the birth of the dance.",
        "What began in 1980 — the dance or the parade? (The parade.)", "Point at the dance line, then the parade line.")

content(1, "Word bank — say them with me",
        ["STYLIZED — done in a set, patterned way.",
         "EPIC — a long hero story.",
         "MURALS — big paintings on walls.",
         "HALAD — an offering given with prayer.",
         "PATRIOTIC DUTY — love of country."],
        GREEN, "Words: stylized, epic, murals, halad, patriotic duty.",
        "Five words. Say each one after me, then hear the plain meaning. These words are on the quiz and the test.",
        "Which word means 'big paintings on walls'? (Murals.)", "Point at each word as the class repeats it.",
        bridge="Murals = 'dagkong dibuho sa bongbong' — big pictures on a wall.")

check(1, "Quick check — Session 1",
      ["1 · Hát Bội is from which country? What do we read on the faces?",
       "2 · Name the Ramakien hero and the demon king.",
       "3 · Carillo figures are made of what? Wayang figures are made of what?",
       "4 · What does the sinulog step copy?"],
      "Check answers: faces · Rama/Thotsakan · cardboard · river.",
      "Answers aloud first, chorus style, then everyone writes or dictates to a partner.")

content(1, "Exit check — Session 1",
        ["Say or write: 'My form is ____.'",
         "Then: 'One belief inside it is ____.'",
         "Oral answers and partner-scribed answers count the same.",
         "Tomorrow: we build the cartolina presentation."],
        PURPLE, "Exit: my form + one belief inside it.",
        "Two points: one for the form, one for a true belief inside it. I will read the prompts aloud.",
        "Tell your seatmate your two lines now.", "Point at the two sentence frames.")

# ================= SESSION 2 =================
divider(2, "Build and Rehearse", "Cartolina up · roles on · timer ready",
        "Session 2. Today your group builds the presentation and rehearses it to 5 minutes.",
        "What did your group finish in Session 1? (The four-lens research sheet.)")

content(2, "Recall — your research sheet is your script",
        ["Your four lenses are already filled from the card.",
         "Today we MOVE them onto the cartolina — we do not start over.",
         "If a lens box is empty, tell me in the first 5 minutes."],
        TEAL, "Build from the research sheet — do not start over.",
        "Groups with an empty lens get a guided re-read of their card with me, first 5 minutes.",
        "Hold up your sheet: which lens is your strongest?", "Point at the research-sheet line.")

content(2, "The cartolina layout (copy my demo)",
        ["TOP: form name + country + category, big letters.",
         "MIDDLE: four lens boxes — one per lens.",
         "BOTTOM: the influence line, in a frame.",
         "Add ONE drawing or symbol, with its meaning in one line."],
        GOLD, "Layout: title top, 4 lens boxes, influence line bottom.",
        "Watch my demo cartolina first. Copy the LAYOUT, not my words — your form, your facts.",
        "Where does the influence line go? (Bottom, in a frame.)", "Point at top, middle, bottom as you name them.")

content(2, "Lens box rules — short and true",
        ["Each box: 1–2 short lines. Only card facts.",
         "Do NOT copy the whole card — choose the strongest fact.",
         "Big letters: the back row must read your cartolina.",
         "Scribe writes; Reader checks every line against the card."],
        RED, "Lens boxes: short, true, big letters, card facts only.",
        "Copying the whole card is the week's biggest mistake. Choose, do not dump.",
        "Who checks each line against the card? (The Reader.)", "Point at the Reader line.")

FORMS2 = [
    ("Hát Bội — your lens facts (Group 1)", ["L1: voice, ensemble, costumes, face paint.", "L2: stylized singing and dance.", "L3: red = loyal/brave; green = disloyal.", "L4: Chinese opera roots; court + temple festivals; loyalty."], RED),
    ("Ramakien — your lens facts (Group 2)", ["L1: epic verse; Khon masks; temple murals.", "L2: Khon dance-drama; narrators chant; piphat.", "L3: Rama = duty; ten-faced king = evil; Hanuman = helper.", "L4: Thai Ramayana; national epic; 1797 version."], TEAL),
    ("Carillo — your lens facts (Group 3)", ["L1: cardboard, sticks, screen, lamp.", "L2: one performer voices all; awit/korido stories.", "L3: shadow shapes; heroes known by shape and voice.", "L4: Spanish period; fiesta nights; before cinema."], DARK),
    ("Sinulog — your lens facts (Group 4)", ["L1: dance, drums, costumes, Santo Niño image.", "L2: parade; 2 forward, 1 back; 'Pit Señor!'", "L3: the step copies the river current.", "L4: Cebu, January; old dance; first parade 1980."], GOLD),
]
for ttl, bl, col in FORMS2:
    content(2, ttl, bl, col, ttl.split('—')[0].strip() + ": four lens facts ready.",
            "Your group's checklist. If a fact is not on your card, it does not go on the cartolina.",
            "Read your four facts aloud inside your group now.", "Point at each lens line.")

content(2, "Build time — 22 minutes, standing work",
        ["Minute 0–5: title + four empty boxes drawn.",
         "Minute 5–17: Scribe writes, Artist draws, Reader checks.",
         "Minute 17–22: influence line framed at the bottom.",
         "I will call the minutes. Keep moving."],
        TEAL, "Build in 22 minutes: boxes, facts, influence line.",
        "Standing at your group tables is fine — building is movement work. Timer is on the board.",
        "What must be done by minute 5? (Title and four boxes.)", "Point at the three time blocks.")

content(2, "Rehearse — every member speaks",
        ["Stand in presentation order. Speaker-leader opens.",
         "Each member owns at least one lens box.",
         "Timekeeper starts the timer at the first word.",
         "Too long? Cut words, not lenses."],
        GREEN, "Rehearse standing; everyone speaks; 5 minutes only.",
        "If reading your box is hard, say it from memory or with your partner's cue card — speaking the fact is what counts.",
        "Who starts the timer, and when? (Timekeeper, at the first word.)", "Point at the timer line.",
        bridge="Rehearse = 'praktis' — practice before the real presentation.")

content(2, "The 5-minute talk — a working shape",
        ["Minute 1: name, country, category.",
         "Minutes 2–4: the four lenses, one per member.",
         "Minute 5: the influence line + 'Thank you.'",
         "Sinulog group: demo the step inside your lens 3."],
        PURPLE, "Talk shape: 1 name it, 2–4 lenses, 5 influence line.",
        "This shape fits every group. Follow it and the 5 minutes take care of themselves.",
        "What happens in minute 5? (The influence line.)", "Point at the three time lines.")

content(2, "Peer check — swap and tick",
        ["Swap cartolinas with the next group for 3 minutes.",
         "Tick: 4 lens boxes? Facts match the card? Influence line present?",
         "One kind fix-it note per group — write it on a sticky note.",
         "Fix your fix-it in the last minutes today."],
        GOLD, "Peer check: 4 boxes, true facts, influence line.",
        "Checkers: read the boxes aloud to your group if needed. Ticking is listening work too.",
        "What three things do you tick? (Boxes, facts, influence line.)", "Point at the tick line.")

content(2, "Influence line practice — say yours aloud",
        ["Frame: 'The custom/belief of ____ shaped this form by ____.'",
         "Weak: 'Sinulog is fun and colorful.' (No belief, no shaping.)",
         "Strong: 'Faith in the Santo Niño shaped Sinulog: the dance became a prayer-offering.'",
         "Every group reads its line to me before you sit down."],
        RED, "Influence line: belief + how it shaped the form.",
        "This line is worth its own rubric criterion. Weak lines name no belief — fix them now, not tomorrow.",
        "What is missing in the weak line? (The belief and the shaping.)", "Point at the weak line, then the strong line.",
        bridge="Shaped = 'nakaporma' — the belief gave the form its shape.")

check(2, "Quick check — Session 2",
      ["1 · Show me: where is your influence line on the cartolina?",
       "2 · Which lens fact is your group's strongest? Say it.",
       "3 · Who speaks first in your group? Who speaks last?"],
      "Check: layout done, roles set, line present.",
      "Answers by group, aloud. Point at your cartolina as you answer.")

content(2, "Exit check — Session 2",
        ["Each group reads its influence line aloud — whole class listens.",
         "Scored 0–2: belief named (1) + true shaping link (1).",
         "Tomorrow: presentation day. Bring your cartolina and your voices."],
        PURPLE, "Exit: read your influence line aloud.",
        "I read nothing this time — your line, your voices. Groups present in tomorrow's posted order.",
        "Say your line to the group beside you, one more time.", "Point at the frame line.")

# ================= SESSION 3 =================
divider(3, "Present and Synthesize", "Four groups · 5 minutes each · all lenses on the board",
        "Session 3 — presentation day. Four groups, five minutes each, then we build the big table together.",
        "What is the audience's job today? (Listen, tick the lens checklist, prepare one question.)")

content(3, "Presentation day — the honest clock",
        ["Setup: 2 minutes. Order is posted.",
         "4 groups × 7 minutes = 28 minutes (5 present + 2 questions/move).",
         "Synthesis: 9 minutes. Exit check: 6 minutes. Close: 2 minutes.",
         "The timer is kind but firm: at 5 minutes, finish your line and sit."],
        TEAL, "Clock: 4 × 7 min, synthesis 9, exit 6 — fits 45.",
        "Everyone presents today because the math was planned: four groups only, seven-minute blocks.",
        "How many minutes does your group get to present? (Five, plus two for questions.)", "Point at the 4 × 7 line.")

content(3, "The audience job — listen with the lenses",
        ["Tick each lens on your checklist as you hear it.",
         "Write or remember ONE question for the group.",
         "Questions may be asked aloud; answers may be given by any member.",
         "Checklists may be ticked by a partner — listening is the work."],
        GOLD, "Audience: tick the lenses, prepare one question.",
        "I will read the checklist aloud before Group 1 starts. Partner ticking is allowed and equal.",
        "What do you tick when you hear the materials? (Lens 1.)", "Point at the tick line.",
        bridge="Audience = 'mamiminaw' — the listeners also have a job.")

for i, (ttl, bl, col) in enumerate([
    ("Presenting: HÁT BỘI (Group 1)", ["Vietnam · musical play.", "Listen for: face colors and loyalty.", "Question starters: 'Why red?' 'Where is it performed?'"], RED),
    ("Presenting: RAMAKIEN (Group 2)", ["Thailand · epic, performed as Khon.", "Listen for: Rama, Thotsakan, Hanuman; narrators chant.", "Question starters: 'Why masks?' 'What wins at the end?'"], TEAL),
    ("Presenting: CARILLO (Group 3)", ["Philippines · shadow puppetry.", "Listen for: cardboard, screen, lamp; fiesta nights.", "Question starters: 'Why cardboard?' 'When was it shown?'"], DARK),
    ("Presenting: SINULOG (Group 4)", ["Philippines · festival, Cebu City.", "Listen for: the river step; 1980 first parade.", "Watch for: the step demo in lens 3."], GOLD),
]):
    content(3, ttl, bl, col, ttl.split('(')[0].strip() + "— presenting now.",
            "Group presents. Audience: tick the lenses as you hear them. Two minutes of questions after.",
            "Audience: what is one question you can ask this group?", "Point at the listen-for lines.")

content(3, "Synthesis — the big table on the board",
        ["Four forms across the top; four lenses down the side.",
         "Each cell: the strongest fact the class heard.",
         "Under the table, one line: 'Customs and beliefs shaped every form.'",
         "This table is your review sheet for the test — copy it."],
        PURPLE, "Big table: 4 forms × 4 lenses. Copy it — it is your reviewer.",
        "We build it together from YOUR presentations. I write; you tell me the facts. Non-writers: say the fact aloud, I write it, your partner copies for you.",
        "Which cell was hardest to fill? Why?", "Point at the table shape — across, then down.",
        bridge="Synthesis = 'paghiusa' — putting all the parts together into one picture.")

SYNTH = [
    ("Synthesis — Hát Bội: belief → form", ["Belief: loyalty to the king; love of country.", "Shaping: stories praise loyal heroes; red faces mark the loyal.", "Partner (Week 1): Komedya — colors on costumes there, faces here."], RED),
    ("Synthesis — Ramakien: belief → form", ["Belief: good must win; duty and loyalty matter.", "Shaping: Rama does his duty; the demon king falls; Khon retells it.", "Partner (Week 1): Biag ni Lam-Ang — both are hero epics."], TEAL),
    ("Synthesis — Carillo: custom → form", ["Custom: fiesta nights and harvest gatherings needed a show.", "Shaping: a cheap, traveling shadow show — cardboard, a cart, a lamp.", "Partner (Week 1): Wayang Kulit — leather there, cardboard here."], DARK),
    ("Synthesis — Sinulog: faith → form", ["Belief: devotion to the Santo Niño.", "Shaping: an old river dance became a prayer-offering parade.", "Partner (Week 1): Thingyan — water there, river-step here."], GOLD),
]
for ttl, bl, col in SYNTH:
    content(3, ttl, bl, col, ttl.split(':')[0] + ": belief shaped the form.",
            "Say the shaping line with me. This is the competency, form by form.",
            "In your own words: how did the belief shape this form?", "Point at the belief line, then the shaping line.")

content(3, "The eight forms — our pairs are complete",
        ["Plays: Komedya + Hát Bội.",
         "Epics: Biag ni Lam-Ang + Ramakien.",
         "Shadow puppetry: Wayang Kulit + Carillo.",
         "Festivals: Thingyan + Sinulog.",
         "8 forms · 4 pairs · 4 lenses."],
        TEAL, "8 forms, 4 pairs, 4 lenses — the map is complete.",
        "Copy this map. The summative test walks across all of it — Week 2 forms first, Week 1 as review.",
        "Which pair is fully Philippine? (None — every pair crosses countries except… check: Carillo/Wayang and Sinulog/Thingyan cross; plays and epics too.)", "Point at each pair line.")

content(3, "Recall — fiesta vs festival (Week 1)",
        ["FIESTA: religious, for a patron saint; Mass and procession.",
         "FESTIVAL: religious or secular (not religious); wider themes, larger scale.",
         "Sinulog, Ati-Atihan, Dinagyang: festivals in our lesson.",
         "Carillo was SHOWn at fiestas — a show at a fiesta is not itself a festival."],
        GREEN, "Fiesta = for the saint. Festival = wider and larger.",
        "One recall slide, because the test remembers Week 1 too.",
        "Is Sinulog a fiesta or a festival in our lesson? (A festival.)", "Point at the two definition lines.")

content(3, "Before the test — what to review",
        ["Your big synthesis table (copy is in your notes).",
         "Face colors: red, green, striped, gold.",
         "Trap fact: 1980 = first PARADE, not the first dance.",
         "Materials: carillo cardboard, wayang leather."],
        RED, "Review: big table, face colors, 1980 trap, materials.",
        "The quiz and test read aloud, always. Review the table and the four trap facts and you are ready.",
        "Tell your partner the four trap facts from memory.", "Point at each review line.")

check(3, "Quick check — Session 3",
      ["1 · Name one form that is NOT your group's, and its country.",
       "2 · Say one belief inside that form.",
       "3 · Say how that belief shaped the form."],
      "Check: another form + its belief + the shaping.",
      "This check IS the exit check rehearsal. Aloud first, then written or partner-scribed.")

content(3, "Exit check — Session 3 (scored 0–2)",
        ["'One form (not my own) is ____.'",
         "'A custom/belief shaped it by ____.'",
         "Oral or partner-scribed answers count the same.",
         "1 point: form right. 1 point: shaping right."],
        PURPLE, "Exit: another group's form + how a belief shaped it.",
        "Read the frames aloud with me first. Then answer — speaking, writing, or through your scribe.",
        "Practice your two lines with your partner now.", "Point at the two frames.")

content(3, "Next week — traditions in today's arts",
        ["We ask: where do these old forms live TODAY?",
         "Modern versions keep the tradition — and change it.",
         "Bring one example you have seen: a logo, a costume, a show.",
         "Great work, researchers. Viva! Pit Señor!"],
        GOLD, "Next: old forms in today's arts. Bring one example.",
        "Close the week proudly. Your groups did the real researcher work: card, lenses, cartolina, stage.",
        "What was your group's best moment this week?", "Point at the next-week line.")

s = slide()
title(s, "Watch & Learn (verified lessons)")
text(s, 0.7, 1.5, 11.9, 1.1, "1 · Grade 7 Music & Arts: Contemporary Southeast Asian Art — youtube.com/watch?v=8jEiuL9E8js", 24, True, NAVY)
text(s, 0.7, 2.8, 11.9, 1.1, "2 · Grade 7 MAPEH Music & Arts Term 2 Week 3 | Binanog & Wayang Kulit — youtube.com/watch?v=Tv0mByjJI_E", 24, True, NAVY)
text(s, 0.7, 4.1, 11.9, 1.1, "3 · SEA POP ep.8 (Thailand, Malaysia, Vietnam, Philippines, Indonesia) — youtube.com/watch?v=45FI9k_Osh4", 24, True, NAVY)
text(s, 0.7, 5.4, 11.9, 1.1, "No DepEd TV lesson on this exact topic was found (checked 2026-12-05); our spine is the DepEd Q4 L1 exemplar.", 24, False, DARK)
strip(s, "Watch & Learn: three verified videos in the notes.")
notes(s, "These three lessons were verified on their watch pages in the Week 1 package. No DepEd TV lesson on this exact topic exists, so our deck follows the DepEd exemplar.",
      "Which video will you watch first, and why?", "Point at each video line.", CREDIT)

s = slide()
title(s, "Sources for this deck")
text(s, 0.7, 1.5, 11.9, 1.3, "DepEd MATATAG Music and Arts 7 Lesson Exemplar, Quarter 4, Lesson 1 (Weeks 1–2) — the four pairs and the four-lens table.", 24, False, DARK)
text(s, 0.7, 2.9, 11.9, 1.3, "Hát Bội: VietnamNet; Government News (en.baochinhphu.vn); ichLinks; Wikipedia 'Tuồng'. Ramakien/Khon: Wikipedia 'Ramakien'; khonthai.org.", 24, False, DARK)
text(s, 0.7, 4.2, 11.9, 1.3, "Carillo: Wikipedia 'Carrillo (puppetry)'. Sinulog: SunStar; Cebu Daily News; Rappler; Wikipedia 'Sinulog'. All facts checked 2026-12-05.", 24, False, DARK)
strip(s, "Every fact in this deck traces to a source above.")
notes(s, "Every fact your groups used came from the source cards, and every card fact traces to these sources, checked at build time.",
      "Why do sources matter for a research week? (So facts are true, not invented.)", "Point at each source line.", CREDIT)

# ================= EXTRA DEPTH SLIDES (appended before save) =================
content(1, "Hát Bội — from village to court and back",
        ["It began as a folk art of the villages.",
         "Kings liked it: it became an art of the royal court.",
         "It is still played at village temple festivals.",
         "One art, two homes: the palace and the village."],
        TEAL, "Hát Bội: folk art → court art → temple festivals.",
        "Lens 4 again: the art's home tells its history. Court money made the costumes rich; village festivals kept it alive.",
        "What two homes does Hát Bội have? (Court and village.)", "Point at the folk line, then the court line.")

content(1, "Ramakien — painted on temple walls",
        ["Murals of the Ramakien cover Wat Phra Kaew in Bangkok.",
         "A mural is a big painting on a wall.",
         "People 'read' the epic as they walk the temple walls.",
         "King Rama I's written version was prepared in 1797."],
        GOLD, "Ramakien murals: Wat Phra Kaew; Rama I version, 1797.",
        "The epic is not only a book or a dance — it is painted where people pray. That is integrative art in stone and paint.",
        "Where can you 'read' the Ramakien without a book? (On the temple walls.)", "Point at the mural line.")

content(1, "Carillo — the stories it told",
        ["Stories from AWIT and KORIDO — long sung tales of heroes.",
         "Folk tales and saints' lives.",
         "Moro-moro tales: Christian and Muslim heroes in conflict.",
         "Shown on dark nights at town fiestas, and after the harvest."],
        DARK, "Carillo stories: awit, korido, saints, moro-moro.",
        "No TV, no movies — the carillo was the night show. Its stories taught the same lessons as the komedya's.",
        "When was carillo shown? (Dark nights, fiestas, after harvest.)", "Point at the story lines, then the night line.")

content(1, "Sinulog family — Ati-Atihan, the older relative",
        ["Ati-Atihan of Kalibo also honors the Santo Niño.",
         "It is called the 'mother of all Philippine festivals.'",
         "Its shout is 'Hala Bira!' — Sinulog's is 'Pit Señor!'",
         "Same devotion, two cities, two festivals."],
        RED, "Ati-Atihan: older relative; 'mother of all PH festivals.'",
        "Festivals have families too. Ati-Atihan is the elder; Sinulog is its famous younger relative.",
        "Which festival is called the mother of all Philippine festivals? (Ati-Atihan.)", "Point at the mother line.",
        bridge="Relative = 'paryente' — a family member; Ati-Atihan is the elder in the family.")

content(2, "Materials — what your group needs",
        ["One cartolina or Manila paper (I provide it).",
         "Markers: dark colors for words, bright for the symbol.",
         "Your source card and research sheet on the table.",
         "No phone, no internet — the card is enough."],
        TEAL, "Materials: cartolina, markers, card, research sheet.",
        "Everything is in the room. If a marker dies, swap at my table — do not stop the group.",
        "What is your group's fact source while building? (The source card.)", "Point at each material line.")

content(2, "Lettering that the back row can read",
        ["Title letters: as tall as your thumb is long — or taller.",
         "Lens words: big, dark, no thin pencils for words.",
         "Draw the symbol BIG; write its meaning in one line.",
         "Test: hold it up. Can the back row read the title?"],
        GOLD, "Big dark letters; one big symbol; back-row test.",
        "Artist and Scribe work together: draw first in pencil, trace in marker. Do the back-row test before rehearsal.",
        "What is the back-row test? (Hold it up; can the back row read it?)", "Point at the test line.")

content(2, "Question stems — for tomorrow's audience",
        ["'Why does your form use ____?'",
         "'What does ____ mean in your form?'",
         "'How did the belief of ____ shape your form?'",
         "Write ONE question tonight for another group."],
        GREEN, "Question stems: why, what does it mean, how did it shape.",
        "Good questions use the lenses. Pick a stem, finish it for a form that is not yours.",
        "Finish this stem for Carillo: 'Why does your form use…?' (Cardboard.)", "Point at each stem.",
        bridge="Stem = 'sugod sa pangutana' — the start of a question that you finish.")

content(3, "How your presentation is scored (rubric in brief)",
        ["Lens completeness — all 4 lenses: 4 points.",
         "Accuracy — facts true to the card: 4 points.",
         "Influence — belief + shaping: 4 points.",
         "Clarity — loud, in order, on time: 4 points.",
         "Teamwork — all speak: 4 points."],
        PURPLE, "Rubric: 5 criteria × 4 = 20 points.",
        "No surprises: this is the rubric from performance-task.md, the one I use while you present.",
        "Which criterion is about every member speaking? (Teamwork.)", "Point at each criterion line.")

content(3, "Standards — did we keep our promises?",
        ["Content: we explained how SEA arts connect — pair by pair.",
         "Performance: we USED customs and traditions in our own group work.",
         "Your presentation WAS the performance standard, live.",
         "Next week, these traditions meet today's arts."],
        NAVY, "Standards kept: connections explained; customs used.",
        "Read the two standards from slide 2 in your memory. This week, your group work is the evidence.",
        "Which standard did your presentation prove? (The performance standard.)", "Point at the performance line.")

prs.save(BASE + '/lesson-ppt.pptx')
print("slides:", len(prs.slides.__iter__.__self__._sldIdLst))
