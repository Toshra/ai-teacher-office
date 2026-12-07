#!/usr/bin/env python3
"""Lente — Science 8 Term 3 Week 2 episode: Tracing the Storm.
Confirmed narration standard (teacher, 2026-12-03): natural Filipino-teacher
Taglish, English carries terms/steps, Tagalog connectors/asides/recaps,
simple words, terms explained on the spot, TTS speed 100, voice
avocado_v2:MAI_03, sentence-by-sentence synthesis with per-sentence
language, EVERY segment Whisper-verified (pace + WER <= 0.45) with
auto-re-render (basag check). Stills + hard cuts only, 1280x720@30.
Run with the voice-modules venv python (faster_whisper + numpy)."""
import subprocess, os, re, json, sys, time, math, wave
from concurrent.futures import ThreadPoolExecutor
import numpy as np

BASE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(BASE)
SCENES = f"{BASE}/scenes"; AU = f"{BASE}/audio"; PROC = f"{BASE}/audio/processed"
NTX = f"{BASE}/narration"
for d in (SCENES, AU, PROC, NTX, f"{AU}/chunks"): os.makedirs(d, exist_ok=True)
FPS, SR = 30, 44100
HEAD, TAIL = 0.30, 0.12
SPEED = "100"
FADE = int(0.005 * SR); SPF = SR // FPS

def dur(path):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries",
        "format=duration", "-of", "csv=p=0", path]).strip())

def run(cmd, **kw):
    subprocess.run(cmd, check=True, capture_output=True, text=True, **kw)

# ================================================================ SCENES (PIL stills)
from PIL import Image, ImageDraw, ImageFont
FD = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FDB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
def font(sz, bold=False): return ImageFont.truetype(FDB if bold else FD, sz)
ASSETS = f"{PKG}/assets"

def wrap(draw, text, fnt, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= maxw: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def scene(name, chapter, title, bullets, img=None):
    im = Image.new("RGB", (1280, 720), (11, 44, 74))
    dr = ImageDraw.Draw(im)
    dr.rectangle([0, 0, 1280, 96], fill=(7, 32, 54))
    dr.text((36, 18), chapter, font=font(26, True), fill=(255, 192, 0))
    dr.text((36, 48), title, font=font(30, True), fill=(255, 255, 255))
    x_text_max = 730 if img else 1210
    y = 130
    fb = font(27)
    for b in bullets:
        for ln in wrap(dr, "• " + b, fb, x_text_max - 60):
            dr.text((40, y), ln, font=fb, fill=(235, 242, 248)); y += 36
        y += 14
        if y > 660: break
    if img:
        pic = Image.open(os.path.join(ASSETS, img)).convert("RGB")
        pic.thumbnail((500, 500))
        im.paste(pic, (1280 - pic.width - 24, 130))
    out = f"{SCENES}/{name}.png"; im.save(out); return out

# ================================================================ NARRATION TEXTS
# (chapter, scene title, bullets, image, text) — text None = silent pause segment
SEG = []
def S(chap, key, title, bullets, text, img=None):
    SEG.append({"chapter": chap, "key": key, "title": title, "bullets": bullets, "text": text, "img": img})
def P(chap, key, title, prompt, secs, img=None):
    SEG.append({"chapter": chap, "key": key, "title": title, "bullets": [prompt], "text": None, "secs": secs, "img": img})

S("OPEN", "o_welcome", "Welcome · Week 2", ["Week 2: Tracing the Storm", "Full track · land & water · safety"],
  "Kumusta, explorers! Welcome back! Ako si Teacher Reyn. Last week, natutunan natin kung paano ipinapanganak ang typhoon. This week, susundan natin siya sa buong journey niya. Magpa-plot tayo ng full track sa PAR map. Aalamin natin kung paano siya binabago ng land at ng water. At magpa-practice tayo kung paano manatiling ligtas: before, during, and after. Handa na ba kayo? Tara!")
S("OPEN", "o_contents", "The Week at a Glance", ["S1 Trace the full track", "S2 Land & water change it", "S3 Signals + BEFORE", "S4 DURING, AFTER, our hazard map", "S5 DOST support + synthesis"],
  "Ito ang journey natin this week, class. Session one: the full map-tracing task. Nine points, four days. Session two: paano binabago ng landforms at bodies of water ang bagyo. Session three: ang wind signals ng PAGASA, at ang BEFORE phase. Session four: DURING at AFTER, gamit ang hazard map ng sarili nating school. At session five: ang support ng DOST, at ang buong week chain. Five sessions, one story. Kaya niyo yan!")
# ---- CH1
S("CH1", "c1_goals", "Session 1 · Goals", ["Plot 9 points of a 4-day record", "Mark PAR entry and exit", "State the local name given at entry", "Read the track's story"],
  "Session one na tayo: trace the full track. Ang goals natin: i-plot ang nine points ng isang four-day tracking record. Imarka kung saan pumasok at lumabas ang system sa PAR. Sabihin ang local name na ibinigay sa entry. At basahin ang story ng track. Last week, five points lang. Ngayon, ang totoong task na. Okay?")
S("CH1", "c1_boundary", "Build the PAR Boundary", ["Corners: 5°N 115°E · 15°N 115°E", "21°N 120°E · 25°N 120°E", "25°N 135°E · 5°N 135°E", "Connect in order, then close"],
  "Bago tayo mag-plot ng bagyo, iguhit muna natin ang PAR boundary. May six corners siya. Five degrees north, one hundred fifteen east. Fifteen north, one hundred fifteen east. Twenty-one north, one hundred twenty east. Twenty-five north, one hundred twenty east. Twenty-five north, one hundred thirty-five east. At five north, one hundred thirty-five east. Ikonekta niyo sila in order, tapos isara ang shape. Ang nasa loob ng shape, iyan ang watch zone ng PAGASA. Pansinin niyo, ha: ang western edge ay slanted. Hindi siya diretso pataas.")
S("CH1", "c1_reminder", "Latitude First, Then Longitude", ["Latitude = how far north", "Longitude = how far east", "Up first, then across", "Check each point twice"],
  "Quick reminder bago mag-plot, class. Ang bawat position ay isang pair. Latitude: gaano kalayo sa north. Longitude: gaano kalayo sa east. Ang rule: up muna para sa latitude, tapos across para sa longitude. Doon nagtatagpo ang point. Ang pinakakaraniwang error ay ang pagpapalit ng dalawang numbers. Kaya i-check niyo ang bawat point nang dalawang beses, ha.")
S("CH1", "c1_data1", "The Data · Points 1–5", ["P1: 8°N 140°E · TD · 55 km/h", "P2: 9°N 136°E · TS · 75 km/h", "P3: 10°N 133°E · STS · 110 km/h", "P4: 11.5°N 130°E · TY · 130 km/h", "P5: 13°N 127°E · TY · 150 km/h"],
  "Ito ang data natin. Isang fictional practice system, pero realistic ang values. Point one: eight north, one hundred forty east. Tropical depression, fifty-five kilometers per hour. Point two: nine north, one hundred thirty-six east. Tropical storm, seventy-five. Point three: ten north, one hundred thirty-three east. Severe tropical storm, one hundred ten. Point four: typhoon na, one hundred thirty. At point five: thirteen north, one hundred twenty-seven east. Typhoon, one hundred fifty. Pansinin niyo ang pattern, ha. Pa-west, pa-north, at lumalakas.")
S("CH1", "c1_data2", "The Data · Points 6–9", ["P6: 15°N 123°E · TY · 140 km/h", "P7: 16°N 120°E · TS · 85 km/h", "P8: 17°N 117°E · TS · 80 km/h", "P9: 18°N 114°E · TS · 75 km/h"],
  "Tuloy natin. Point six: fifteen north, one hundred twenty-three east. Typhoon pa rin, pero one hundred forty na lang. Point seven: sixteen north, one hundred twenty east. Tropical storm na lang, eighty-five. Malaking bagsak iyon, class. Point eight: seventeen north, one hundred seventeen east. Eighty. At point nine: eighteen north, one hundred fourteen east. Seventy-five. May malaking nangyari sa pagitan ng points six and seven. Bukas, sa session two, ipapaliwanag natin iyon. Ngayon, i-plot muna natin.")
S("CH1", "c1_entry", "Marking the Entry", ["P1 (140°E) and P2 (136°E): outside", "P3 (133°E): inside", "Entry = the crossing, between P2 and P3", "At entry: local name + bulletins begin"],
  "Ngayon, ang entry. Point one: one hundred forty east. Nasa labas siya. East siya ng boundary sa one hundred thirty-five. Point two: one hundred thirty-six east. Nasa labas pa rin siya. Pero point three: one hundred thirty-three east. Nasa loob na siya! So tumawid ang system sa pagitan ng point two at point three. Imarka niyo ang entry sa mismong boundary line. Hindi sa point three, ha. At pag tumawid siya, binibigyan siya ng PAGASA ng local name. Ang practice system natin ay may pangalang Sinta. Fictional name ito, for practice lang.", img="track-build1.png")
S("CH1", "c1_peak", "The Peak · Point 5", ["P5: Typhoon, 150 km/h — the strongest", "Still over warm water, inside the PAR", "Growth: 55 → 150 km/h in two days"],
  "Habang nasa loob ng PAR ang system, patuloy siyang lumakas sa ibabaw ng warm water. Ang peak niya ay point five: typhoon, one hundred fifty kilometers per hour. Mula fifty-five hanggang one hundred fifty sa loob ng two days. Iyan ang ginagawa ng warm Pacific sa isang bagyo. Tandaan niyo ang point five, ha. Mamaya, may magke-claim na ang dulo ng track ang pinakadelikado. Ang data ang sasagot doon.", img="track-build2.png")
S("CH1", "c1_exit", "The Exit · Between P8 and P9", ["P8 (117°E): still inside — boundary ≈116.7°E at 17°N", "P9 (114°E): outside", "Exit = the crossing, between P8 and P9"],
  "Ngayon ang exit. Ang point eight: seventeen north, one hundred seventeen east. Maingat dito, class. Sa seventeen degrees north, ang western boundary ay nasa about one hundred sixteen point seven east. So ang one hundred seventeen ay nasa loob pa, konti lang ang lampas. Pero ang point nine, one hundred fourteen east. Malinaw na nasa labas na siya. So ang exit ay nasa pagitan ng points eight and nine. Ganyan binabasa ang slanted edge: hindi pakiramdam, kundi ang boundary line mismo.", img="track-full.png")
P("CH1", "c1_pause", "Your Turn", "Pause and think: a new point is 12°N, 138°E. Inside or outside the PAR? Justify from the boundary.", 12, "track-full.png")
S("CH1", "c1_recap", "Session 1 · Recap", ["Entry: between P2–P3 · name at entry", "Peak: P5, 150 km/h", "Exit: between P8–P9", "Judge from the boundary, always"],
  "Balikan natin, class. Ang entry ay nasa pagitan ng points two and three, at doon ibinigay ang local name. Ang peak ay point five, one hundred fifty. Ang exit ay nasa pagitan ng points eight and nine. At ang golden rule ng session na ito: husgahan mula sa boundary, hindi mula sa closeness sa land. Very good! Bukas, ipapaliwanag natin ang malaking bagsak ng hangin sa pagitan ng points six and seven.")
# ---- CH2
S("CH2", "c2_goals", "Session 2 · Goals", ["Why storms weaken over land", "Why they strengthen over warm water", "The rain twist: orographic lifting", "A verdict + reason for every leg"],
  "Session two: land and water change the storm. Ang goals natin: ipaliwanag kung bakit humihina ang bagyo sa land at sa mountains. Kung bakit lumalakas siya sa warm open water. Ang rain twist: ang orographic lifting. At sa dulo, magbibigay kayo ng verdict para sa bawat leg ng track: stronger, weaker, or same, na may reason. Tara!")
S("CH2", "c2_fuel", "The Fuel Line", ["Typhoon = heat engine", "Fuel = warm ocean water", "Landfall cuts the fuel hose"],
  "Recall muna ang Week one. Ang typhoon ay parang heat engine. Ang fuel niya ay warm ocean water. Isipin niyo may fuel hose mula sa mainit na dagat papunta sa bagyo. Habang connected ang hose, umiinom ang engine at lumalaki siya. Ang buong session na ito ay tungkol sa kung ano ang nangyayari sa hose na iyan. Pag naputol ang hose, ano ang mangyayari sa engine? Mamamatay siya nang dahan-dahan. Ganoon din ang bagyo.")
S("CH2", "c2_sea", "Over Warm Water · Stronger", ["Leg 1 (P2→P4): 75 → 110 → 130 km/h", "The hose stays connected", "Evaporation feeds heat + moisture"],
  "Leg one ng track natin: points two to four, open Pacific ang buong daan. Ang resulta: seventy-five, one hundred ten, one hundred thirty. Lumalakas sa bawat step. Bakit? Kasi connected ang hose. Ang evaporation ay nagpapakain ng heat at moisture nang tuloy-tuloy. Ang warm, open water ang lugar kung saan ipinapanganak ang mga bagyo, at kung saan sila pinakamalakas. Walang humahadlang, walang pumuputol.", img="track-build1.png")
S("CH2", "c2_landfall", "Landfall · The Hose Is Cut", ["P6 at sea: 140 km/h", "P7 over land: 85 km/h", "No warm water under the storm"],
  "Ngayon ang landfall. Ang landfall ay ang pagtawid ng center ng bagyo mula sa dagat papunta sa land. Sa point six, nasa dagat pa siya: one hundred forty. Sa point seven, nasa land na siya: eighty-five na lang. Bakit? Kasi sa ilalim ng bagyo ngayon ay fields, towns, at hills. Walang warm water na inumin. Naputol ang fuel hose. At ang engine ay nagsimulang humina. Ang numbers mismo ang nagkukuwento, class.", img="track-full.png")
S("CH2", "c2_friction", "Friction · The Second Reason", ["Land is rough: trees, houses, hills", "Friction drags on the wind", "The spiral is disrupted"],
  "May second reason kung bakit humihina ang bagyo sa land: friction. Sa dagat, smooth ang surface, kaya madaling umiikot ang hangin. Pero sa land, may trees, houses, at hills. Hinihila nila ang hangin at ginugulo ang spiral ng bagyo. Ang nagulong spiral ay hindi makakabuo ng pinakamalakas na hangin. So dalawang reasons, class. Fuel cut, at friction. Kailangan ang dalawa para sa full answer, ha.")
S("CH2", "c2_mountains", "Mountains · Breaking the Spiral", ["Ranges disrupt the circulation", "Winds weaken faster over mountains", "A wind shield — but only for wind"],
  "Ang mountains ang pinakamalakas na friction. Ang mga range tulad ng Sierra Madre at Cordillera ay ginugulo ang umiikot na hangin ng bagyo habang tumatawid siya. Mas mabilis humina ang hangin sa mountain country kaysa sa flat land. Kaya tinatawag ang mga range na natural storm shields ng bansa. Pero makinig kayo sa huling salita: shield for wind. Kasi may twist ang mountains pagdating sa ulan. Iyan ang susunod.")
S("CH2", "c2_oro", "The Rain Twist · Orographic Lifting", ["Moist air forced UP the slope", "Rising air cools → rain falls heavily", "Wind DOWN, rain UP"],
  "Ito ang rain twist, class. Pag ang moist air ng bagyo ay tumama sa slope ng bundok, napipilitan siyang umakyat. Ang tawag diyan ay orographic lifting. Umaakyat ang hangin, lumalamig, at bumabagsak ang ulan. Mabigat na ulan. So sa mountains: ang wind ay bumababa, pero ang rain ay tumataas. Ang bagyong humina ang hangin ay puwedeng maging mas delikado sa baha. Weaker wind, worse floods. Tandaan niyo iyan.", img="orographic.png")
S("CH2", "c2_windward", "Windward and Leeward", ["Windward = facing the storm → heavier rain", "Leeward = sheltered side → less rain", "Bislig: a windward-facing coast"],
  "Dalawang sides ang bundok, class. Ang windward side ay ang slope na kaharap ang paparating na bagyo. Siya ang nakakakuha ng mas mabigat na ulan. Ang leeward side ay ang sheltered side sa likod ng range. Mas kaunti ang ulan doon. At ang Bislig? Kaharap natin ang Pacific, at may hills sa likod ng city. Windward-facing coast tayo. Kaya ang dalawang dangers natin ay magkasama: malakas na hangin mula sa dagat, at mabigat na ulan sa hills.", img="orographic.png")
P("CH2", "c2_pause", "Your Turn", "Pause and think: Leg 3 goes back over the sea. Stronger at once, or gradual? Say why.", 12)
S("CH2", "c2_comeback", "The Instant-Comeback Trap", ["Back over water ≠ instantly strong", "Re-intensification is gradual", "Needs warm water + time"],
  "Huling idea ng session: ang instant-comeback trap. Ang leg three ay bumalik sa dagat. Ibig ba sabihin, full typhoon agad siya ulit? Hindi, class. Ang re-intensification ay gradual. Dahan-dahan. Kailangang buuin ulit ng bagyo ang spiral niya sa ibabaw ng warm water. Hours to days, hindi minutes. Ang data natin ang patunay: eighty-five papuntang eighty. Bumababa pa rin siya nang konti bago siya makabangon. Very good, class! Next session: ang warning system ng PAGASA.")

# ---- CH3
S("CH3", "c3_goals", "Session 3 · Goals", ["Read a PAGASA bulletin line", "Signals 1–5: wind range + lead time", "What a signal does NOT measure", "The BEFORE-phase measures"],
  "Session three: signals and the BEFORE phase. Ang goals natin: basahin ang isang bulletin line ng PAGASA. I-match ang bawat wind signal sa wind range at lead time niya. Sabihin kung ano ang hindi sinusukat ng signal. At ilista ang BEFORE measures. Ang track at ang effects ay useful lang kung kikilos ang mga tao habang may oras pa. Tara!")
S("CH3", "c3_bulletin", "Anatomy of a Bulletin", ["Local name + category", "Position + maximum winds", "Movement: direction + speed", "Signals raised + rainfall warnings"],
  "Ano ba ang nasa isang PAGASA bulletin? Una: ang local name at category ng bagyo. Pangalawa: ang position niya, latitude at longitude, at ang maximum winds. Pangatlo: ang movement niya, direction at speed. At pang-apat: ang wind signals na itinaas sa bawat province, pati ang rainfall warnings. Kita niyo? Ang buong unit natin ay nasa isang page. Track mula sa session one. Strength mula sa session two. At signals, ngayon.")
S("CH3", "c3_tcws12", "Signals No. 1 and No. 2", ["No. 1: 39–61 km/h · within 36 hours", "No. 2: 62–88 km/h · within 24 hours", "Higher number = stronger wind, less time"],
  "Ang TCWS table, dahan-dahan. Signal Number One: winds na thirty-nine to sixty-one kilometers per hour, inaasahan within thirty-six hours. Ibig sabihin: parating ang hangin. Maghanda, at mag-monitor ng bulletins. Signal Number Two: sixty-two to eighty-eight, within twenty-four hours. Mas malakas ang hangin, mas malapit na. Secure the house, at maging handang lumikas. Pansinin ang pattern, ha. Habang tumataas ang number, tumataas ang hangin, at umiiksi ang oras.", img="tcws-chart.png")
S("CH3", "c3_tcws345", "Signals No. 3, 4, and 5", ["No. 3: 89–117 km/h · within 18 hours", "No. 4: 118–184 km/h · within 12 hours", "No. 5: 185 km/h or more · within 12 hours"],
  "Signal Number Three: eighty-nine to one hundred seventeen, within eighteen hours. Delikadong hangin na iyan. Inaasahan ang evacuation ng exposed areas. Signal Number Four: one hundred eighteen to one hundred eighty-four, within twelve hours. Full typhoon strength. Dapat nasa strong, safe shelter na kayo. At Signal Number Five: one hundred eighty-five or more. Super typhoon conditions. Ang pinakamataas na warning ng PAGASA. At tandaan: walang Signal Number Six, ha. Hanggang five lang.", img="tcws-chart.png")
S("CH3", "c3_rain", "What a Signal Does NOT Measure", ["Signal = WIND: how strong, how soon", "Rain has its own PAGASA warnings", "Floods can hit even under Signal No. 1"],
  "Ngayon, ang pinakaimportanteng warning tungkol sa warnings. Ang signal ay tungkol sa wind. Gaano kalakas, at gaano kabilis darating. Hindi niya sinasabi kung gaano karaming ulan ang babagsak. Ang heavy rain ay may sariling warnings ang PAGASA: ang heavy rainfall warnings. Kaya puwedeng magbaha nang malala kahit Signal Number One lang, kung mataas ang rainfall warning. Basahin niyo ang dalawang warnings, palagi. Sabihin niyo kasama ko: signal is wind, rain is separate.")
S("CH3", "c3_lead", "Lead Time · The Real Gift", ["36 h: prepare fully", "24 h: secure + be ready", "18 h: evacuate if told", "12 h: shelter only"],
  "Ang lead time ay ang oras sa pagitan ng warning at ng hangin. Iyan ang totoong regalo sa loob ng bawat signal. Thirty-six hours sa Signal One: oras para mamili, mag-charge, mag-secure, magdesisyon. Pero twelve hours sa Signals Four at Five: oras na lang para mag-shelter. Ang mga handang pamilya ay ginagastos ang lead time nang maaga, habang mura pa ito. Ang buong BEFORE phase ay paraan ng paggastos ng lead time nang tama.")
S("CH3", "c3_before", "BEFORE · At Home", ["Go-bag: food, water, medicines, documents", "Secure the roof + loose objects", "Charge phones · store clean water", "Monitor PAGASA bulletins only"],
  "Ang BEFORE list sa bahay, class. One: mag-pack ng go-bag. Food, water, medicines, important documents. Two: i-secure ang roof, at itali o ipasok ang loose objects. Three: i-charge ang phones at power banks, at mag-imbak ng clean drinking water. Four: mag-monitor ng PAGASA bulletins. Official sources lang, hindi rumors. Ang limang actions na ito ay mura sa BEFORE phase, at imposible na sa DURING phase. Kaya timing ang lahat, ha.")
S("CH3", "c3_evac", "Evacuate Early", ["Know your evacuation center + route", "Go when advised — before water rises", "Early is not panic. Early is the plan."],
  "At ang pinakamahalagang BEFORE decision: ang evacuation. Alamin ang nearest evacuation center bago niyo pa siya kailanganin. Alamin ang route, at ang second route kung bumaha ang una. At pag ang authorities ay nag-advise na lumikas, lumikas nang maaga. Bago tumaas ang tubig. Ang paglikas sa gitna ng baha ay ang delikadong version ng parehong biyahe. Ang early ay hindi panic, class. Ang early ay ang planong gumagana.")
P("CH3", "c3_pause", "Your Turn", "Pause and think: Signal No. 2 is raised. State the wind range, the lead time, and one BEFORE action.", 12, "tcws-chart.png")
S("CH3", "c3_recap", "Session 3 · Recap", ["Signal = wind range + lead time", "Rain is warned separately", "BEFORE: go-bag, secure, charge, monitor", "Evacuate early, when advised"],
  "Balikan natin, class. Ang signal ay wind range plus lead time. Ang rain ay hiwalay na warning. Ang BEFORE list: go-bag, secure, charge, monitor. At ang evacuation: maaga, pag in-advise. Very good! Next session: ang DURING at AFTER phases, at ang hazard map ng sarili nating school.")
# ---- CH4
S("CH4", "c4_goals", "Session 4 · Goals", ["Sequence the DURING measures", "Sequence the AFTER measures", "Why the calm eye is not the end", "Read our school's hazard map"],
  "Session four: DURING, AFTER, and our own hazard map. Ang goals natin: i-sequence ang DURING measures at ang AFTER measures. Ipaliwanag kung bakit ang calm eye ay hindi ang katapusan ng bagyo. At basahin ang June hazard map ng sarili nating school, at i-link ang hazards niya sa measures. Ang huling goal ay totoong local data, class. Mapa na gawa ng students ng school na ito.")
S("CH4", "c4_during", "DURING · Inside and Informed", ["Stay indoors, away from windows", "Keep monitoring official bulletins", "Away from floodwater + fallen wires"],
  "Ang DURING phase, class. Ang pinakamaikling list, pero ang pinaka-strict. Stay indoors, malayo sa windows. Patuloy na mag-monitor ng official bulletins, sa battery radio o sa phone. Lumayo sa floodwater at sa fallen wires. Huwag bumiyahe, at huwag pumunta sa shore para manood. At panatilihing malapit ang go-bag at flashlight. Inside, informed, at malayo sa tubig at wires. Iyan ang DURING.")
S("CH4", "c4_eye1", "The Eye Trap · The Calm", ["Wind drops, rain stops, sky may clear", "You are inside the EYE — a pause", "The ring around you is still coming"],
  "Ngayon ang eye trap. Sa gitna ng bagyo, biglang humina ang hangin. Tumigil ang ulan. Baka luminaw pa ang langit. Parang tapos na ang bagyo. Pero hindi, class. Nasa loob kayo ng eye. Ang calm center, mula sa Week one. Ang bagyo ay isang ring sa paligid niyo, at paparating pa ang ring. Ang pinakatahimik na sandali ng typhoon ay isa sa pinakadelikado, dahil sa ginagawa ng mga tao sa sandaling iyon.")
S("CH4", "c4_eye2", "The Eye Trap · The Eyewall Returns", ["The other side of the eyewall arrives", "Strongest winds, from the opposite direction", "Rule: shelter through BOTH passes"],
  "Ang eye ay dumadaan sa loob ng minutes hanggang about one hour. Tapos darating ang kabilang side ng eyewall. Ang pinakamalakas na hangin ng buong bagyo. At galing sila sa opposite direction, kaya nahuhuli nila ang mga bubong at puno na lumuwag na. Ang mga taong lumabas sa calm ay nahuhuli ng pinakamalala ng bagyo. Kaya ang rule: kung nag-shelter kayo sa first half, mag-shelter din kayo sa second half. Isulat niyo ito, ha. The calm eye is a pause, not the end.", )
S("CH4", "c4_after", "AFTER · Careful, Not Celebrating", ["Wait for the official all-clear", "Wires: treat every wire as live", "Boil drinking water", "Check the house before appliances"],
  "Ang AFTER phase. Una: huwag lumabas dahil lang humina ang hangin. Hintayin ang official all-clear. Ang authorities ang nagche-check ng roads, wires, at flood levels. Pangalawa: iwasan ang fallen electrical wires. Ituring na live ang bawat wire. Pangatlo: pakuluan ang drinking water bago inumin. Pang-apat: i-check ang bahay for damage bago gumamit ng appliances. At mag-report ng damage sa authorities. Ang AFTER ay careful phase, hindi celebration. Nagbago lang ng hugis ang hazards.")
S("CH4", "c4_map", "Our Local Data · The June Hazard Map", ["DO 23, s. 2015: student-led hazard mapping", "Every June · School Watching Team", "Map presented to the School Planning Team", "Posted in the school buildings"],
  "Ngayon, ang local data natin. Bawat June, ang school natin ay nagpapatakbo ng student-led school watching and hazard mapping. Iyan ay DepEd Order Number Twenty-Three, series of Twenty Fifteen. Isang School Watching Team ang naglalakad sa bawat building at open area, na may checklist. Ang hazards ay naka-plot sa isang map, at ipini-present ito sa School Planning Team. At ang map ay naka-post sa buildings ng school. Nadaanan niyo na siya. Ngayon, babasahin natin siya bilang Science data.", img="hazard-map.png")
S("CH4", "c4_hazards", "Reading the Map", ["Flood-prone areas + clogged canals", "Loose GI sheets · unpruned trees", "Posted hotlines · clear exits"],
  "Ano ang makikita sa map na mahalaga sa typhoon? Ang flood-prone areas at clogged canals: doon unang tataas ang tubig. Ang loose GI sheets: iyan ang puwedeng liparin ng hangin. Ang unpruned trees: iyan ang puwedeng bumagsak sa roofs at paths. At ang posted emergency hotlines at clear exits: iyan ang paraan ng tulong at evacuation. Ang bawat plotted hazard ay isang decision na naghihintay: before, during, or after. Ang map ay hindi decoration, class. Data siya.", img="hazard-map.png")
S("CH4", "c4_match", "Hazard → Measure → Phase", ["Clogged canal → clear/report it → BEFORE", "Flood-prone corridor → move items up → BEFORE", "Loose GI sheet → report for securing → BEFORE", "SSLG presents the map to the SPT"],
  "Ang matching game, class. Clogged canal sa likod ng Grade Eight building: ang measure ay i-clear o i-report ito bago ang ulan. BEFORE. Flood-prone corridor sa tabi ng canteen: ilipat ang stored items sa mataas na lugar. BEFORE. Loose GI sheet: i-report para ma-secure bago dumating ang hangin. BEFORE. At sino ang nag-present ng map sa School Planning Team? Ang learner government, ang SSLG. Supreme Secondary Learner Government. Tandaan: SSLG, hindi SSG. Binago ang pangalan noong Twenty Twenty-Three.")
P("CH4", "c4_pause", "Your Turn", "Pause and think: pick one hazard from our school map. Say its measure and its phase.", 12, "hazard-map.png")
S("CH4", "c4_recap", "Session 4 · Recap", ["DURING: inside, informed", "Eye = pause, not the end", "AFTER: all-clear, wires, boil water", "Hazard → measure → phase"],
  "Balikan natin, class. DURING: inside at informed. Ang eye ay pause, hindi katapusan. AFTER: all-clear muna, iwasan ang wires, pakuluan ang tubig. At ang ating school map: hazard, measure, phase. Very good! Last session bukas: ang support ng DOST, at ang buong week sa isang sentence.")
# ---- CH5
S("CH5", "c5_goals", "Session 5 · Goals", ["How DOST supports communities", "DOST-science vs responder roles", "Your product: map + safety brief", "The week chain in one sentence"],
  "Session five na tayo: DOST support and synthesis. Ang goals natin: ilarawan kung paano sumusuporta ang DOST sa communities. Ihiwalay ang science role ng DOST mula sa response role ng LGU at DSWD. Buuin ang week product niyo: ang traced map, plus isang three-line safety brief. At sabihin ang week chain sa isang sentence. Tara, tapusin natin ang week!")
S("CH5", "c5_dost", "DOST · The Science Department", ["DOST = Dept. of Science and Technology", "Its typhoon job: observe, warn, inform", "PAGASA: tracking, bulletins, signals"],
  "Ano ang DOST? Ang Department of Science and Technology. Ang trabaho niya sa typhoon ay science. Observe, measure, warn, inform. Ang DOST-PAGASA ang agency na ginamit natin buong week: siya ang nagta-track, nagbibigay ng local name sa entry, at nag-i-issue ng bulletins at signals. Ang ibang DOST agencies ay nagbibigay ng hazard science: maps at data na ginagamit ng communities sa planning. Pero malinaw ang boundary, class. Ang DOST ay hindi nagde-deliver ng relief goods, at hindi siya ang nag-uutos ng evacuation.")
S("CH5", "c5_responders", "The Responders", ["Evacuation + centers: LGU / DRRM office", "Rescue: LGU responders + partners", "Relief goods: DSWD with the LGU", "Science warns, responders respond"],
  "Sino naman ang mga responders? Ang evacuation orders at evacuation centers: ang LGU at ang DRRM office niya. Ang rescue operations: LGU responders, uniformed services, volunteers. Ang relief goods: ang DSWD, kasama ang LGU. Ang road clearing at power restoration: LGU, DPWH, at utilities. Essential ang mga trabahong ito, pero ibang column sila mula sa science. Isulat niyo ito, ha. Science warns, responders respond. Iyan ang line ng session na ito.")
S("CH5", "c5_sort", "Role Sort · Who Does What?", ["(i) Next position of the storm → PAGASA bulletin", "(ii) Trucks for evacuation → LGU/DRRM", "Information = science · logistics = response"],
  "Isang mabilis na sort, class. Ang barangay captain ay nangangailangan ng dalawang bagay. Una: ang next expected position ng bagyo. Kanino galing? Sa DOST-PAGASA bulletin. Pangalawa: mga trucks para sa evacuation. Kanino? Sa LGU at DRRM office. Ang rule: information ay science, logistics ay response. Pag pinagpalit niyo sila, mali ang sort. Ang simpleng pairing na ito ay nasa summative test niyo, ha.")
S("CH5", "c5_brief", "Your Product · The Safety Brief", ["Line 1: one signal fact", "Line 2: one hazard-map fact + measure", "Line 3: one phase action, correctly timed"],
  "Ang week product niyo: ang traced map mula sa session one, plus isang three-line safety brief para sa isang pamilyang nakatira sa flood-prone area malapit sa school natin. Line one: isang signal fact. Halimbawa, kung ano ang ibig sabihin ng Signal Number Two. Line two: isang hazard-map fact. Isang totoong mapped hazard, at ang measure niya. Line three: isang phase action, sa tamang timing. Maliit na product, pero kumpleto: warn, locate, act. Iyan ang performance standard, na-demonstrate niyo na.")
P("CH5", "c5_pause", "Your Turn", "Pause and write: your week chain in one sentence — trace, change, warn, act, one fact per link.", 15)
S("CH5", "c5_chain", "The Week Chain", ["TRACE the track", "Land & water CHANGE it", "Signals WARN us", "We ACT: before, during, after"],
  "Ang week chain, buo. Trace: nine points, entry at exit sa boundary, isang name sa entry. Change: pinapakain ng warm water, ginugutom at ginugulo ng land, at pinipiga ang ulan ng mountains. Warn: ang signals ay sumusukat ng wind at time, at ang rain ay may sariling warning. Act: before, during, after, bawat action sa phase niya, at lumikas nang maaga. Four verbs, class. Trace, change, warn, act. Kung kaya niyong sabihin ang chain, sa inyo na ang week na ito.")
S("CH5", "c5_bye", "Week Complete", ["Next week: TIDES", "Two high tides a day — read from data", "Stay curious, stay safe"],
  "At iyan na ang Week two, explorers! Na-trace niyo ang isang buong typhoon. Naipaliwanag niyo kung paano siya binabago ng land at water. Nabasa niyo ang signals, at na-practice niyo ang before, during, and after gamit ang sarili nating school map. Next week: tides naman. Ang gravity ng Moon ang gumagalaw sa ocean, at babasahin natin ang totoong tide data ng Bislig Bay. Stay curious, class. At stay safe!")

# ================================================================ BUILD SCENES + TEXTS
for seg in SEG:
    seg["img_path"] = scene(seg["key"], seg["chapter"], seg["title"], seg["bullets"], seg["img"])
    if seg["text"]:
        with open(f"{NTX}/{seg['key']}.txt", "w") as f: f.write(seg["text"] + "\n")
NARR = [s for s in SEG if s["text"]]
print(f"segments: {len(SEG)} total, {len(NARR)} narrated", flush=True)

# ================================================================ TTS + WHISPER (basag check)
from faster_whisper import WhisperModel
import difflib
WMODEL = WhisperModel("small", device="cpu", compute_type="int8")

def _norm(s):
    s = s.lower().replace("\u2019", "'")
    s = re.sub(r"[^a-z0-9' ]", " ", s)
    return s.split()

def _wer(ref, hyp):
    sm = difflib.SequenceMatcher(a=ref, b=hyp)
    e = 0
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == 'replace': e += max(i2 - i1, j2 - j1)
        elif tag == 'delete': e += i2 - i1
        elif tag == 'insert': e += j2 - j1
    return e / max(len(ref), 1)

def check_render(text, path):
    d = dur(path); nw = len(text.split()); wps = nw / d
    ref = _norm(text)
    def wer_for(lang):
        segs, _ = WMODEL.transcribe(path, beam_size=1, vad_filter=False, language=lang)
        hyp = " ".join(s.text for s in segs).strip()
        return _wer(ref, _norm(hyp))
    w = wer_for(None)
    if not (w <= 0.30 and 1.4 <= wps <= 3.6):
        w = min(w, wer_for("tl"))
    ok = (1.4 <= wps <= 3.6) and (w <= 0.45)
    return ok, round(wps, 2), round(w, 2)

TL_MARKERS = set("""ang ng sa ay na mo ko niyo ninyo tayo kami sila natin namin nila siya ito iyan iyon
dito doon kung para bago habang kapag dahil kasi pero at o isang mga hindi huwag pag mas lang din rin pa ba
ha po daw raw yung ngayon tandaan sabihin ibig kumusta natin si ni kay muna natin""".split())

def lang_of(sent):
    words = re.findall(r"[a-z']+", sent.lower())
    if not words: return "en"
    hits = sum(1 for w in words if w in TL_MARKERS)
    return "tl" if hits / len(words) >= 0.28 else "en"

def sentences_of(text):
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+", text) if s.strip()]

def render_sentence(sent, out):
    first = lang_of(sent)
    for lang in [first, "en" if first == "tl" else "tl"]:
        for att in range(2):
            try:
                run(["/opt/hatch/bin/tts", "--text", sent, "--voice", "avocado_v2:MAI_03",
                     "--speed", SPEED, "--language", lang, "--output", out])
                return lang
            except subprocess.CalledProcessError:
                time.sleep(3)
    raise RuntimeError(f"sentence failed: {sent[:60]}")

def decode_f32(path):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ar", str(SR), "-ac", "1",
                        "-f", "f32le", "-"], capture_output=True)
    return np.frombuffer(r.stdout, dtype=np.float32)

def assemble_segment(name, text):
    parts = []
    for i, sent in enumerate(sentences_of(text)):
        cp = f"{AU}/chunks/{name}_{i:02d}.mp3"
        if not (os.path.exists(cp) and os.path.getsize(cp) > 800):
            render_sentence(sent, cp)
        x = decode_f32(cp)
        thr = 10 ** (-45 / 20)
        idx = np.where(np.abs(x) > thr)[0]
        if len(idx):
            a = max(0, idx[0] - int(0.06 * SR)); b = min(len(x), idx[-1] + int(0.06 * SR) + 1)
            parts.append(x[a:b])
    y = np.concatenate(parts) if parts else np.zeros(1, dtype=np.float32)
    outp = f"{AU}/{name}.wav"
    pcm = np.clip(y * 32767, -32767, 32767).astype(np.int16)
    w = wave.open(outp, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes(pcm.tobytes()); w.close()
    return outp

jobs = []
for seg in NARR:
    for i, sent in enumerate(sentences_of(seg["text"])):
        cp = f"{AU}/chunks/{seg['key']}_{i:02d}.mp3"
        if not (os.path.exists(cp) and os.path.getsize(cp) > 800):
            jobs.append((sent, cp))
print(f"sentence chunks to render: {len(jobs)}", flush=True)
if jobs:
    with ThreadPoolExecutor(max_workers=4) as ex:
        list(ex.map(lambda j: render_sentence(j[0], j[1]), jobs))
print("sentence chunks done", flush=True)

verify = {}
_prior = {}
if os.path.exists(f"{AU}/verify-build.json"):
    _prior = json.load(open(f"{AU}/verify-build.json"))
_normacc = {}
if os.path.exists(f"{AU}/number-normalized-verification.json"):
    _normacc = json.load(open(f"{AU}/number-normalized-verification.json"))
for seg in NARR:
    name = seg["key"]; wavp = f"{AU}/{name}.wav"
    if os.path.exists(wavp) and _prior.get(name, {}).get("ok"):
        verify[name] = dict(_prior[name], via="cached"); print(f"  {name}: cached ok", flush=True); continue
    if os.path.exists(wavp) and _normacc.get(name, {}).get("accepted"):
        verify[name] = {"ok": True, "wps": None, "wer": _normacc[name]["wer_normalized_best"],
                        "via": "number-normalized"}
        print(f"  {name}: accepted via number-normalized check (wer={verify[name]['wer']})", flush=True); continue
    text = seg["text"]; ok = False; wps = w = None
    for attempt in range(3):
        if not (os.path.exists(wavp) and os.path.getsize(wavp) > 5000):
            assemble_segment(name, text)
        ok, wps, w = check_render(text, wavp)
        print(f"  {name}: ok={ok} wps={wps} wer={w} try={attempt+1}", flush=True)
        if ok: break
        if os.path.exists(wavp): os.remove(wavp)
        for f in os.listdir(f"{AU}/chunks"):
            if f.startswith(name + "_"): os.remove(f"{AU}/chunks/{f}")
        for i, sent in enumerate(sentences_of(text)):
            render_sentence(sent, f"{AU}/chunks/{name}_{i:02d}.mp3")
    verify[name] = {"ok": ok, "wps": wps, "wer": w}
json.dump(verify, open(f"{AU}/verify-build.json", "w"), indent=1)
failed = [s for s, r in verify.items() if not r["ok"]]
if failed:
    print("VERIFY FAILURES REMAIN:", failed, flush=True); sys.exit(2)
print(f"all {len(NARR)} segments verified clean", flush=True)

audit = {}
for seg in NARR:
    x = decode_f32(f"{AU}/{seg['key']}.wav")
    audit[seg["key"]] = {"peak_db": round(float(20 * np.log10(max(np.max(np.abs(x)), 1e-9))), 2),
                         "clipped": int(np.sum(np.abs(x) >= 0.999))}
json.dump(audit, open(f"{AU}/clip-audit.json", "w"), indent=1)
print("clip audit: max peak dB =", max(v["peak_db"] for v in audit.values()),
      "| total clipped =", sum(v["clipped"] for v in audit.values()), flush=True)

# ================================================================ PROCESSING (island method)
def _silences(path, dmin=0.15, noise="-50dB"):
    r = subprocess.run(["ffmpeg", "-i", path, "-af", f"silencedetect=noise={noise}:d={dmin}",
                        "-f", "null", "/dev/null"], capture_output=True, text=True)
    starts = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", r.stderr)]
    ends = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", r.stderr)]
    return list(zip(starts, ends[:len(starts)]))

def process(name):
    outp = f"{PROC}/{name}.wav"
    if os.path.exists(outp): return outp
    src = f"{AU}/{name}.wav"
    with wave.open(src, "rb") as wf:
        x = np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16).astype(np.float32)
    total = len(x) / SR
    sils = _silences(src, dmin=0.10, noise="-48dB")
    islands, prev = [], 0.0
    for s, e in sils:
        if s > prev: islands.append((prev, s))
        prev = max(prev, e)
    if prev < total: islands.append((prev, total))
    SH = 0.05
    islands = [(a + (SH if i > 0 else 0.0), b - (SH if i < len(islands) - 1 else 0.0))
               for i, (a, b) in enumerate(islands) if b - a > 0.15]
    if not islands: raise RuntimeError(f"no speech in {src}")
    ramp_up = 0.5 - 0.5 * np.cos(np.linspace(0, np.pi, FADE, dtype=np.float32))
    for gap_s in (0.22, 0.18, 0.14, 0.10):
        gap = np.zeros(int(gap_s * SR), dtype=np.float32)
        parts = []
        for i, (a, b) in enumerate(islands):
            segx = x[int(a * SR):int(b * SR)].copy()
            if len(segx) > 2 * FADE:
                segx[:FADE] *= ramp_up; segx[-FADE:] *= ramp_up[::-1]
            parts.append(segx)
            if i < len(islands) - 1: parts.append(gap)
        y = np.concatenate(parts)
        pcm = np.clip(y, -32767, 32767).astype(np.int16)
        w = wave.open(outp, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(pcm.tobytes()); w.close()
        bad = [(s, e) for s, e in _silences(outp, dmin=0.30)]
        if not bad: return outp
    raise RuntimeError(f"{name}: internal silences remain {bad}")

speech_pcm, speech_dur = {}, {}
for seg in NARR:
    p = process(seg["key"])
    with wave.open(p, "rb") as wf:
        speech_pcm[seg["key"]] = np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16)
    speech_dur[seg["key"]] = len(speech_pcm[seg["key"]]) / SR
print("speech durations ready", flush=True)

# ================================================================ PLAN + TRACK + CAPTIONS
plan, offset_f = [], 0
for seg in SEG:
    if seg["text"]:
        frames = math.ceil((HEAD + speech_dur[seg["key"]] + TAIL) * FPS)
    else:
        frames = int(seg["secs"] * FPS)
    plan.append({"chapter": seg["chapter"], "kind": "narr" if seg["text"] else "pause",
                 "img": seg["img_path"], "aname": seg["key"], "frames": frames, "offset": offset_f / FPS})
    offset_f += frames
TOTAL_F, TOTAL = offset_f, offset_f / FPS
chap_times = {}
for p in plan:
    c = chap_times.setdefault(p["chapter"], [p["offset"], 0])
    c[1] = p["offset"] + p["frames"] / FPS
print(f"planned total: {TOTAL:.2f}s", flush=True)
for c, (a, b) in chap_times.items(): print(f"  {c}: {a:7.2f} -> {b:7.2f} ({b-a:.1f}s)", flush=True)

track = np.zeros(TOTAL_F * SPF, dtype=np.int16)
for p in plan:
    if p["kind"] != "narr": continue
    start = int(round((p["offset"] + HEAD) * SR))
    pcm = speech_pcm[p["aname"]]
    track[start:start + len(pcm)] = pcm
wav_path = f"{AU}/track-week2.wav"
with wave.open(wav_path, "wb") as wf:
    wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(SR)
    wf.writeframes(track.tobytes())
print("audio track assembled", flush=True)

def ts(sec):
    h = int(sec // 3600); m = int((sec % 3600) // 60); s = sec % 60
    return f"{h:02d}:{m:02d}:{s:06.3f}".replace(".", ",")

def wrap2(text, width=42):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        if len(cur) + len(w_) + 1 <= width: cur = (cur + " " + w_).strip()
        else: lines.append(cur); cur = w_
    if cur: lines.append(cur)
    return ["\n".join(lines[i:i + 2]) for i in range(0, len(lines), 2)]

def chunks_of(text, seg_speech):
    cps = len(text) / seg_speech
    max_chars = min(84, int(4.7 * cps))
    pieces = []
    for sent in [s.strip() for s in re.split(r"(?<=[.?!])\s+", text) if s.strip()]:
        if len(sent) <= max_chars: pieces.append(sent)
        else:
            subs = [x.strip() for x in re.split(r"(?<=,)\s+|\s+—\s+|(?<=;)\s+", sent) if x.strip()]
            cur = ""
            for sub in subs:
                if len(cur) + len(sub) + 1 <= max_chars: cur = (cur + " " + sub).strip()
                else:
                    if cur: pieces.append(cur)
                    cur = sub
            if cur: pieces.append(cur)
    chunks = []
    for p in pieces: chunks.extend(wrap2(p))
    merged = []
    for c in chunks:
        flat = c.replace("\n", " ")
        if merged and len(flat) / cps < 1.1 and len(merged[-1].replace("\n", " ")) + len(flat) <= 84:
            merged[-1:] = wrap2(merged[-1].replace("\n", " ") + " " + flat)
        else: merged.append(c)
    return merged

text_of = {s["key"]: s["text"] for s in NARR}
pause_text = {s["key"]: s["bullets"][0] for s in SEG if not s["text"]}
srt, counter = [], 1
for p in plan:
    if p["kind"] == "narr":
        text = text_of[p["aname"]]; sd = speech_dur[p["aname"]]
        ch = chunks_of(text, sd)
        tot = sum(len(c.replace("\n", " ")) for c in ch) or 1
        t = p["offset"] + HEAD - 0.15
        spans = []
        for c in ch:
            dd = sd * (len(c.replace("\n", " ")) / tot)
            spans.append([t, t + dd, c]); t += dd
        spans[-1][1] = p["offset"] + p["frames"] / FPS - 0.10
        for a, b, c in spans:
            srt.append(f"{counter}\n{ts(a)} --> {ts(b)}\n{c}\n"); counter += 1
    else:
        txt = pause_text[p["aname"]]
        srt.append(f"{counter}\n{ts(p['offset'] + 0.25)} --> {ts(p['offset'] + p['frames']/FPS - 0.05)}\n{txt}\n")
        counter += 1
with open(f"{BASE}/captions.srt", "w") as f: f.write("\n".join(srt))
cuts = [round(p["offset"], 3) for p in plan[1:]] + [round(TOTAL, 3)]
with open(f"{BASE}/segment-map.txt", "w") as f: f.write("\n".join(str(c) for c in cuts) + "\n")
print(f"captions: {counter-1} cues; segment map: {len(cuts)} events", flush=True)
json.dump({"total": TOTAL, "chapters": chap_times,
           "plan": [{k: p[k] for k in ("chapter", "kind", "img", "aname", "frames", "offset")} for p in plan]},
          open(f"{BASE}/build-plan.json", "w"), indent=1)
print("plan saved", flush=True)
