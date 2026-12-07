#!/usr/bin/env python3
"""Tanghal — Science 8 Term 3 Week 2 weekly deck (ONE deck, 78 slides).
Layout: title bar, bullets >=24pt, visual (image or shape panel), optional
WRITE THIS strip / CHECK banner. Speaker notes on EVERY slide in
SAY / ASK / POINT AT form. Font audit at the end: 0 runs <24pt outside the
References slide. Run with ~/workspace/teacher-office-trial/.venv python."""
import os
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

BASE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(BASE, "assets")
OUT = os.path.join(BASE, "lesson-ppt-weekly.pptx")

NAVY = RGBColor(0x0B, 0x2C, 0x4A); TEAL = RGBColor(0x0B, 0x53, 0x94)
LIGHT = RGBColor(0xE8, 0xF1, 0xF8); GOLD = RGBColor(0xFF, 0xC0, 0x00)
DARK = RGBColor(0x1A, 0x1A, 0x1A); WHITE = RGBColor(0xFF, 0xFF, 0xFF)
RED = RGBColor(0xA6, 0x1C, 0x1C); GREEN = RGBColor(0x2C, 0x5F, 0x2C)

prs = Presentation()
prs.slide_width = Inches(13.333); prs.slide_height = Inches(7.5)
BLANK = prs.slide_layouts[6]

def notes(slide, say, ask, point):
    tf = slide.notes_slide.notes_text_frame
    tf.text = f"SAY: {say}\nASK: {ask}\nPOINT AT: {point}"

def add_title_bar(slide, text, color=NAVY):
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, Inches(1.05))
    bar.fill.solid(); bar.fill.fore_color.rgb = color; bar.line.fill.background()
    tf = bar.text_frame; tf.word_wrap = True
    p = tf.paragraphs[0]; r = p.add_run(); r.text = text
    r.font.size = Pt(32); r.font.bold = True; r.font.color.rgb = WHITE
    tf.margin_left = Inches(0.4)

def add_body(slide, bullets, left=0.45, top=1.3, width=7.6, size=26):
    tb = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(5.2))
    tf = tb.text_frame; tf.word_wrap = True
    for i, b in enumerate(bullets):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.space_after = Pt(14)
        r = p.add_run(); r.text = ("•  " if not b.startswith(("✎", "✔", "→")) else "") + b
        r.font.size = Pt(size); r.font.color.rgb = DARK
    return tb

def add_visual(slide, img=None, panel=None, panel_color=TEAL):
    if img:
        slide.shapes.add_picture(os.path.join(ASSETS, img), Inches(8.35), Inches(1.3), width=Inches(4.6))
    elif panel:
        box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(8.35), Inches(1.3), Inches(4.55), Inches(4.9))
        box.fill.solid(); box.fill.fore_color.rgb = LIGHT; box.line.color.rgb = panel_color; box.line.width = Pt(2.25)
        tf = box.text_frame; tf.word_wrap = True
        for i, line in enumerate(panel):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            p.space_after = Pt(10)
            r = p.add_run(); r.text = line; r.font.size = Pt(24); r.font.bold = (i == 0)
            r.font.color.rgb = panel_color

def strip(slide, text, color=GOLD, label="✎ WRITE THIS"):
    box = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.45), Inches(6.5), Inches(12.45), Inches(0.85))
    box.fill.solid(); box.fill.fore_color.rgb = color; box.line.fill.background()
    tf = box.text_frame; tf.word_wrap = True
    p = tf.paragraphs[0]; r = p.add_run(); r.text = f"{label}  {text}"
    r.font.size = Pt(24); r.font.bold = True; r.font.color.rgb = DARK

def slide(title, bullets, say, ask, point, img=None, panel=None, write=None, color=NAVY, size=26):
    s = prs.slides.add_slide(BLANK)
    add_title_bar(s, title, color)
    add_body(s, bullets, width=7.6 if (img or panel) else 12.4, size=size)
    if img or panel: add_visual(s, img, panel)
    if write: strip(s, write)
    notes(s, say, ask, point)
    return s

def divider(num, title, sub, say):
    s = prs.slides.add_slide(BLANK)
    bg = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
    bg.fill.solid(); bg.fill.fore_color.rgb = NAVY; bg.line.fill.background()
    tb = s.shapes.add_textbox(Inches(0.8), Inches(2.2), Inches(11.7), Inches(3))
    tf = tb.text_frame; tf.word_wrap = True
    p = tf.paragraphs[0]; r = p.add_run(); r.text = f"SESSION {num}"
    r.font.size = Pt(30); r.font.color.rgb = GOLD; r.font.bold = True
    p = tf.add_paragraph(); r = p.add_run(); r.text = title
    r.font.size = Pt(44); r.font.color.rgb = WHITE; r.font.bold = True
    p = tf.add_paragraph(); r = p.add_run(); r.text = sub
    r.font.size = Pt(26); r.font.color.rgb = WHITE
    notes(s, say, "What do you remember from last session that we will use today?", "the session title and subtitle")
    return s

# ============================================================ TITLE + STANDARDS
s = prs.slides.add_slide(BLANK)
bg = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
bg.fill.solid(); bg.fill.fore_color.rgb = NAVY; bg.line.fill.background()
tb = s.shapes.add_textbox(Inches(0.8), Inches(1.6), Inches(11.7), Inches(4.4))
tf = tb.text_frame; tf.word_wrap = True
for txt, sz, bold, col in [("SCIENCE 8 · TERM 3 · WEEK 2", 30, True, GOLD),
                           ("Tracing the Storm", 54, True, WHITE),
                           ("The full PAR map-tracing task · land and water effects · staying safe before, during, and after a typhoon", 28, False, WHITE)]:
    p = tf.add_paragraph(); r = p.add_run(); r.text = txt
    r.font.size = Pt(sz); r.font.bold = bold; r.font.color.rgb = col
notes(s, "This week we finish the typhoon story: we trace a full track, learn how land and water change a storm, and practice staying safe.",
      "What did we learn last week about how a typhoon is born?", "the three parts of the week in the subtitle")

slide("Our Standard This Week",
      ["Gather information from secondary sources to explain how typhoons are affected by landmasses and bodies of water",
       "Use a map and a record of tracking data to trace the path of typhoons that enter the Philippine Area of Responsibility (PAR)",
       "Demonstrate precautionary measures before, during, and after a typhoon — including advisories, storm signals, and evacuation",
       "Source: DepEd Budget of Work, Term 3, Weeks 1–2 (targets 21–33)"],
      "Read the standard aloud. This is exactly what the week's checks will measure.",
      "Which of the three parts sounds hardest? Why?", "each line of the standard as you read it",
      panel=["THIS WEEK", "1 · TRACE the full track", "2 · Land & water CHANGE it", "3 · Signals WARN us", "4 · ACT: before, during, after"])

SLIDES = []

# ============================================================ SESSION 1
divider(1, "Trace the Full Track", "The map-tracing performance task: nine points, four days, one story",
        "Last week: five points. This week the real task — a full four-day record.")
slide("Session 1 · Goals", ["Plot all nine points of a four-day tracking record on the PAR map",
      "Mark where the system entered and exited the PAR",
      "State the local name given at entry",
      "Read the track's story: direction, strongest point, where it weakened"],
      "Two skills today: accurate plotting, then reading the track like a scientist.",
      "What made plotting hard last week?", "the four goals, one by one",
      panel=["SUCCESS LOOKS LIKE", "✔ 9 points plotted", "✔ entry + exit marked", "✔ local name written", "✔ track read aloud"])
slide("The Map Without Its Boundary", ["This is our working map: longitude across, latitude up",
      "The Philippines sits on the western side, facing the Pacific",
      "Bislig City is the gold star — near the PAR's eastern edge",
      "But the PAR boundary is missing. We draw it ourselves today"],
      "Without the boundary, we cannot judge inside or outside. The boundary is the tool.",
      "Where do you think the boundary runs?", "the map — the star for Bislig, the empty ocean to the east",
      img="par-blank.png")
slide("Build the Boundary · Step 1: The Six Corners", ["PAR corners, in order:",
      "5° N, 115° E  →  15° N, 115° E  →  21° N, 120° E",
      "→  25° N, 120° E  →  25° N, 135° E  →  5° N, 135° E",
      "Plot the six corner points first — they are the skeleton of the PAR"],
      "Six corners. Plot them before you draw any line.",
      "Which corner is farthest east? Which is farthest south?", "each corner coordinate as you read it",
      panel=["REMEMBER", "East edge: 135° E", "South edge: 5° N", "West edge: slanted!", "115° E then 120° E"])
slide("Build the Boundary · Step 2: Connect and Close", ["Connect the corners in order with straight lines",
      "Close the shape: last corner back to the first",
      "Notice the western edge is slanted, not straight up",
      "Everything inside the closed shape is the PAR — PAGASA's watch zone"],
      "The slanted western edge matters. We will meet a point that tests it in the summative.",
      "Why is the west edge slanted?", "the red dashed boundary, especially the western segment",
      img="par-boundary.png")
slide("Plotting Reminder · Latitude First, Then Longitude", ["Every position is a pair: latitude (how far north), longitude (how far east)",
      "Read the table row left to right: Point · Time · Latitude · Longitude · Category · Winds",
      "Move UP to the latitude, then ACROSS to the longitude. Mark where they meet",
      "Swapping the two numbers is the most common plotting error — check each point twice"],
      "Latitude first, longitude second. Say it every time you plot.",
      "For 13° N, 127° E: which number sends you up? Which sends you across?", "the two axes of the map",
      panel=["CHECK EACH POINT", "1 · Read the row", "2 · Up: latitude", "3 · Across: longitude", "4 · Mark + label P#"])
slide("The Task · Card A", ["A fictional practice system was tracked for four days — nine positions",
      "Your job: plot every point, connect them in order",
      "Mark (a) where it ENTERED the PAR and (b) where it EXITED",
      "At entry, PAGASA gives a local name — this system receives the fictional name “Sinta”",
      "Then read your track as a story: direction? strongest point? where did it weaken?"],
      "This is the performance task. It is scored out of 10 — the guide is on a later slide.",
      "What are the four things your finished map must show?", "each numbered requirement as you read it",
      img="par-boundary.png")
slide("The Tracking Data", ["Point 1 · Day 1, 8 AM · 8° N, 140° E · Tropical Depression · 55 km/h",
      "Point 2 · Day 1, 8 PM · 9° N, 136° E · Tropical Storm · 75 km/h",
      "Point 3 · Day 2, 8 AM · 10° N, 133° E · Severe Tropical Storm · 110 km/h",
      "Point 4 · Day 2, 8 PM · 11.5° N, 130° E · Typhoon · 130 km/h",
      "Point 5 · Day 3, 8 AM · 13° N, 127° E · Typhoon · 150 km/h"],
      "Read the first five rows with me. Watch the winds column climb.",
      "What pattern do you see in the winds from Point 1 to Point 5?", "the winds column, row by row",
      panel=["PATTERN CHECK", "Latitude: rising", "Longitude: falling", "= moving WEST-", "NORTHWEST"])
slide("The Tracking Data · Points 6–9", ["Point 6 · Day 3, 8 PM · 15° N, 123° E · Typhoon · 140 km/h",
      "Point 7 · Day 4, 8 AM · 16° N, 120° E · Tropical Storm · 85 km/h",
      "Point 8 · Day 4, 8 PM · 17° N, 117° E · Tropical Storm · 80 km/h",
      "Point 9 · Day 5, 8 AM · 18° N, 114° E · Tropical Storm · 75 km/h",
      "Something big happens between Points 6 and 7. Hold that thought for Session 2"],
      "The winds fall hard between Points 6 and 7. Tomorrow we explain why.",
      "Where do you predict the drop comes from — look at the map positions?", "Points 6 and 7 on the data and their map positions",
      panel=["WATCH", "P6: 140 km/h", "P7: 85 km/h", "A drop of 55!", "Why? Session 2."])
slide("Plot Build · Points 1–3", ["Point 1 (140° E) starts OUTSIDE the PAR — east of the 135° E edge",
      "Point 2 (136° E) is still outside, but closing in",
      "Point 3 (133° E) is INSIDE — the crossing happened between Points 2 and 3",
      "Mark the entry on the boundary line itself, between the two points"],
      "Entry is a crossing, not a point. Mark it on the line between P2 and P3.",
      "Why can't the entry mark go exactly on Point 3?", "the entry annotation on the map",
      img="track-build1.png")
slide("Plot Build · Points 4–6", ["Inside the PAR now, the system keeps strengthening over warm water",
      "Point 5 is the peak: Typhoon, 150 km/h",
      "Point 6 (15° N, 123° E) is approaching the Luzon landmass",
      "The track bends west-northwest the whole way — no sudden turns"],
      "Peak at Point 5. Remember this when someone claims the end of a track is the most dangerous part.",
      "What is the category and wind at the peak point?", "Point 5's label on the map",
      img="track-build2.png")
slide("Plot Build · Points 7–9 and the Exit", ["Point 7: after landfall — down to Tropical Storm, 85 km/h",
      "Point 8 (117° E) is still INSIDE — at 17° N the western boundary is at about 116.7° E",
      "Point 9 (114° E) is west of that boundary — OUTSIDE",
      "So the exit also happened between two points: 8 and 9"],
      "Both entry and exit are crossings between points. That is how real tracks are read.",
      "Point 8 looks close to the edge — how do we decide it is inside?", "the exit annotation and the slanted western boundary",
      img="track-full.png")
slide("The Local Name", ["Outside the PAR, the system has only its international tracking record",
      "The moment it crosses into the PAR, PAGASA gives it a local name and starts regular bulletins",
      "Our practice system: local name “Sinta” (fictional, for practice)",
      "The name starts at ENTRY — not at landfall"],
      "Naming at entry is a Week 1 rule that this week's task uses. Landfall is much later.",
      "If a storm makes landfall on Day 4, when did it get its local name?", "the entry point on the track map",
      write="Inside the PAR, PAGASA names the storm and issues bulletins.")
slide("Reading the Track as a Story", ["Direction: west-northwest (latitude up, longitude down)",
      "Growth: 55 → 150 km/h over the warm Pacific (Points 1–5)",
      "Landfall and weakening: Points 6–7",
      "Exit: still a tropical storm, leaving the watch zone (Points 8–9)",
      "A track is not just dots — it is the storm's biography"],
      "Read the finished track aloud in four chapters: birth, growth, landfall, exit.",
      "Which chapter of the story is Point 4 in?", "the full track, left to right",
      img="track-full.png")
slide("How the Task Is Scored · 10 Points", ["4 points — all nine points plotted accurately (±0.5°)",
      "2 points — PAR entry and exit marked at the correct crossings",
      "1 point — local name recorded at entry",
      "2 points — direction and movement read correctly from the track",
      "1 point — point-by-point checklist completed",
      "No mystery: plan for all ten from the start"],
      "Five places the points live. Check your map against this list before submitting.",
      "Which two points are lost most often, do you think?", "each scoring line as you read it",
      panel=["BEFORE YOU SUBMIT", "☐ 9 points?", "☐ entry marked?", "☐ exit marked?", "☐ name written?", "☐ checklist done?"])
slide("✔ Check · Session 1 Exit", ["A new point is reported: 12° N, 138° E. Inside or outside the PAR?",
      "Answer: OUTSIDE — 138° E is east of the 135° E boundary",
      "Justify from the boundary itself, never from “closeness to land”",
      "Exit check: one point, one verdict, one sentence — in your notebook now"],
      "Collect the exit checks. Anyone who justified by closeness needs the boundary reteach tomorrow.",
      "Say your sentence to your seatmate before writing it.", "the verdict and the boundary fact",
      color=GREEN)

# ============================================================ SESSION 2
divider(2, "Land and Water Change the Storm", "Why the same typhoon is a giant at sea and a shadow over land",
        "Yesterday the winds fell from 140 to 85 between two points. Today we find out why.")
slide("Session 2 · Goals", ["Explain why a typhoon weakens over land and over mountains",
      "Explain why it strengthens over warm open water",
      "Explain the rain twist: mountains squeeze out heavier rain on the windward side",
      "Predict stronger / weaker / same for each leg of a track, with a reason"],
      "By the end, every leg of yesterday's track gets a verdict and a reason from you.",
      "What is a typhoon's fuel? (Week 1 — say it together.)", "the four goals",
      panel=["THE BIG IDEA", "Water FEEDS it", "Land STARVES it", "Mountains BREAK it —", "but squeeze RAIN out"])
slide("Recall · The Fuel Line", ["A typhoon is a heat engine. Its fuel is warm ocean water (about 26.5 °C or warmer)",
      "Picture a fuel hose running from the warm sea up into the storm",
      "As long as the hose is connected, the engine drinks and grows",
      "Everything in this session is about what happens to that hose"],
      "Hold the fuel-hose picture. Every verdict today comes back to it.",
      "What keeps the hose connected? What could cut it?", "the fuel line in the panel",
      panel=["THE FUEL LINE", "Warm sea below", "   ↑ fuel hose ↑", "The storm engine", "Cut the hose →", "the engine fades"])
slide("Over Warm Open Water · It Strengthens", ["Leg 1 of our track (Points 2→4): open Pacific the whole way",
      "Result: 75 → 110 → 130 km/h. Stronger at every step",
      "The hose stays connected: evaporation feeds heat and moisture nonstop",
      "Warm, open water is where typhoons are born AND where they grow biggest"],
      "Leg 1 is the control case: nothing interrupts the fuel, so the storm only grows.",
      "What were the three wind readings on this leg?", "Points 2, 3, 4 on the track map",
      img="track-build1.png")
slide("Landfall · The Hose Is Cut", ["Landfall: the center of the storm crosses the coastline onto land",
      "Under the storm now: fields, towns, hills — no warm water to drink",
      "Fuel cut off at the source. The engine begins to fade",
      "Our track: 140 km/h (Point 6, at sea) → 85 km/h (Point 7, over land)"],
      "Landfall is where the fuel story flips. Watch the numbers prove it.",
      "How big was the drop between Points 6 and 7?", "the landfall annotation on the full track",
      img="track-full.png")
slide("Friction · Land Fights Back", ["Second reason land weakens a typhoon: friction",
      "At sea the surface is smooth — air spirals in easily",
      "Over land, trees, houses, and hills drag on the wind and disrupt the spiral",
      "A disrupted spiral cannot organize its strongest winds",
      "Fuel cut + friction: the two reasons every landfall weakens a storm"],
      "Two reasons, both needed for full credit: fuel cut and friction/disruption.",
      "Which reason is about energy supply? Which is about the storm's shape?", "the two reasons in the bullets",
      write="Over land, a typhoon weakens — its fuel is cut off, and friction with land and mountains disrupts it.")
slide("Mountains · Breaking the Spiral", ["A high range — like the Sierra Madre or the Cordillera — is friction at giant scale",
      "The storm's rotating winds are torn and disordered as they cross the ridges",
      "Winds weaken further and faster over mountain country than over flat land",
      "This is why mountain ranges are called the country's natural storm shields — for WIND"],
      "Mountains shield against wind. Keep the last two words in mind — the next slides qualify them.",
      "Shield against wind — does that mean shield against everything?", "the mountain names in the first bullet",
      img="orographic.png")
slide("The Rain Twist · Orographic Lifting", ["But the mountains do something else to the storm's moist air",
      "Air meeting a slope is forced UPWARD — orographic lifting",
      "Rising air cools, its vapor condenses, and rain falls — heavily",
      "So over mountains: wind goes DOWN, rain goes UP",
      "A weaker-wind typhoon can be a worse flood danger after crossing mountains"],
      "This is the twist that traps people: weaker does not mean safer.",
      "Wind down, rain — what? Say it together.", "the arrows rising up the slope in the diagram",
      img="orographic.png")
slide("Windward and Leeward", ["Windward side: the slope FACING the incoming storm — it gets the heavier rain",
      "Leeward side: the sheltered slope behind the range — less rain",
      "Same storm, same hour, two very different towns",
      "For Bislig: Pacific weather meets the hills behind our city — we are a windward-facing coast"],
      "Bislig faces the Pacific with hills at its back. We live on the windward side of our own story.",
      "Which side of a range gets more rain? Which side is our coast like?", "the windward and leeward labels in the diagram",
      img="orographic.png")
slide("Leg Analysis · Legs 1–2 (Card B)", ["Leg 1 (Points 2→4, open warm sea): STRONGER — fuel connected the whole way",
      "Leg 2 (Points 6→7, landfall + mountains): WEAKER — fuel cut, friction, spiral disrupted",
      "Your turn in class: write each verdict BEFORE checking the wind column",
      "Then verify: 75→130 rising on Leg 1; 140→85 falling on Leg 2. Prediction meets data"],
      "Predict first, then check the data. That order is what makes it science.",
      "Which leg's verdict surprised you when the numbers confirmed it?", "the two verdicts and their reasons",
      panel=["CARD B RULE", "Verdict FIRST", "Reason SECOND", "Data check LAST", "Never reverse it"])
slide("Leg Analysis · Legs 3–4 (Card B)", ["Leg 3 (Points 7→8, back over the sea): ABOUT THE SAME, or slightly stronger",
      "The hose reconnects — but an engine does not restart at full power instantly",
      "Our data: 85 → 80 km/h. Still fading slightly before it can rebuild",
      "Leg 4 (crossing a high range): wind WEAKER, windward rain HEAVIER"],
      "Leg 3 catches the 'instant comeback' idea. Rebuilding takes warm water and time.",
      "If Leg 3 had shown 85 → 150 in twelve hours, what would you suspect about the data?", "the Leg 3 verdict and the wind readings",
      write="Back over warm water, a weakened typhoon re-intensifies only gradually.")
slide("The Instant-Comeback Trap", ["Claim: “Once it is back over the sea, it is a full typhoon again right away.”",
      "Wrong. Re-intensification is gradual — the storm must rebuild its spiral over warm water",
      "Hours to days, not minutes",
      "Forecasters watch for it — but nobody assumes it"],
      "Gradual, not instant. This exact trap is in the summative test.",
      "What two things does a weakened storm need to rebuild?", "the word 'gradually' in the second bullet",
      panel=["NEEDS TO REBUILD", "1 · Warm water", "2 · Time", "3 · Its spiral shape", "No shortcut exists"])
slide("✔ Check · Read This Leg", ["A typhoon at 160 km/h crosses a wide, mountainous landmass for one full day, then exits over a warm sea. Twelve hours later it is measured at 95 km/h.",
      "Is the 95 km/h reading believable? Answer: YES",
      "Reason: land cut the fuel and the mountains disrupted it (160 falling); twelve hours at sea is too short for a full rebuild (still only 95)"],
      "If you can judge this leg, Session 2's idea is yours.",
      "Which of the two numbers tells the land story? Which tells the sea story?", "the two wind readings in the stem",
      color=GREEN)
slide("✔ Session 2 Exit Check", ["Write one leg verdict with its reason: a storm crosses from warm sea onto a flat island, then over the island's high range",
      "Full answer needs: fuel cut (sea→land), disruption (range), and the rain warning for the windward towns",
      "Score 0–3: one point per correct piece"],
      "Exit checks are scored 0–3 today — the guide is on screen so there are no surprises.",
      "Say your three pieces to your seatmate in order before writing.", "the three scored pieces",
      color=GREEN)

slide("Bislig Link · Our Own Coast and Hills", ["Bislig faces the Pacific — storms reach us still fed by warm water",
      "The hills behind the city lift the storm's moist air as it comes ashore",
      "So our local dangers pair up: strong wind from the sea side…",
      "…and heavy rain, floods, and landslide risk where the land rises",
      "That pairing is exactly why Session 4 uses our school's own hazard map"],
      "Our geography is this lesson, drawn around our own city.",
      "Which of our two local dangers comes from the sea? Which from the hills?", "the two dangers in the bullets",
      panel=["BISLIG", "Sea side: WIND", "Hills: RAIN", "Both at once —", "plan for both"])

# ============================================================ SESSION 3
divider(3, "Signals and the BEFORE Phase", "Reading PAGASA's warnings — and acting while there is still time",
        "A track and its effects are only useful if people act in time. Today: the warning system.")
slide("Session 3 · Goals", ["Read a PAGASA bulletin line: name, category, winds, signal, lead time",
      "Match each wind signal (Nos. 1–5) to its wind range and lead time",
      "State what a signal does NOT measure",
      "List the BEFORE-phase measures for home and school"],
      "Signals turn a forecast into a decision. By the end you can read one like an official.",
      "What signal numbers have you heard at home? What did your family do?", "the four goals",
      panel=["A SIGNAL TELLS YOU", "How strong (wind)", "How soon (hours)", "So you can ACT", "in the right phase"])
slide("Anatomy of a Bulletin", ["A PAGASA tropical cyclone bulletin carries, in order:",
      "The local name and category (e.g., Typhoon “Sinta”)",
      "Its position (latitude/longitude) and maximum winds",
      "Its movement — direction and speed",
      "The wind signals raised over each province, and rainfall warnings",
      "Everything Sessions 1–2 taught you to read, in one official page"],
      "A bulletin is our whole unit in one page: track, strength, signals, rain.",
      "Which line of a bulletin uses your Session 1 skill? Which uses Session 2?", "each bulletin element as you read it",
      panel=["BULLETIN = ", "Track (S1)", "+ Strength (S2)", "+ Signals (S3)", "+ Rain warnings", "All official, all free"])
slide("The TCWS Table · Signals 1–2", ["Signal No. 1: winds 39–61 km/h, expected within 36 hours",
      "Meaning: winds are coming — prepare, monitor bulletins",
      "Signal No. 2: winds 62–88 km/h, expected within 24 hours",
      "Meaning: strong winds are near — secure the house, be ready to evacuate",
      "Notice: as the number rises, winds rise and lead time shrinks"],
      "Two columns matter: wind range and lead time. Read signals by the table, not by feel.",
      "Signal 2 gives you how many hours to prepare?", "the chart — the first two bars",
      img="tcws-chart.png")
slide("The TCWS Table · Signal 3", ["Signal No. 3: winds 89–117 km/h, expected within 18 hours",
      "That wind range is severe tropical storm to typhoon strength",
      "Meaning: dangerous winds — evacuation of exposed areas is expected",
      "By Signal No. 3, classes are suspended at every level — but ours stop earlier: Signal No. 2 already suspends kindergarten to senior high school, including Grade 8",
      "If Signal No. 3 is over your province, BEFORE-phase time is almost over"],
      "Signal 3 is the last call. Preparations should already be done.",
      "Why is 18 hours of lead time less comfortable than it sounds?", "the Signal No. 3 bar and its lead time",
      img="tcws-chart.png")
slide("The TCWS Table · Signals 4–5", ["Signal No. 4: winds 118–184 km/h, expected within 12 hours",
      "Full typhoon strength — very dangerous; be in a strong, safe shelter",
      "Signal No. 5: winds 185 km/h or more, expected within 12 hours",
      "Super typhoon conditions — the highest warning PAGASA gives",
      "At Signals 4–5 there is no more BEFORE. There is only DURING"],
      "The scale tops out at 5. There is no Signal 6 — another common wrong claim.",
      "What wind speed starts Signal No. 5?", "the top two bars of the chart",
      img="tcws-chart.png", write="Signal No. 3 = 89–117 km/h within 18 hours. Signal No. 5 = 185 km/h or more.")
slide("What a Signal Does NOT Measure", ["The signal is built on WIND: how strong, how soon",
      "It does not tell you how much RAIN will fall",
      "Heavy rain has its own PAGASA heavy rainfall warnings",
      "Floods can be severe even under Signal No. 1, if the rain warning is high",
      "Read BOTH warnings, every time"],
      "Signal equals wind. Rain equals its own warning. Mixing them up is Diagnosis number four.",
      "A province is under Signal No. 1 with a red rainfall warning. Is it safe from floods?", "the two warning types in the bullets",
      write="The signal measures wind. Heavy rain is warned separately.")
slide("Lead Time · The Real Gift", ["Lead time is the hours between the warning and the winds",
      "36 hours (Signal 1) is time to shop, charge, secure, and decide",
      "12 hours (Signals 4–5) is time only to shelter",
      "Prepared families spend lead time early, while it is cheap",
      "Every BEFORE action in this session is a way of spending lead time well"],
      "Lead time is the gift inside every signal. The BEFORE phase is how you spend it.",
      "Your family hears Signal No. 2 at breakfast. By when must preparation be done?", "the lead-time figures as you read them",
      panel=["SPEND IT EARLY", "36 h: prepare fully", "24 h: secure + ready", "18 h: evacuate if told", "12 h: shelter only"])
slide("BEFORE · At Home", ["Pack a go-bag: food, water, medicines, important documents",
      "Secure the roof; bring in or tie down loose objects",
      "Charge phones and power banks; prepare flashlights",
      "Store clean drinking water",
      "Monitor PAGASA bulletins — official sources only, not rumors"],
      "Five home actions. All of them are cheap in the BEFORE phase and impossible in the DURING phase.",
      "Which of these five would your family finish first? Which last?", "each action as you read it",
      panel=["THE GO-BAG", "Food + water", "Medicines", "Documents", "Flashlight", "Ready by the door"])
slide("BEFORE · Know Your Evacuation", ["Know the nearest evacuation center BEFORE you need it",
      "Know the route — and a second route if the first floods",
      "When authorities advise evacuation, go EARLY",
      "Evacuating through rising water is the dangerous version of the same trip",
      "Early is not panic. Early is the plan working"],
      "The evacuation decision has a correct time: as soon as advised, before water rises.",
      "Why is the same trip safe at noon and dangerous at midnight?", "the word EARLY in the third bullet",
      write="Evacuate early, when advised — before the water rises.")
slide("✔ Check · Signal Reading", ["PAGASA raises Signal No. 3 over your province. A neighbor says: “Only 18 hours — and it is just wind, the rain will be light.”",
      "Two errors hide in that sentence. Find them",
      "Error 1: 18 hours is short, not long — BEFORE time is nearly over",
      "Error 2: the signal says nothing about rain — check the rainfall warning"],
      "Both errors in one sentence — and both are in this week's checks.",
      "Which error is about time? Which is about what the signal measures?", "the two errors listed",
      color=GREEN)
slide("✔ Check · Phase Sort", ["Boil drinking water — BEFORE, DURING, or AFTER?",
      "Answer: AFTER (water is boiled once supply may be contaminated)",
      "Pack a go-bag — BEFORE. Stay indoors — DURING. Report damage — AFTER",
      "Phase errors are timing errors: the right action at the wrong time can fail"],
      "Sorting actions by phase is a summative skill. Practice it out loud now.",
      "One more: 'charge the power bank' — which phase? Why?", "the four sorted examples",
      color=GREEN)
slide("✔ Session 3 Exit Check", ["Given: Signal No. 2 is raised. State (a) the wind range, (b) the lead time, (c) one BEFORE action it should trigger",
      "Answers: 62–88 km/h · within 24 hours · any correct BEFORE action",
      "Score 0–3: one point per correct piece"],
      "Three pieces, three points. Table recall plus one action.",
      "Say the wind range and lead time together, from the table in your head.", "the three scored pieces",
      color=GREEN)

slide("Bulletin Practice · Read It Like an Official", ["“Typhoon ‘Sinta’ — center at 13° N, 127° E; maximum winds 150 km/h; moving west-northwest. Signal No. 3 over Surigao del Sur.”",
      "Name + category: Typhoon “Sinta” · Position: 13° N, 127° E (our Point 5!)",
      "Winds: 150 km/h — typhoon strength, matches the track's peak",
      "Signal: No. 3 — the peak point is when our province must be ready",
      "One line of a bulletin uses every skill from Sessions 1–3"],
      "This bulletin line is our own practice track at its peak. Nothing here is new — that is the point.",
      "Which part of the line came from Session 1? Session 2? Session 3?", "each decoded element as you read it",
      img="track-build2.png")

# ============================================================ SESSION 4
divider(4, "DURING, AFTER, and Our Own Hazard Map", "Surviving the storm — and reading the map our own school made",
        "Before is done. Today: what to do while the storm is here, after it leaves, and what our own school map tells us.")
slide("Session 4 · Goals", ["Sequence the DURING measures in order",
      "Sequence the AFTER measures in order",
      "Explain why the calm eye is not the end of the storm",
      "Read our school's June hazard map and link two hazards to their measures"],
      "The last goal uses real local data — a map made by students of this school.",
      "What is the first thing your family does when the storm arrives?", "the four goals",
      panel=["TODAY'S DATA", "Not a textbook map —", "OUR school's map", "Made in June", "Used today"])
slide("DURING · Stay Inside, Stay Informed", ["Stay indoors, away from windows",
      "Keep monitoring official bulletins — battery radio or phone",
      "Stay away from floodwater and fallen wires",
      "Do not travel; do not go to the shore to watch",
      "Keep the go-bag and flashlight within reach"],
      "During is the shortest list and the strictest: inside, informed, away from water and wires.",
      "Which of these five is about information? Which are about location?", "each DURING action",
      panel=["DURING", "Inside", "Informed", "Away from water", "Away from wires"])
slide("The Eye Trap · Part 1: The Calm", ["Mid-storm, the wind suddenly drops. The rain stops. The sky may even clear",
      "It feels like the typhoon has ended",
      "It has not. You are inside the EYE — the calm center (Week 1)",
      "The storm is arranged in a ring around you, and the ring is still coming"],
      "The calmest moment of a typhoon is one of its most dangerous — because of what people do in it.",
      "From Week 1: what part of the storm surrounds the eye?", "the word EYE in the third bullet",
      write="The calm eye is a pause, not the end.")
slide("The Eye Trap · Part 2: The Eyewall Returns", ["The eye passes in minutes to about an hour",
      "Then the other side of the EYEWALL arrives — the strongest winds of the whole storm",
      "Winds return from the opposite direction, catching loosened roofs and trees",
      "People caught outside in the calm are caught by the worst of the storm",
      "Rule: if you sheltered for the first half, shelter for the second"],
      "The eyewall comes twice. Shelter through both passes.",
      "Why do the returning winds hit from the opposite direction?", "the eyewall return in the bullets",
      panel=["EYE PASSING?", "Stay inside", "Stay sheltered", "Wait for the", "OFFICIAL all-clear", "— not the calm"])
slide("AFTER · Wait for the All-Clear", ["Do not leave shelter because the wind dropped — wait for the official announcement",
      "Authorities check roads, wires, and flood levels before the all-clear",
      "The all-clear, not the calm, ends the DURING phase",
      "Then — and only then — the AFTER measures begin"],
      "Two different 'ends' compete: the calm and the all-clear. Only one of them is official.",
      "Who announces the all-clear? Why not decide yourself?", "the all-clear in the bullets",
      write="Wait for the official all-clear before leaving shelter.")
slide("AFTER · Making Home Safe Again", ["Avoid fallen electrical wires — treat every wire as live",
      "Boil drinking water before drinking it",
      "Check the house for damage before using appliances",
      "Wear footwear outside — debris hides sharp objects",
      "Report damage and hazards to authorities; help neighbors safely"],
      "After is a careful phase, not a celebration. The hazards changed shape; they did not vanish.",
      "Which AFTER action is about water? Which about electricity?", "each AFTER action",
      panel=["AFTER", "Wires: avoid", "Water: boil", "House: check first", "Feet: protected", "Damage: report"])
slide("Our Local Data · The June Hazard Map", ["Every June, our school runs student-led school watching and hazard mapping (DepEd Order No. 23, s. 2015)",
      "A School Watching Team walks every building and open area with a checklist",
      "Hazards are plotted on a map, presented to the School Planning Team",
      "The map is posted in the school buildings — you have walked past it",
      "Today, that map is our Science data"],
      "The mapping is a June school activity. Its output — the map — is what our Science class uses now.",
      "Have you ever actually stopped and read the posted map? What is on it?", "the DO 23 facts in the bullets",
      img="hazard-map.png")
slide("Reading the Map · Typhoon Hazards", ["Flood-prone areas and clogged canals → where water will rise first",
      "Loose or detached GI sheets → what the wind can tear off",
      "Unpruned trees → what can fall on roofs and paths",
      "Posted emergency hotlines and clear exits → how help and evacuation work",
      "Each plotted hazard is a BEFORE/DURING/AFTER decision waiting to be made"],
      "Fourteen of the checklist's 37 items speak directly to typhoons and floods. These are the headline ones.",
      "Which mapped hazard matters most in the BEFORE phase? In the AFTER phase?", "each hazard line and its arrow",
      img="hazard-map.png")
slide("Hazard → Measure Matching", ["Clogged canal behind the Grade 8 building → BEFORE: report and clear it before the rains",
      "Flood-prone corridor beside the canteen → BEFORE/DURING: move stored items up; avoid the route in heavy rain",
      "Loose GI sheet → BEFORE: report for securing before winds arrive",
      "Unpruned trees near the gate → BEFORE: report for trimming; AFTER: watch for fallen branches"],
      "Every hazard on the map owns a measure and a phase. That matching is today's core skill.",
      "Pick one hazard: what is its measure, and its phase? Defend your phase.", "each hazard-to-measure line",
      write="A hazard map is a list of decisions: hazard → measure → phase.")
slide("Who Made the Map? · SSLG and the Team", ["The School Watching Team has at least 10 members, led by a moderator",
      "The learner government — the SSLG (Supreme Secondary Learner Government) — helps identify team members",
      "The SSLG presents the finished map to the School Planning Team",
      "Note the name: SSLG, the current name — older documents say SSG",
      "The map then feeds the school's improvement planning"],
      "SSLG, not SSG — the name changed in 2023, and our materials use the current one.",
      "Who presents the map, and to whom?", "the SSLG lines in the bullets",
      panel=["THE CHAIN", "Team walks (June)", "Hazards plotted", "SSLG presents", "Posted in buildings", "Science uses it"])
slide("✔ Check · The Map Decides", ["Your school's hazard map marks the corridor beside the canteen as flood-prone and the canal behind the Grade 8 building as clogged.",
      "Question: before a typhoon, which two actions does the map itself require?",
      "Answer: clear/report the clogged canal before the rains arrive; move items from the flood-prone corridor to higher ground (and plan to avoid that route)",
      "Both answers were on the map before the storm existed"],
      "This exact reasoning pattern is summative Item 25's cousin. The map is data, not decoration.",
      "Which action protects against water rising? Which against water having nowhere to go?", "the two hazards in the question",
      color=GREEN)
slide("✔ Session 4 Exit Check", ["Write: one hazard from our school map + the measure it requires + the phase it belongs to",
      "Example: loose GI sheet → report for securing → BEFORE",
      "Score 0–3: hazard (1) · measure (1) · correct phase (1)"],
      "Hazard, measure, phase — three pieces, three points.",
      "Say your three pieces aloud in order before writing.", "the three scored pieces",
      color=GREEN)

slide("The Three Phases · One Timeline", ["BEFORE (signals rising): prepare, secure, evacuate early if advised",
      "DURING (storm present): shelter inside, stay informed, never trust the calm eye",
      "AFTER (official all-clear): avoid wires, boil water, check damage, report",
      "Every action you know belongs to exactly one phase",
      "Wrong phase = right action at the wrong time = it can fail"],
      "One timeline, three phases, every action sorted. This is the performance standard of the whole term.",
      "Where does 'charge the power bank' sit? Where does 'boil water' sit?", "the three phase lines in order",
      panel=["PHASE TEST", "Ask: WHEN?", "Before it comes", "While it is here", "After it leaves", "Sort by the clock"])

# ============================================================ SESSION 5
divider(5, "DOST Support and Synthesis", "Who does what in a typhoon — and the whole week in one chain",
        "Last session: we sort out who does what, then assemble the whole week into one product.")
slide("Session 5 · Goals", ["Describe how DOST supports communities before, during, and after a typhoon",
      "Distinguish DOST's science role from the LGU/DSWD response role",
      "Assemble the week product: your traced map + a three-line safety brief",
      "State the week chain in one sentence: trace → change → warn → act"],
      "Today the week becomes one product and one sentence.",
      "Who gave your family information in the last typhoon? Who gave help?", "the four goals",
      panel=["THE WEEK CHAIN", "TRACE (S1)", "CHANGE (S2)", "WARN (S3–S4)", "ACT (S3–S4)", "SUPPORT (S5)"])
slide("DOST · The Science Department", ["DOST = Department of Science and Technology",
      "Its job in a typhoon is SCIENCE: observe, measure, warn, inform",
      "DOST-PAGASA is the agency you have used all week",
      "Other DOST agencies add hazard science — maps and data communities plan with",
      "DOST does not deliver relief goods or order evacuations — that is not its role"],
      "DOST's power is information. Knowing its boundary is as important as knowing its work.",
      "Which DOST product have you personally seen during a typhoon?", "the role boundary in the last bullet",
      panel=["DOST GIVES", "Tracking", "Bulletins", "Wind signals", "Rainfall warnings", "Hazard data"])
slide("PAGASA · Before, During, After", ["BEFORE: tracks the system, names it at PAR entry, raises signals with lead time",
      "DURING: updates bulletins as the track and strength change",
      "AFTER: issues the final advisories as the system exits or weakens",
      "The same agency follows the storm across all three phases",
      "Its bulletins are free and official — the first source, not the last rumor"],
      "One agency, all three phases. The bulletin habit is the takeaway.",
      "In which phase does PAGASA give the storm its local name?", "the three phase lines",
      img="track-full.png")
slide("Hazard Science · Planning Before Any Storm", ["DOST science agencies publish hazard maps: flood, landslide, storm-surge prone areas",
      "Communities and schools plan with them long before any typhoon forms",
      "Our school's own June hazard map (DO 23, s. 2015) works the same way, at school scale",
      "Early-warning systems turn science into sirens, messages, and signal boards",
      "Science done early is what makes the BEFORE phase possible"],
      "Hazard maps are DOST-style science at two scales: national and our own school.",
      "How is our school map like a national hazard map? How is it different?", "the two scales in the bullets",
      img="hazard-map.png")
slide("NOT DOST · The Responders", ["Evacuation orders and evacuation centers: the LGU and its DRRM office",
      "Rescue operations: LGU responders, uniformed services, volunteers",
      "Relief goods and camp support: DSWD with the LGU",
      "Road clearing and power restoration: LGU, DPWH, utilities",
      "These are response roles — essential, but a different column from science"],
      "Responders respond. If an action moves people or goods, it is almost never DOST's.",
      "A truck of relief goods arrives — whose column? A new bulletin arrives — whose column?", "the two columns: this slide vs the DOST slide",
      write="Science warns, responders respond.")
slide("Role Sort · Card E", ["“PAGASA issues Signal No. 3 over the province” → DOST-science",
      "“The mayor orders coastal barangays to evacuate” → Response (LGU)",
      "“A flood hazard map is published for the city” → DOST-science",
      "“Relief packs are distributed at the evacuation center” → Response (DSWD/LGU)",
      "Justify each sort in one line — the justification is the learning"],
      "Sort, then justify. Four cards, two columns, no middle column exists.",
      "Which card was hardest to place? What rule decided it?", "each card and its column",
      panel=["THE RULE", "Information → DOST", "People/goods →", "Response", "When unsure,", "ask: science or act?"])
slide("The Week Product · Your Safety Brief", ["Assemble: (1) your traced map from Session 1",
      "(2) a three-line safety brief for a family in a flood-prone area near our school",
      "Line 1: one signal fact (e.g., what Signal No. 2 means)",
      "Line 2: one hazard-map fact (a real mapped hazard + its measure)",
      "Line 3: one phase action, correctly timed",
      "Science you can hand to a family — that is the performance standard, demonstrated"],
      "The brief is small but complete: warn, locate, act. Three lines, three sessions of learning.",
      "Which session does each line of your brief come from?", "the three brief lines and their sources",
      panel=["BRIEF CHECK", "☐ signal fact", "☐ map fact", "☐ timed action", "☐ phases correct", "☐ readable aloud"])
slide("The Week Chain · Say It Whole", ["TRACE: nine points, entry and exit on the boundary, a name at entry",
      "CHANGE: fed by warm water, starved and broken by land, rain squeezed by mountains",
      "WARN: signals measure wind and time; rain has its own warning",
      "ACT: before, during, after — each action in its phase, evacuate early",
      "One sentence version: we trace the storm, land and water change it, signals warn us, and we act in the right phase"],
      "Five sessions, four verbs. If you can say the chain, you own the week.",
      "Close your notebook: say the chain from memory.", "the four verbs in order",
      write="Trace → Change → Warn → Act.")
slide("✔ Check · Who Does What?", ["A barangay captain needs (i) the storm's next expected position and (ii) trucks for evacuation",
      "Correct pairing: (i) DOST-PAGASA bulletin · (ii) the LGU/DRRM office",
      "Swapping them is Diagnosis #6 — science and response are different columns"],
      "This pairing is in the summative. The rule: information from science, logistics from responders.",
      "Say the rule in your own words to your seatmate.", "the correct pairing",
      color=GREEN)
slide("✔ Check · Judge the Claim", ["Claim: “The mountains protect our coastal city, so typhoons are not a flood problem here.”",
      "Verdict: PARTLY WRONG",
      "Mountains do weaken the wind — that part is true",
      "But orographic lifting increases rain on the facing slopes, so flood and landslide risk stays high",
      "Judging a claim part-by-part is HOTS work — and it is in your summative"],
      "True part, false part, verdict. That three-beat pattern answers any claim item.",
      "What is the true part? The false part? The verdict?", "the three beats in the bullets",
      color=GREEN)
slide("Bridge · Next Week: Tides", ["Next week we trade the wind for the sea itself: tides",
      "The Moon's gravity moves ocean water — two high tides a day, not one",
      "We will read real tide data for Bislig Bay, the same way we read tracking data this week",
      "Bring your data-table skills: same reading, new ocean story"],
      "Same skill, new topic: reading nature from a table of numbers.",
      "How many high tides do you think Bislig gets in one day? Remember your guess next week.", "the two-high-tides line",
      color=TEAL)
slide("✔ Session 5 Exit Check", ["Write the week chain in one sentence — trace, change, warn, act — naming one fact per link",
      "Example: “We trace a typhoon's PAR track (entry between Points 2–3); land starves it while mountains squeeze out rain; Signal No. 3 means 89–117 km/h within 18 hours; so we evacuate early, before the water rises.”",
      "Score 0–3: chain complete (1) · facts accurate (1) · phases in order (1)"],
      "The last exit check of the week is the whole week in one sentence.",
      "Read your sentence aloud to your seatmate — does every link have its fact?", "the example sentence, link by link",
      color=GREEN)

slide("BEFORE · At School", ["Bring in or secure loose items in the classroom and grounds",
      "Check the rooms below the loose GI sheet on the hazard map — report it before winds rise",
      "Know the school's release-to-parents system during emergencies (it is on the hazard checklist)",
      "Take home what you need: classes may be suspended as signals rise",
      "School preparation uses the same map we read in Session 4 — BEFORE work starts from it"],
      "School has a BEFORE list too, and it starts from our own hazard map.",
      "Which school BEFORE action comes directly from a mapped hazard?", "the GI sheet line and the Session 4 link",
      img="hazard-map.png")
slide("DURING · If You Are Caught Outside", ["Move to the nearest strong building — do not try to outrun the storm home",
      "Stay away from rivers, canals, and the shore — water rises faster than you expect",
      "Avoid fallen wires and leaning poles; never touch a wire with a stick or hand",
      "If flooding enters the building, move UP, not out",
      "Wait for rescuers or the all-clear rather than wading through floodwater"],
      "The plan is to never be outside — but know the fallback if a storm catches you.",
      "Floodwater is rising outside a building you are in. Up or out — which, and why?", "the move-UP line",
      panel=["CAUGHT OUTSIDE?", "Strong building", "Away from water", "Wires: hands off", "Go UP, not out", "Wait for rescue"])
slide("Synthesis · What If Sinta Came to Bislig?", ["Use the track: Sinta peaked at 150 km/h at 13° N, 127° E — our latitude, our side of the Pacific",
      "A system on that heading reaches the Surigao coast in about a day",
      "Signals would climb: No. 1 (36 h) → No. 2 (24 h) → No. 3 (18 h) as it nears",
      "Our BEFORE list, evacuation routes, and hazard-map measures would all activate in that order",
      "This is why we practiced on a fictional storm: the real one will not wait for us to learn"],
      "Close the week by aiming the whole chain at our own city. The practice was rehearsal.",
      "From the peak point, how long roughly until a storm like Sinta could reach us?", "the timeline in the bullets",
      img="track-full.png")

# ============================================================ REFERENCES
s = prs.slides.add_slide(BLANK)
add_title_bar(s, "References")
tb = s.shapes.add_textbox(Inches(0.45), Inches(1.3), Inches(12.4), Inches(5.6))
tf = tb.text_frame; tf.word_wrap = True
refs = [
 "DepEd, Dynamic Learning Program – Budget of Work: Science, Grade 8 Quarter 3 – Earth and Space (typhoon targets 21–33; Term 3 Weeks 1–2).",
 "DepEd, Lesson Exemplar for Science 8 Q3, Lesson 5 of 8 — Typhoon Formation and Impact of Landmasses and Bodies of Water (second half: landform/water effects), SY 2025–2026, DepEd NCR LRMS.",
 "DepEd, Lesson Exemplar for Science 8 Q3, Lesson 6 of 8 — Precautionary Measures Before, During, and After a Typhoon, SY 2025–2026, DepEd NCR LRMS.",
 "DOST-PAGASA, Tropical Cyclone Wind Signals (TCWS) and tropical cyclone bulletin references, pagasa.dost.gov.ph (wind ranges and lead times as tabulated in Card C).",
 "DepEd Order No. 23, s. 2015 — Student-Led School Watching and Hazard Mapping (source of the school's June hazard map used as local data in Session 4; learner government written as SSLG per the 2023 renaming).",
 "DepEd YouTube alignment (checked 2026-12-03, standing rule): King Juan Learnings, “PART 2 Grade 8 Understanding Typhoons in the Philippines / DepEd Matatag” — PAR, bulletin reading, typhoon tracking, TCWS, safety tips (aligns with Sessions 1, 3, 4); Sir Wowie Studios, “Quarter 3: Science 8 Week 5 — Factors Affecting Typhoon Formation” — impact of land masses and bodies of water (aligns with Session 2). Week 1 channels (The Learning Bees) had no separate Week 2 typhoon-safety lesson surfaced in the check.",
 "Tracking data, practice system “Sinta,” and all map sketches are fictional practice material with realistic values, drawn for this package (landmass outlines are stylized sketches, not survey maps).",
]
for i, t in enumerate(refs):
    p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
    p.space_after = Pt(10)
    r = p.add_run(); r.text = "•  " + t; r.font.size = Pt(20); r.font.color.rgb = DARK
notes(s, "Sources for the week, including the DepEd YouTube alignment check done before building.",
      "Which source would you open first to verify a wind signal?", "the PAGASA reference line")

# ============================================================ AUDIT + SAVE
from pptx.enum.shapes import MSO_SHAPE_TYPE
def walk(shapes):
    for sh in shapes:
        if sh.shape_type == MSO_SHAPE_TYPE.GROUP:
            yield from walk(sh.shapes)
        else:
            yield sh

slides = list(prs.slides)
ref_idx = len(slides) - 1
small, nonotes = [], []
for i, s in enumerate(slides):
    if not s.has_notes_slide or not s.notes_slide.notes_text_frame.text.strip():
        nonotes.append(i + 1)
    if i == ref_idx: continue
    for sh in walk(s.shapes):
        if sh.has_text_frame:
            for p in sh.text_frame.paragraphs:
                for r in p.runs:
                    if r.font.size is not None and r.font.size < Pt(24):
                        small.append((i + 1, r.text[:30], r.font.size.pt))
print(f"slides: {len(slides)} | notes missing: {nonotes} | runs <24pt outside References: {len(small)}")
for x in small[:10]: print("  SMALL:", x)
assert not small and not nonotes
prs.save(OUT)
print("saved", OUT)
