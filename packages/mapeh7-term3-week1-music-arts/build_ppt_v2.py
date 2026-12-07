#!/usr/bin/env python3
"""Grade 7 MAPEH Term 3 Week 1 — UPGRADED deck (>=75 slides).
Rules: every text run >=24pt; SAY/ASK/POINT AT notes on every slide;
WRITE THIS strips on content slides; original shape-built visuals only;
both standards verbatim on the standards slide."""
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

BASE = '/home/hatch/workspace/teacher-office-trial/mapeh7-term3-week1-music-arts'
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

def content(sess, ttl, bullets, visual, write, say, ask, point, vlabel=None):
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
    notes(s, say, ask, point, CREDIT)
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

# ================= SESSION 1 (slides 1-26) =================
s = slide(NAVY)
text(s, 0.8, 1.0, 11.7, 1.5, "Traditions in Today's Arts", 48, True, GOLD, PP_ALIGN.CENTER)
text(s, 0.8, 2.4, 11.7, 1.0, "Integrative Arts of Southeast Asia", 32, True, WHITE, PP_ALIGN.CENTER)
text(s, 0.8, 3.8, 11.7, 1.2, "Grade 7 MAPEH · Music and Arts · Term 3, Week 1", 26, False, LBLUE, PP_ALIGN.CENTER)
for i, lbl in enumerate(["WAYANG\nIndonesia", "KHON\nThailand", "WATER PUPPETS\nVietnam", "SINGKIL · OKIR\nPhilippines"]):
    box(s, 0.9 + i * 3.1, 5.3, 2.7, 1.2, TEAL)
    text(s, 1.0 + i * 3.1, 5.45, 2.5, 1.0, lbl, 24, True, WHITE, PP_ALIGN.CENTER)
notes(s, "This week we travel around Southeast Asia through its arts — and we end by planning your own creative work.",
      "Which of these four have you heard of before?", "Point at each of the four tiles as you name them.")

s = slide()
title(s, "Our standards (read them with me)")
text(s, 0.7, 1.4, 11.9, 2.2, "CONTENT STANDARD:\nThe learners demonstrate understanding of the interrelationships among integrative Music and Arts of the Philippines and selected Southeast Asian countries.", 26, True, NAVY)
text(s, 0.7, 3.9, 11.9, 2.6, "PERFORMANCE STANDARD:\nThe learners integrate their informed understanding of the customs and traditions of the Philippines and selected Southeast Asian countries using relevant conventional, contemporary, and/or emerging concepts, processes, and/or practices in Music and Arts.", 26, True, PURPLE)
strip(s, "Standards: SEA art links; customs in our work.")
notes(s, "Two promises for the term: we understand how the arts of our region connect, and we use customs and traditions in work of our own.",
      "In your own words, what will we be able to DO by the end?", "Point at the content standard, then the performance standard.", CREDIT)

content(1, "Our competency this week",
        ["Explain how customs, beliefs, and traditions of SEA countries influenced their integrative arts.",
         "Key words: customs · principles · beliefs · traditions · ideas.",
         "We explain HOW a belief shaped the art — not just name the art."],
        TEAL, "Competency: explain how customs influenced SEA arts.",
        "Our job is to explain influence: a custom or belief goes in, and an art form comes out changed by it.",
        "What is the difference between naming an art and explaining it?", "Point at the key words one by one.")

content(1, "What is integrative art? (DepEd definition)",
        ["Integrative art blends two or more separate art forms into one whole.",
         "It can combine painting, sculpture, and architecture.",
         "Or performance forms: dance, music, and theater together."],
        GOLD, "Integrative art blends two or more art forms into one whole.",
        "Read the definition slowly. Integrative art is also called interdisciplinary art — many arts working as one.",
        "Name two art forms blended in a fiesta street dance.", "Point at each pair of forms as you name them.")

content(1, "Four arts in ONE work",
        ["MUSIC — gamelan, songs, brass band.",
         "DANCE — steps and gestures.",
         "STORY — epics and legends.",
         "VISUAL ART — masks, puppets, designs."],
        RED, "One work can hold music, dance, story, visual art.",
        "Wayang kulit holds all four at once: puppets, gamelan, an epic story, and puppet movement.",
        "In wayang kulit, where is the music? Where is the story?", "Point at each of the four lines.")

content(1, "The four lenses — our analysis tool",
        ["Lens 1 · Medium & materials — what it is made of.",
         "Lens 2 · Performance styles & techniques — how it is done.",
         "Lens 3 · Visual elements & symbolism — what colors and designs mean.",
         "Lens 4 · Cultural & historical context — the beliefs and history inside it."],
        PURPLE, "Four lenses: medium, performance, symbolism, context.",
        "Every example this week passes through the same four lenses. Learn the lenses once; use them all week.",
        "Which lens asks what a color means? (Lens 3.)", "Point at the four lens lines in order.")

content(1, "Lens 1 · Medium & materials",
        ["Medium = the material or channel the artist uses.",
         "Examples: leather puppets, wooden puppets, cloth costumes.",
         "Also channels: voice in verse, brass band music, water as a stage."],
        TEAL, "Lens 1 asks: what is it made of? What carries the art?",
        "Medium is a plain word for 'what it is made of and how it reaches us.'",
        "What is the medium of wayang kulit? (Leather puppets and light.)", "Point at the examples.")

content(1, "Lens 2 · Performance styles & techniques",
        ["How the work is performed: storytelling, narration, rituals.",
         "Techniques: a dalang voicing all characters; masked dancers not speaking.",
         "Style is the way of doing it, learned and passed down."],
        GREEN, "Lens 2 asks: how is it performed? What techniques are used?",
        "Two works can tell the same story with very different techniques — that is style.",
        "Who tells the story in khon — the dancers or the narrators?", "Point at the technique examples.")

content(1, "Lens 3 · Visual elements & symbolism",
        ["Visual elements: line, shape, color, pattern, motif, light.",
         "Symbolism: what those elements MEAN.",
         "Example: in komedya, dark = Christian, red = Moor."],
        GOLD, "Lens 3 asks: what do the colors and designs mean?",
        "Artists choose colors on purpose. A color can tell you who a character is before he speaks.",
        "If a komedya actor wears red, who is he in the story? (A Moor.)", "Point at the komedya color example.")

content(1, "Lens 4 · Cultural & historical context",
        ["The beliefs, customs, and history around the work.",
         "Ask: what did the people believe? What was happening then?",
         "This lens explains WHY the art looks and sounds that way."],
        RED, "Lens 4 asks: what beliefs and history shaped this work?",
        "Lens 4 is where our competency lives: customs and beliefs influencing the art.",
        "Why does wayang retell Hindu epics? (The beliefs the community holds.)", "Point at the two questions in the middle line.")

content(1, "Our map: stops in Southeast Asia",
        ["Indonesia — wayang kulit, carillo's partner form.",
         "Thailand — khon and the Ramakien.",
         "Vietnam — water puppetry and Hát Bội.",
         "Philippines — komedya, Lam-Ang, carillo, Singkil.",
         "Myanmar — Thingyan festival."],
        PURPLE, "Wayang-ID · Khon-TH · Puppets-VN · Singkil-PH.",
        "Five countries this week. Our own stop, the Philippines, appears in every pair we study.",
        "Which stop is closest to our home in Mindanao?", "Point at each country line as you name its art.")

content(1, "Wayang Kulit — shadow stories (Indonesia)",
        ["Flat puppets made of leather, behind a lit screen.",
         "The audience watches the SHADOWS.",
         "A dalang (puppeteer-narrator) tells the story.",
         "A gamelan orchestra plays. Stories: the Hindu epics."],
        DARK, "Wayang kulit: leather puppets + gamelan; epics teach morals.",
        "One dalang voices every character while the gamelan plays. The stories teach good against evil.",
        "Why tell the same epics for hundreds of years? (They teach values.)", "Point at the screen idea, then the dalang line.")

lens_slide(1, "Wayang Kulit",
           ["Leather puppets, screen, lamp; gamelan instruments.",
            "Dalang narrates and voices all roles; puppets moved by rods.",
            "Detailed cut-out puppet shapes; shadows in black on a lit screen.",
            "Hindu epics (Mahabharata, Ramayana); famous in Yogyakarta; teaches morals."],
           "Wayang: leather + dalang + gamelan; Mahabharata stories.",
           "Read the four lenses for wayang kulit. Notice lens 4: the beliefs came first, the art carries them.",
           "Which lens tells us where wayang is famous? (Lens 4 — Yogyakarta.)")

content(1, "Khon — the masked dance (Thailand)",
        ["Dancers wear ornate masks and tall crowns.",
         "They perform the Ramakien, Thailand's national epic.",
         "Movements are slow and graceful.",
         "Narrators and singers tell the story — dancers do not speak."],
        GOLD, "Khon: masked dance of the Ramakien, Thailand's Ramayana.",
        "In khon, the mask tells you the character. The Ramakien is Thailand's version of the Ramayana.",
        "How is khon different from wayang kulit? (Real dancers, not shadows.)", "Point at the mask line, then the Ramakien line.")

lens_slide(1, "Khon",
           ["Masks, ornate costumes, classical orchestra.",
            "Masked dance; slow, graceful movements; narrators sing the story.",
            "Mask designs and crown shapes show each character's rank and nature.",
            "Ramakien from the Ramayana; carries Hindu and Buddhist beliefs."],
           "Khon: masks + slow dance; the Ramakien is its story.",
           "Same four lenses, second work. The class should start predicting each lens before you reveal it.",
           "Which lens names the orchestra? (Lens 1.)")

content(1, "Water Puppetry — puppets on water (Vietnam)",
        ["Wooden puppets seem to dance ON the water.",
         "Puppeteers stand in the water, hidden by a screen.",
         "Scenes: farming, fishing, festivals, old legends.",
         "Born in the rice villages of the Red River Delta."],
        TEAL, "Water puppets dance on water; village legends.",
        "The stage is a pond — the right stage for stories about rice farming and fishing.",
        "Why is water the right stage for farming stories?", "Point at the water line, then the village scenes.")

content(1, "Singkil and Okir — Maranao art (Philippines)",
        ["Singkil: a princess dances between moving bamboo poles.",
         "Its story comes from the Darangen epic.",
         "Okir: flowing curved designs, like plants and waves.",
         "Sarimanok: the legendary bird, the famous okir motif."],
        RED, "Singkil: from Darangen. Okir = Maranao curved design.",
        "This stop is home — Mindanao heritage. The sarimanok is a symbol of good fortune.",
        "Where have you seen a sarimanok or okir curves near home?", "Point at the poles line, then the sarimanok line.")

lens_slide(1, "Singkil and Okir",
           ["Bamboo poles, fans, woven cloth; wood and boats for okir carving.",
            "Princess dances between poles, timed to the clapping bamboo.",
            "Okir curves and the sarimanok motif stand for identity and good fortune.",
            "Maranao culture of Mindanao; the Darangen epic is its story source."],
           "Singkil + okir: Maranao; Darangen is the epic.",
           "Our home example passes all four lenses too — no lens is only for foreign art.",
           "Which lens names the bamboo poles? (Lens 1.)")

lens_slide(1, "Water Puppetry",
           ["Wooden puppets, rods, a pond or water stage, folk instruments.",
            "Puppeteers stand in water behind a screen, moving puppets on rods.",
            "Puppet figures of farmers, fishers, and animals from village tales.",
            "Rice-farming life of the Red River Delta; village customs and legends."],
           "Water puppets lens 1: wood puppets, water stage.",
           "Fourth work, same lenses. The water itself is part of the medium — say that out loud.",
           "Which lens names the rice-farming life? (Lens 4.)")

content(1, "Words to own this week",
        ["Integrative — many arts blended into one work.",
         "Epic — a long hero story told in verse.",
         "Motif — a design or image that repeats with meaning.",
         "Symbolism — when a color or design stands for an idea."],
        GOLD, "Own the words: integrative, epic, motif, symbolism.",
        "Four words carry the whole week. Learners copy them into their notes now.",
        "Use 'motif' in one sentence about the sarimanok.", "Point at each word as you define it.")

content(1, "Integrative arts around us",
        ["A fiesta street dance: music + dance + costume + story.",
         "A church mural: painting + architecture + belief.",
         "A school play with songs: theater + music + dance.",
         "If arts blend into one whole, it is integrative."],
        GREEN, "Integrative art is around us: fiestas, murals, plays.",
        "Start from what learners have seen. Local examples make the definition stick.",
        "Name one integrative work you have watched. Which arts blended?", "Point at each example.")

content(1, "Khon vs Wayang: same story family, two forms",
        ["Both carry the Ramayana story world.",
         "Khon: real masked dancers on a stage.",
         "Wayang: leather shadows on a screen.",
         "Same beliefs, different medium and technique."],
        PURPLE, "Khon and wayang: same stories, different forms.",
        "This comparison trains Lens 1 and Lens 2: medium and technique differ; the belief source is shared.",
        "Which lens is the same for both? (Lens 4.)", "Point at the last line.")

content(1, "Lens practice: a sarimanok on a school gate",
        ["You see a sarimanok painted on a school gate.",
         "Lens 1: paint on metal. Lens 3: the bird means good fortune.",
         "Lens 4: Maranao heritage honored in a public place.",
         "Three lenses from one picture — that is the skill."],
        TEAL, "One picture, three lenses: medium, meaning, context.",
        "Practice before the pairs begin. Learners call out the lens number for each statement.",
        "Which lens is missing here? (Lens 2 — no performance.)", "Point at each lens line.")

content(1, "Carillo — the Philippines' own shadow play",
        ["Carillo is Philippine shadow puppetry.",
         "Figures are moved behind a screen, lit from behind.",
         "Stories: folk tales, saints' lives, and local legends.",
         "It is wayang kulit's Philippine partner in our puppetry pair."],
        PURPLE, "Carillo = Philippine shadow play, wayang's partner.",
        "The Philippines has its own shadow play. Same family as wayang — different stories and makers.",
        "What do carillo and wayang kulit share? (Shadows telling stories.)", "Point at the partner line.")

check(1, "Quick check 1 — forms and countries",
      ["1 · Wayang kulit comes from which country?",
       "2 · The Ramakien belongs to which country?"],
      "Wayang–Indonesia · Ramakien–Thailand.",
      "Answers: 1 Indonesia. 2 Thailand. Cold-call gently, then everyone writes.")

check(1, "Quick check 2 — lenses",
      ["3 · Which lens asks what a costume color means?",
       "4 · Which lens asks what the puppets are made of?"],
      "Color meaning = Lens 3 · Materials = Lens 1.",
      "Answers: 3 Lens 3 (visual elements & symbolism). 4 Lens 1 (medium & materials).")

content(1, "Session 1 exit check",
        ["Write: one art form + its country + the tradition inside it.",
         "Example: Wayang kulit — Indonesia — Hindu epic stories that teach morals.",
         "This is your Session 1 formative check (0–2 points)."],
        TEAL, "Exit: form + country + tradition inside it.",
        "One point for a correct form–country match, one for the tradition correctly named.",
        "Read your triple to your seatmate before passing it in.", "Point at the three parts of the exit line.")

# ================= SESSION 2 (slides 27-54) =================
divider(2, "The Exemplar's Four Pairs", "Musical plays · Epics · Shadow puppetry · Festivals — each through four lenses",
        "Session 2 goes deep: four pairs from the DepEd exemplar, each analysed with our four lenses.",
        "Which pair are you most curious about?")

content(2, "Pair 1 · Musical plays: Komedya & Hát Bội",
        ["Komedya (Philippines) and Hát Bội (Vietnam) are musical plays.",
         "A musical play tells a story with acting, music, and dance.",
         "Both grew from older theater traditions of their countries."],
        TEAL, "Pair 1: Komedya (PH) and Hát Bội (Vietnam) — musical plays.",
        "A musical play is integrative by design: story, music, movement, and costume in one work.",
        "What four arts meet in a musical play?", "Point at the definition line.")

content(2, "Komedya — a play in verse (Philippines)",
        ["Actors speak in VERSE dialogue — lines in rhythm and rhyme.",
         "A brass band accompanies the performance.",
         "Marcha (entrances), batalla (choreographed fights), magia (magic effects).",
         "Stories: saints' lives, or Christians against Moors."],
        GOLD, "Komedya: verse dialogue + brass band; batalla fights.",
        "Verse dialogue is the komedya's signature technique — the whole play speaks in verse.",
        "Which technique is the choreographed fight? (Batalla.)", "Point at the three technique words.")

content(2, "Komedya — colors that speak",
        ["Costume colors tell the story before a word is spoken.",
         "DARK colors = the Christians.",
         "RED = the Moors.",
         "The audience reads the battle from the colors alone."],
        RED, "Komedya colors: dark = Christian · red = Moor.",
        "This is Lens 3 at its clearest: color as a symbol the whole town can read.",
        "A red-costumed army enters. Who are they? (The Moors.)", "Point at the two color lines.")

content(2, "Komedya — roots and fiestas",
        ["Roots: the Spanish comedia of the 16th century.",
         "Brought to the Philippines under Spanish rule.",
         "Performed for two or three days at patron-saint fiestas.",
         "The community supports and watches together."],
        PURPLE, "Komedya roots: Spanish comedia; played at fiestas.",
        "Lens 4: Spanish colonization and Catholic faith shaped this art — that is influence we can point to.",
        "Why is the komedya tied to fiestas? (It celebrates the patron saint.)", "Point at the roots line, then the fiesta line.")

lens_slide(2, "Komedya",
           ["Stage play with costumes and props; brass band instruments.",
            "Verse dialogue; marcha entrances, batalla fights, magia effects.",
            "Dark = Christian, red = Moor; ornate crowns and capes show rank.",
            "16th-century Spanish comedia roots; Catholic faith; patron-saint fiestas."],
           "Komedya lens 4: Spanish roots + Catholic fiestas.",
           "Four lenses on the komedya. Ask the class to supply lens 3 from memory before revealing.",
           "Which lens holds the costume colors? (Lens 3.)")

content(2, "Hát Bội — Vietnam's classical musical play",
        ["Hát Bội is Vietnam's traditional musical theater.",
         "Strong singing, bold make-up, and symbolic gestures.",
         "Stories: heroes, kings, and moral lessons from history and legend.",
         "Faces are painted so the audience reads each character's nature."],
        GREEN, "Hát Bội: Vietnam's play; bold make-up shows character.",
        "Komedya's pair. Where komedya uses costume color, Hát Bội paints meaning on the face.",
        "What carries the symbolism in Hát Bội? (Painted faces.)", "Point at the make-up line.")

lens_slide(2, "Hát Bội",
           ["Stage, painted faces, traditional Vietnamese orchestra.",
            "Strong singing in a set pattern (stylized); symbolic gestures.",
            "Bold face paint: colors and shapes show loyalty, evil, rank.",
            "Vietnamese history and Confucian values: loyalty, honor, moral order."],
           "Hat Boi lens 3: face paint shows loyalty and rank.",
           "Compare with komedya: same pair, same lenses, different symbols. That comparison is the lesson.",
           "Which lens is about loyalty and honor? (Lens 4.)")

content(2, "Pair 2 · Epics: Biag ni Lam-Ang & Ramakien",
        ["An epic is a long story of a hero, told in verse.",
         "Biag ni Lam-Ang (Ilocos, Philippines).",
         "Ramakien (Thailand) — its hero is Rama.",
         "Epics carry a people's values: what a hero should be."],
        TEAL, "Pair 2: Biag ni Lam-Ang (PH) · Ramakien (Thailand).",
        "Epics are integrative when performed: chanting, music, and gesture carry the story.",
        "What does an epic teach a community? (Its values.)", "Point at the values line.")

content(2, "Biag ni Lam-Ang — the Ilocos epic",
        ["Lam-Ang is born in Nalbuan (La Union), in the Ilocos region.",
         "His father, Namongan, is killed; Lam-Ang seeks justice.",
         "He journeys to Kalanutian to court Ines Kannoyan.",
         "He dies and is brought back to life — a hero's full arc."],
        GOLD, "Lam-Ang: born in Nalbuan; courts Ines in Kalanutian.",
        "Place names matter: Nalbuan is his birthplace; Kalanutian is where he courts Ines Kannoyan.",
        "Where was Lam-Ang born? (Nalbuan.)", "Point at Nalbuan and Kalanutian.")

content(2, "Lam-Ang's companions and the written epic",
        ["His companions: a white rooster and a dog.",
         "The rooster's crow and the dog's bark help bring him back to life.",
         "Written version: 17th century, credited to Pedro Bucaneg.",
         "Bucaneg is called the father of Ilocano literature."],
        RED, "White rooster + dog; Pedro Bucaneg, 17th century.",
        "Before writing, the epic lived in chanting. Bucaneg's version is the one we read today.",
        "Who is credited with the written version? (Pedro Bucaneg.)", "Point at the companions line, then Bucaneg.")

content(2, "Values inside Biag ni Lam-Ang",
        ["Bravery — Lam-Ang faces enemies and death.",
         "Courtship — he wins Ines with honor and gifts.",
         "Social hierarchy — chiefs, families, and rank order his world.",
         "The epic teaches Ilocano values by story, not by lecture."],
        PURPLE, "Lam-Ang values: bravery, courtship, social hierarchy.",
        "Lens 4 again: the values ARE the cultural context. The story is how the culture teaches.",
        "Which value shows in the journey to Kalanutian? (Courtship.)", "Point at the three value lines.")

lens_slide(2, "Biag ni Lam-Ang",
           ["Oral chant first; later a written text; performed and read aloud.",
            "Chanting and storytelling; hero episodes in verse.",
            "White rooster and dog as loyal companions; gifts and gold in courtship.",
            "Ilocano culture; values of bravery, courtship, social hierarchy; 17th-c. writing."],
           "Lam-Ang lens 4: bravery, courtship, hierarchy.",
           "Run the lenses as a class chorus: learners call out each lens before you show it.",
           "Which lens names the rooster and dog? (Lens 3.)")

content(2, "Other Philippine epics",
        ["Hudhud ni Aliguyon — the Ifugao epic, chanted at harvest and funerals.",
         "Darangen — the Maranao epic behind Singkil.",
         "Every region keeps its hero stories.",
         "Epics are libraries a people carries in memory."],
        GREEN, "Other PH epics: Hudhud ni Aliguyon and Darangen.",
        "The Philippines is rich in epics — Lam-Ang is one of many. Darangen connects back to Session 1's Singkil.",
        "Which epic stands behind Singkil? (Darangen.)", "Point at the two epic names.")

content(2, "Ramakien — Thailand's national epic",
        ["The Ramakien is Thailand's version of the Ramayana.",
         "Its hero, Rama, fights the demon king Tosakanth.",
         "It is danced in khon and painted on temple walls.",
         "One epic, many art forms — integrative by nature."],
        TEAL, "Ramakien = Thailand's Ramayana, danced in khon.",
        "The Ramakien links Session 1's khon to this pair — the epic is the story, khon is one of its stages.",
        "Who is the Ramakien's hero? (Rama.)", "Point at the hero line.")

lens_slide(2, "Ramakien",
           ["Written text, temple murals, khon masks and dance.",
            "Chanted, narrated, and danced in khon performance.",
            "Rama's green face and crown show his divine nature.",
            "Thai kingship and Hindu-Buddhist beliefs; a national epic."],
           "Ramakien lens 4: kingship and Hindu-Buddhist beliefs.",
           "An epic lives in books, walls, and dances at once — that is why epics count as integrative.",
           "Which lens names the temple murals? (Lens 1.)")

content(2, "Komedya vs Hát Bội: one pair, two stages",
        ["Both are musical plays with music, acting, and dance.",
         "Komedya speaks in verse; Hát Bội sings in a set, patterned style.",
         "Komedya's symbols sit in costume colors.",
         "Hát Bội's symbols sit in painted faces."],
        GOLD, "Symbols: costumes (Komedya) vs faces (Hat Boi).",
        "Comparison is a MOTS skill: same lens, two works, one difference that matters.",
        "Where do you read character in Hát Bội? (The painted face.)", "Point at the last two lines.")

content(2, "Pair 3 · Shadow puppetry: Carillo & Wayang Kulit",
        ["Both tell stories with shadows on a screen.",
         "Carillo — Philippines. Wayang Kulit — Indonesia.",
         "One performer moves the figures and voices the tale.",
         "Light is part of the medium: no light, no shadows."],
        DARK, "Pair 3: Carillo (PH) · Wayang Kulit (Indonesia).",
        "Same technique family, two countries, two story worlds — a perfect comparison pair.",
        "What is the medium both share? (Figures, screen, and light.)", "Point at the light line.")

lens_slide(2, "Carillo",
           ["Cut-out figures, screen, and a light source.",
            "One puppeteer moves figures and narrates folk tales and saints' lives.",
            "Silhouette figures; size and shape show character.",
            "Philippine folk and Catholic storytelling traditions."],
           "Carillo lens 4: PH folk tales and saints' lives.",
           "Carillo's stories are local — folk tales and saints — where wayang carries the Hindu epics.",
           "Which lens separates carillo from wayang most? (Lens 4.)")

content(2, "Fiesta vs festival — the key distinction",
        ["FIESTA: a religious celebration for a patron saint.",
         "A fiesta has a Mass and a procession.",
         "FESTIVAL: religious or secular (not religious); wider, larger.",
         "Festivals can celebrate harvest, culture, arts, or faith."],
        TEAL, "Fiesta = patron saint. Festival = wider and larger.",
        "The exemplar's distinction: fiesta is for the patron saint; festival is the bigger, wider word.",
        "A town honors its patron saint with Mass and procession. Fiesta or festival? (Fiesta.)", "Point at the two definitions.")

content(2, "Sinulog — a festival (Philippines)",
        ["Sinulog honors the Santo Niño in Cebu.",
         "Street dancing moves like the river current — 'sulog'.",
         "Thousands join: dancers, bands, devotees, visitors.",
         "Per the exemplar, Sinulog is a FESTIVAL — wide themes, large scale."],
        GOLD, "Sinulog is a festival: Santo Niño, dance, large scale.",
        "Ati-Atihan and Dinagyang stand with Sinulog as festivals in the exemplar's classification.",
        "Why is Sinulog a festival and not only a fiesta? (Wider themes, larger scale.)", "Point at the classification line.")

content(2, "Thingyan — Myanmar's water festival",
        ["Thingyan is Myanmar's New Year festival.",
         "People pour and splash water on each other.",
         "Water means cleansing — washing away the old year.",
         "It is a fresh start for the new year."],
        TEAL, "Thingyan: Myanmar New Year; water = cleansing.",
        "Every splash carries a wish: leave the old year's wrongs behind.",
        "What does the water mean in Thingyan? (Cleansing, a fresh start.)", "Point at the cleansing line.")

content(2, "Thingyan — history and its Thai cousin",
        ["Thingyan's roots reach the Bagan period (13th century).",
         "Thailand's Songkran is its cousin: also a New Year water festival.",
         "Same water custom, two countries, two names.",
         "Shared customs show how ideas travel in Southeast Asia."],
        PURPLE, "Thingyan: Bagan period, 13th c.; Songkran is its cousin.",
        "Thingyan and Songkran prove our competency: customs travel and shape arts across borders.",
        "How are Thingyan and Songkran alike? (New Year water festivals.)", "Point at the Bagan line, then Songkran.")

lens_slide(2, "Thingyan",
           ["Water, buckets and hoses, stages for music and dance.",
            "Water pouring and splashing; visiting elders and pagodas.",
            "Water as the central symbol: cleansing and renewal.",
            "Myanmar New Year; Buddhist customs; roots in the Bagan period (13th c.)."],
           "Thingyan lens 3: water = cleansing and renewal.",
           "Close the festival pair with the lenses — learners should now run them almost alone.",
           "Which lens holds the Bagan period? (Lens 4.)")

lens_slide(2, "Sinulog",
           ["Costumes, drums and bands, Santo Niño images, street stages.",
            "Street dancing with steps like the river current ('sulog').",
            "Santo Niño image and bright costumes show devotion and joy.",
            "Devotion to the Santo Niño in Cebu; a festival of wide themes and large scale."],
           "Sinulog lens 2: steps move like the river current.",
           "Sinulog through the lenses proves festivals are integrative works too.",
           "Which lens holds the Santo Niño devotion? (Lens 4.)")

content(2, "Ati-Atihan and Dinagyang stand with Sinulog",
        ["Ati-Atihan (Kalibo) — 'Hala Bira!' for the Santo Niño.",
         "Dinagyang (Iloilo) — tribes compete in street dance.",
         "All three honor the Santo Niño with music and dance.",
         "Per the exemplar, all three are FESTIVALS."],
        GOLD, "Ati-Atihan and Dinagyang are festivals too.",
        "Three festivals, one devotion, three cities — learners often know at least one of them.",
        "Which of the three have you seen or joined?", "Point at the three festival lines.")

content(2, "Songkran — Thingyan's Thai cousin, up close",
        ["Songkran is Thailand's New Year water festival.",
         "People pour water over Buddha images and each other.",
         "Meaning: cleansing, respect for elders, a fresh start.",
         "Thingyan and Songkran share the water custom."],
        TEAL, "Songkran and Thingyan share the water custom.",
        "Same custom, two nations — evidence that ideas travel across Southeast Asia.",
        "Name one meaning both festivals share. (Cleansing / fresh start.)", "Point at the meaning line.")

content(2, "Four pairs — the whole map on one slide",
        ["Musical plays: Komedya · Hát Bội.",
         "Epics: Biag ni Lam-Ang · Ramakien.",
         "Shadow puppetry: Carillo · Wayang Kulit.",
         "Festivals: Sinulog · Thingyan."],
        PURPLE, "Four pairs: plays, epics, puppetry, festivals.",
        "The week's skeleton in four lines. Learners copy this as their review map.",
        "Close your notes: name all four pairs from memory.", "Point at each pair line.")

check(2, "Quick check 3 — the pairs",
      ["1 · Komedya's partner in the musical-play pair is ______.",
       "2 · The epic pair is Lam-Ang and ______."],
      "Hát Bội · Ramakien.",
      "Answers: 1 Hát Bội (Vietnam). 2 Ramakien (Thailand).")

check(2, "Quick check 4 — fiesta or festival?",
      ["3 · Mass + procession for a patron saint = ______.",
       "4 · Sinulog, per the exemplar, is a ______."],
      "Fiesta · Festival.",
      "Answers: 3 fiesta. 4 festival.")

content(2, "Session 2 exit check",
        ["Complete the frame: 'The tradition is ______. Today it appears as ______.'",
         "Or: name one pair and one lens fact for each work in it.",
         "Session 2 formative check (0–2 points)."],
        TEAL, "Exit: one pair + one lens fact for each work.",
        "One point for the pair correctly named, one for a true lens fact for each work.",
        "Say your pair aloud to your group before writing.", "Point at the frame line.")

# ================= SESSION 3 (slides 55-80) =================
divider(3, "Tradition → Today, Then Your Turn", "How traditions live in today's arts · the group task · planning your creative work",
        "Session 3: traditions in today's arts, then your group analysis task, then your own creative-work plan.",
        "Which tradition from this week do you still see today?")

content(3, "Tradition → Today: wayang with new heroes",
        ["THEN: wayang kulit tells the Ramayana (Indonesia).",
         "NOW: wayang kulit tells Star Wars (Malaysia).",
         "STAYED: leather puppets, screen, light, live music.",
         "CHANGED: the story and the heroes."],
        PURPLE, "Wayang today: form stayed; the story changed.",
        "Malaysian puppeteers (Pak Dain, with artist Tintoy Chuo) perform wayang with Star Wars figures — cited in DepEd's own exemplar.",
        "Name one thing that stayed and one that changed.", "Point at THEN, then NOW, then STAYED/CHANGED.")

content(3, "Tradition → Today: okir in modern design",
        ["THEN: okir carved on wood and boats (Maranao).",
         "NOW: sarimanok in logos, murals, festival costumes.",
         "STAYED: the motif and its meaning.",
         "CHANGED: materials and uses."],
        RED, "Okir: meaning stayed; materials and uses changed.",
        "An old motif carrying identity into new materials — that is competency 2 in one picture.",
        "Where have you seen a sarimanok used today?", "Point at the NOW line.")

content(3, "Why artists keep traditions",
        ["Identity — the art says who we are.",
         "Pride — our stories are worth retelling.",
         "Teaching — values travel inside stories.",
         "Connection — the young meet the old through art."],
        TEAL, "Keep traditions: identity, pride, teaching, connection.",
        "Traditions are not kept in a museum only — they are kept alive by being used.",
        "Which reason matters most to you? Defend it in one sentence.", "Point at the four reasons.")

content(3, "A caution: Miss Saigon is NOT traditional",
        ["Miss Saigon is contemporary — a modern production of our time.",
         "It is set in Asia, but it is NOT a Southeast Asian traditional form.",
         "Traditional forms: komedya, Hát Bội — grown inside their cultures.",
         "Do not list Miss Saigon as a traditional SEA musical play."],
        RED, "Miss Saigon: contemporary only, NOT traditional.",
        "This distinction is tested. Setting is not the same as tradition.",
        "Why is Miss Saigon not traditional? (It did not grow inside SEA cultures.)", "Point at the NOT line.")

content(3, "The performance task: One Pair, Four Lenses",
        ["In groups of 4–5, choose ONE pair from this week.",
         "Build a four-lens analysis table on cartolina.",
         "Both works × all four lenses — no empty cells.",
         "Add a Same/Different line and an influence sentence."],
        GOLD, "PT: one pair, four lenses, both works, cartolina.",
        "This is the week's performance task — 60% weight in MAPEH grading. Every member speaks in the presentation.",
        "Which pair will your group choose? Why?", "Point at the four task lines.")

content(3, "The rubric at a glance (20 points)",
        ["1 · Customs & beliefs explained (4 pts).",
         "2 · Influence on techniques & practices (4 pts).",
         "3 · Four lenses complete & accurate (4 pts).",
         "4 · Same/Different comparison (4 pts).",
         "5 · Presentation & teamwork (4 pts). Total: 20."],
        TEAL, "Rubric: 5 criteria x 4 points = 20 points total.",
        "The criteria come from the competency's own words plus the four lenses — nothing surprise in the rubric.",
        "Which criterion is easiest to lose points on? (Empty lens cells.)", "Point at criterion 3.")

content(3, "Worked example: one lens done well",
        ["Work: Wayang Kulit. Lens 3 — Visual elements & symbolism.",
         "'The black shadows on the bright screen show the fight of good and evil.'",
         "Fact + meaning: that is a complete lens cell.",
         "A cell with only a fact, or only an opinion, is half done."],
        PURPLE, "A complete lens cell = fact plus meaning.",
        "Model one cell aloud. Learners copy the pattern: fact, then what it means.",
        "What are the two parts of a complete cell? (Fact + meaning.)", "Point at the quoted cell.")

content(3, "Planning your own creative work",
        ["Choose: a tradition source (form, motif, or story).",
         "Choose: a subject (what your work shows).",
         "Choose: a theme (your message or value).",
         "Choose: a medium (poster, mask, puppet, short performance)."],
        GREEN, "My plan: tradition, subject, theme, medium.",
        "Session 3 starts competency 3: your own integrative creative work, produced in later weeks.",
        "Which medium fits a shadow story best? Why?", "Point at the four choices.")

content(3, "Justify your choices",
        ["Finish the line: 'My work will show ______ using ______ because ______.'",
         "The 'because' must link your medium to your tradition.",
         "Weak: 'because it is nice.' Strong: 'because shadow puppets are built for storytelling.'"],
        GOLD, "Justify: my medium fits my tradition because ___.",
        "The justification sentence is where the competency shows itself in your own plan.",
        "Say your plan line aloud to your seatmate.", "Point at the sentence frame.")

check(3, "Quick check 5 — tradition today",
      ["1 · In Star Wars wayang, what STAYED the same?",
       "2 · In modern okir design, what CHANGED?"],
      "Stayed: the form. Changed: materials and uses.",
      "Answers: 1 the form (puppets, screen, light, music). 2 materials and uses.")

check(3, "Quick check 6 — judge it",
      ["3 · Is Miss Saigon a traditional SEA musical play? Why?",
       "4 · A lens cell gives a fact but no meaning. Complete or half done?"],
      "No — contemporary. Half done: fact + meaning needed.",
      "Answers: 3 No, it is contemporary. 4 Half done.")

content(3, "Your four-lens table — the blank template",
        ["Rows: the four lenses. Columns: Work 1 and Work 2.",
         "Fill every cell: 4 lenses × 2 works = 8 cells.",
         "Each cell: a fact + its meaning.",
         "Empty cell = lost points. Check before you present."],
        TEAL, "Template: 4 lenses × 2 works = 8 filled cells.",
        "Show the shape of the product before groups start drawing. Count the cells aloud: eight.",
        "How many cells must your group fill? (Eight.)", "Point at the 8-cells line.")

content(3, "Group roles — everyone speaks",
        ["Lens 1 reader · Lens 2 reader · Lens 3 reader · Lens 4 reader.",
         "Fifth member: Same/Different line + influence sentence.",
         "Small groups: one member may carry two lenses.",
         "Silent member = lost teamwork points."],
        GOLD, "Roles: one member per lens. Everyone speaks.",
        "Assign roles before building, not before presenting — the speaker should help build their own lens row.",
        "Which lens will you present? Tell your group now.", "Point at the role lines.")

content(3, "Medium menu for your creative work",
        ["Poster or mural — visual art with a motif.",
         "Mask — visual art you can wear in a scene.",
         "Puppet — shadow or rod, for retelling a story.",
         "Short performance — dance, chant, or a scene with music."],
        GREEN, "Medium menu: poster, mask, puppet, performance.",
        "Every medium on the menu can carry a tradition. The fit between medium and tradition is what gets justified.",
        "Which medium fits an epic best? Why?", "Point at each menu line.")

content(3, "Criteria checklist — before you submit your plan",
        ["Tradition shown? Name it in one line.",
         "Subject clear? A viewer can say what the work shows.",
         "Theme clear? The message is one sentence.",
         "Technique fits? The medium can really carry the tradition."],
        PURPLE, "Check: tradition, subject, theme, technique fit.",
        "This is the Session 3 criteria checklist from the plan — learners self-check before the teacher approves.",
        "Read the four checks aloud with your group.", "Point at each check line.")

content(3, "Retrieval round — say it before the test",
        ["Dark komedya costume = ? Red = ?",
         "Lam-Ang's companions = ? His birthplace = ?",
         "Thingyan's water means = ? Its country = ?",
         "The four lenses are = ?"],
        TEAL, "Retrieval: colors, companions, water, four lenses.",
        "Answers: Christian, Moor; white rooster and dog, Nalbuan; cleansing/fresh start, Myanmar; medium, performance, visual symbolism, cultural context.",
        "Answer each line aloud with your partner.", "Point at each retrieval line.")

s = slide(NAVY)
title(s, "Watch & Learn — for reference", GOLD)
vids = [("1 · Grade 7 Music & Arts: Contemporary Southeast Asian Art (Term 1, Week 3)", "DepEd-aligned MAPEH 7 lesson · youtube.com/watch?v=8jEiuL9E8js"),
        ("2 · Grade 7 MAPEH Music & Arts Term 2 Week 3 | Binanog & Wayang Kulit | MATATAG", "youtube.com/watch?v=Tv0mByjJI_E"),
        ("3 · SEA POP ep.8 (Thailand, Malaysia, Vietnam, Philippines, Indonesia)", "Cited in DepEd's own Music and Arts 7 exemplar · youtube.com/watch?v=45FI9k_Osh4")]
for i, (a, b) in enumerate(vids):
    box(s, 0.8, 1.5 + i * 1.6, 11.9, 1.45, WHITE)
    text(s, 1.1, 1.6 + i * 1.6, 11.4, 0.75, a, 24, True, NAVY)
    text(s, 1.1, 2.42 + i * 1.6, 11.4, 0.45, b, 24, False, TEAL)
strip(s, "Videos are enrichment; our examples follow them.")
notes(s, "These are the DepEd/MATATAG lessons this deck follows, plus the SEA POP episode DepEd's exemplar cites. No DepEd TV lesson on this exact Q4 topic was found; the deck follows the DepEd Q4 L1 exemplar.",
      "Which video would help you most before the test?", "Point at each video row as you name it.")

content(3, "Week 1 in one line",
        ["Customs and beliefs go IN — integrative arts come OUT.",
         "Four lenses let us prove it, work by work.",
         "Next week: we make the creative works you planned."],
        TEAL, "Customs and beliefs in — integrative arts out.",
        "If learners remember one line, this is it. The lenses are how we prove it.",
        "Say the one line together as a class.", "Point at the first line.")

s = slide(NAVY)
box(s, 1.4, 1.2, 10.5, 4.8, WHITE, GOLD)
text(s, 1.8, 1.5, 9.7, 0.8, "EXIT TICKET", 32, True, RED, PP_ALIGN.CENTER)
text(s, 1.8, 2.4, 9.7, 3.4, "On a strip of paper, write:\n1 · One art form + its country + its tradition\n2 · One tradition you still see today\n3 · Your plan line: \"My work will show __ using __.\"", 26, False, DARK)
text(s, 0.8, 6.2, 11.9, 0.6, "Next week: we MAKE the integrative creative works you planned.", 24, True, GOLD, PP_ALIGN.CENTER)
strip(s, "Exit: form + country + tradition; my plan line.")
notes(s, "Collect the strips at the door — they are the Session 3 formative check (score out of 5 per the plan).",
      "Read your plan line to your seatmate before you pass it in.", "Point at the three exit items in order.")


# --- Bisaya bridges (Grade 7 profile confirmed 2026-12-05: Bisaya-first, English not solid) ---
BRIDGES = {
 "What is integrative art": "BISAYA BRIDGE: 'Integrative art = giisa ang daghang arte (musika, sayaw, istorya, hulagway) sa usa ka buhat.'",
 "The four lenses": "BISAYA BRIDGE: 'Ang lens kay panglantaw. Upat ka panglantaw sa usa ka buhat sa arte.'",
 "Wayang Kulit": "BISAYA BRIDGE: 'Anino = shadow. Ang dalang maoy nag-istorya ug nagtingog sa tanang karakter.'",
 "Komedya — colors that speak": "BISAYA BRIDGE: 'Kolor pa lang, makabasa na ka: itom/dark = Kristiyano, pula/red = Moro.'",
 "Biag ni Lam-Ang — the Ilocos epic": "BISAYA BRIDGE: 'Maisog = brave. Nangulitawo = courtship. Ang epic nagtudlo ug maayong batasan pinaagi sa istorya.'",
 "Fiesta vs festival": "BISAYA BRIDGE: 'Fiesta = pista alang sa patron nga santos. Festival = mas dako, mas lapad nga selebrasyon.'",
 "Thingyan — Myanmar's water festival": "BISAYA BRIDGE: 'Ang tubig nagpasabot paghinlo: hugasan ang daang tuig, bag-ong sinugdanan.'",
 "Singkil and Okir": "BISAYA BRIDGE: 'Ang Singkil gikan sa epic nga Darangen. Ang okir kay kurba-kurba nga disenyo sa Maranao.'",
 "Planning your own creative work": "BISAYA BRIDGE: 'Pili ug tradisyon, unya ipakita nganong bagay ang imong medium niini.'",
 "Khon — the masked dance": "BISAYA BRIDGE: 'Ang maskara maoy nagpaila sa karakter; ang narrator maoy nag-istorya, dili ang manayaw.'",
}
for _s in prs.slides:
    _title = " ".join(_sh.text_frame.text for _sh in _s.shapes if _sh.has_text_frame)
    for _k, _line in BRIDGES.items():
        if _k in _title:
            _nt = _s.notes_slide.notes_text_frame
            _nt.text = _nt.text + "\n" + _line
            break

prs.save(BASE + '/lesson-ppt.pptx')
print("slides:", len(prs.slides._sldIdLst))
