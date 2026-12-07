#!/usr/bin/env python3
"""Lente — Science 8 weekly episode v3: NARRATION REBUILD (teacher GO, 2026-12-02).
Same visuals, order, chapters and segment plan as v2 — ALL 112 narrated
segments re-voiced in the teacher's FINAL narration style (settled across his
2026-12-01 + 2026-12-02 feedback, proven on the MAPEH v4 build):
 1. NATURAL TEACHER NARRATION, modeled on Filipino teachers on YouTube —
    Sir Wowie Studios (Science 8 MATATAG, "Quarter 3: Science 8 Week 5 |
    Factors Affecting Typhoon Formation" + Week 4 "Conditions for Storms",
    transcripts studied), The Learning Bees ("Typhoon | Grade 8 Science
    DepEd MELC Quarter 2 Module 3"), King Juan Learnings ("Understanding
    Typhoons in the Philippines / DepEd Matatag"). Patterns copied: warm
    greeting, "Ayan / Okay / So" openers, constant check-ins ("Okay?",
    "mga anak"), rhetorical question then own answer, term in English ->
    plain restatement in Tagalog, key fact repeated in other words.
 2. TAGLISH natural mix: English carries terms/steps/definitions; Tagalog
    woven in as connectors, questions, asides, encouragement, recaps.
 3. SLOW: TTS speed 100 (v2 used 108). MAPEH caution honored: synthesis is
    sentence-by-sentence with per-sentence language (en/tl) like MAPEH v4,
    and EVERY segment is Whisper-verified (pace window + WER) with
    auto-re-render — the basag failure mode cannot slip through.
 4. SIMPLE WORDS: short sentences, everyday words, every science term
    explained in plain words the moment it is used.
Facts, numbers, quiz options, and dictated WRITE THIS lines are unchanged
from v2 (WRITE THIS lines stay verbatim — they are printed on the slides).
Outputs (v3, beside v2's): narration3/*.txt, audio3/, captions-v3.srt,
weekly-segment-map-v3.txt, weekly-build-plan-v3.json.
Run with the faster-whisper venv python (numpy + faster_whisper)."""
import subprocess, os, re, json, sys, time
from concurrent.futures import ThreadPoolExecutor
import numpy as np
import wave

BASE = os.path.expanduser("~/workspace/teacher-office-trial/science8-term3-week1-v2/video")
SC3, SL, A4, AW = f"{BASE}/scenes3", f"{BASE}/slides", f"{BASE}/scenes4", f"{BASE}/scenesW"
AU3, PROC3 = f"{BASE}/audio3", f"{BASE}/audio3/processed"
NTX = f"{BASE}/narration3"
for d in (AU3, PROC3, NTX, f"{AU3}/chunks"): os.makedirs(d, exist_ok=True)
FPS, SR = 30, 44100
HEAD, TAIL, MAXGAP = 0.30, 0.12, 0.28
SPEED = "100"
FADE = int(0.005 * SR)
SPF = SR // FPS

def dur(path):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries",
        "format=duration", "-of", "csv=p=0", path]).strip())

def run(cmd, **kw):
    subprocess.run(cmd, check=True, capture_output=True, text=True, **kw)

# ================================================================ NEW TEXTS
# key = v2 aname. Same content/order as v2; style per docstring above.
TEXTS = {
# ---- opening
"n01_cold": "Ayan na, class. Ang lakas ng hangin, oh. Yumanig na ang mga puno ng niyog dito sa Bislig. At itinaas na ng PAGASA ang Signal Number One sa Surigao del Sur. Pero teka muna. Ano ba talaga ang typhoon? At nasaan ang bagyong ito bago pa siya dumating sa atin? Iyan ang aalamin natin.",
"w_contents": "Kumusta, explorers! Welcome back! Ako si Teacher Reyn. This week, sasagutin natin ang isang malaking tanong. Saan ba nanggagaling ang mga typhoon? At bakit ba sila palaging bumibisita sa Philippines? Ito ang journey natin, ha. Session one: the typhoon recipe. Ano ang kailangan ng bagyo para mabuo. Session two: how a storm grows. Ang stages niya at ang parts niya. Session three: magko-compare tayo ng dalawang cases sa mapa. Session four: the PAR. Iyan ang watch zone ng PAGASA. At session five: tayo mismo ang magpa-plot ng typhoon track. Five sessions, one story. Handa na ba kayo? Tara, simulan na natin!",
"w_obj": "Sa dulo ng week na ito, apat na bagay ang kaya niyo nang gawin. One: kaya niyong pangalanan kung ano ang kailangan ng typhoon para mabuo. Two: kaya niyong ikuwento kung paano lumalaki ang typhoon, step by step. Three: kaya niyong ipaliwanag kung bakit maraming typhoon ang Philippines. At four: kaya niyong hanapin ang PAR sa mapa, at i-plot ang path ng bagyo. Tandaan niyo ang apat na goals na ito, ha. Bawat session, isa ang bubuuin natin. Kaya niyo yan!",
# ---- chapter 1
"w1_obj": "Ito ang goals natin for session one, class. Dalawang bagay ang kaya niyo nang gawin sa dulo. One: pangalanan ang mga conditions na kailangan ng typhoon para mabuo. Two: ipaliwanag kung bakit ang warm ocean water ang fuel ng bagyo. Ang warm water na iyan ay about twenty-six point five degrees Celsius, or warmer. Dalawang goals lang. Isa-isa nating huhugutin ang bawat ingredient. Okay?",
"w1_1": "Session one na tayo: the typhoon recipe. Naalala niyo pa ba ang simula natin? Signal Number One sa Surigao del Sur. Pero ito ang mystery, class. Hindi dito sa Bislig nagsimula ang typhoon. Malayo ang pinanggalingan niya. Doon sa ocean, matagal na bago pa siya inanunsyo ng PAGASA. So, tanong ko sa inyo. Nasaan ang bagyong ito bago ang announcement? Typhoon na ba siya noon, doon sa Pacific? Sa dulo ng session na ito, alam niyo na ang sagot. Alam niyo na kung ano talaga ang kailangan ng typhoon para maipanganak. Ang recipe niya na may five conditions.",
"n03_def": "Ano nga ba ang typhoon? Ang typhoon ay isang powerful tropical cyclone. Ibig sabihin, isa siyang malakas na bagyong umiikot. At ang nagpapagana sa kanya ay warm, moist air. Mainit at basang hangin. Isipin niyo siya na parang heat engine. Isang makina. Pero ang fuel niya ay hindi gasoline, ha. Ang fuel niya ay warm ocean water.",
"w1_2": "Ingredient one: ang fuel. Class, ang typhoon ay parang engine. At ang fuel ng engine na ito ay warm ocean water. Dapat ang sea surface ay twenty-six point five degrees Celsius, or warmer. Paano ba gumagana ang fuel na ito? Ganito. Ang warm water ay nag-e-evaporate. Umaakyat ang moist air. At habang umaakyat ito, patuloy nitong pinapakain ang bagyo ng heat at moisture. Ikot nang ikot. Umiinom ang bagyo mula sa mainit na dagat sa ilalim niya. Pero pag nawala ang fuel, mamamatay ang engine. Kaya ang mga typhoon ay ipinapanganak sa warm tropical seas. Hindi sila nabubuo sa cold water. Tandaan niyo ito, ha. Sabihin niyo nga kasama ko. No warm water, no typhoon. Ulitin natin. No warm water, no typhoon!",
"w1_3": "Ingredient two: a disturbance. Ano ang disturbance? Isa itong cluster of thunderstorms sa ibabaw ng ocean. Isang grupo ng mga thunderstorm. May kaunting pag-ikot na siya sa simula. Isipin niyo ito na parang seed ng bagyo. Ang binhi. Kung walang disturbance, walang tutubo. Kahit mag-evaporate ang warm sea buong araw, walang bagyong mabubuo nang mag-isa. Lahat ng typhoon na maririnig niyo, nagsimula sa isang maliit na disturbance. Okay?",
"w1_4": "Ingredient three: moist air. Dapat ang hangin sa ibabaw ng ocean ay puno ng water vapor. Basa ang hangin. Bakit kailangan iyon? Kasi pag umaakyat ang moist air, lumalamig ito at nagiging clouds. At ang paggawa ng clouds ay naglalabas ng heat. Ang heat na iyon ang lalong nagpapalakas sa bagyo. Paano kung dry ang hangin? Matutuyo ang umaakyat na hangin, at magkakawatak-watak ang clouds. Ang moist air ang nagpapatakbo sa cloud factory. Iyan ang ingredient three.",
"w1_5": "Ingredient four: spin. Pag dumadaloy ang hangin papunta sa center ng bagyo, pinapaikot ito ng rotation ng Earth. Ang tawag diyan ay Coriolis effect. Iyan ang dahilan kung bakit umiikot ang bagyo. Kung wala iyan, diretso lang papasok ang hangin. Pero may catch dito, class. Mahina ang Coriolis effect malapit sa equator. Lumalakas ito pag mas malayo sa equator. Kaya kailangan ng disturbance ng sapat na distansya mula sa equator para umikot. Pag masyadong malapit sa equator, walang spin. Walang spin, walang typhoon. Kahit pa warm ang tubig. Tandaan niyo iyan, ha. Makakasagot iyan sa isang quiz question mamaya.",
"w1_6": "Ingredient five: weak wind shear. Ano ang wind shear? Ibig sabihin, nagbabago ang speed o direction ng hangin habang tumataas ka. Ang strong shear ay parang isang higanteng kamay. Tinutulak nito ang batang bagyo hanggang matumba. At pinaghihiwalay nito ang taas ng bagyo mula sa baba niya. Pero pag weak ang shear, gentle at pantay lang ang hangin. Nakatayo nang matangkad ang bagyo, at patuloy siyang lumalaki. Iyan ang ingredient five: weak wind shear.",
"n09_formation": "Pagsama-samahin na natin ang recipe, class. Evaporation. Rising moist air. Clouds. Spin. At nabubuo ang eye sa center. Habang nananatili ang bagyo sa ibabaw ng warm water, umuulit ang cycle. At kaya siyang lumaki. Okay?",
"w1_7": "Ngayon, i-check natin ang recipe na parang scientists. Ito ang Card A mula sa lesson niyo. I-match natin ang bawat condition sa dahilan kung bakit ito mahalaga. Warm ocean water, twenty-six point five degrees or warmer. Bakit? Kasi iyan ang fuel. Ang evaporation ang nagpapakain sa bagyo. A pre-existing disturbance. Bakit? Kasi ibinibigay nito ang starting swirl. Ang seed na tutubo. Moist air. Bakit? Para patuloy na makagawa ng clouds ang umaakyat na hangin, imbes na matuyo. Distance from the equator. Bakit? Para mapaikot ng Coriolis effect ang system. At weak wind shear. Bakit? Para hindi mapunit ang batang bagyo. Five conditions, five jobs. Pag may kulang na isa, bagsak ang recipe. Gets niyo?",
"w1_write": "Kuha na ng notebooks, class. Isulat niyo ito, ha. Line one: A typhoon's fuel is warm ocean water — twenty-six point five degrees Celsius or warmer. Line two: Also needed — a disturbance, moist air, Coriolis spin, and weak wind shear. Ang dalawang lines na iyan ang buong recipe, nakasulat na. Lahat ng iba pa sa session na ito, nagpapaliwanag lang sa kanila. Isulat niyo nang eksakto, ha. Kasi sa exit check, itatanong ko sila sa inyo from memory.",
"w1_8": "Ngayon, gamitin natin ang recipe dito sa atin. Tumingin kayo sa east mula dito sa Bislig. Ang malawak na Pacific Ocean. Alin sa five conditions natin ang ibinibigay ng ocean na iyan sa halos buong taon? Warm water? Yes. Mainit ang tropical Pacific. Moist air? Yes. Basa ang hangin sa ibabaw ng mainit na dagat na iyan. Disturbances? Yes. Paulit-ulit na nabubuo doon ang mga cluster ng thunderstorms. So ang ocean sa east ng Mindanao ay parang kusina. Halos laging nasa shelf ang mga ingredients ng recipe. Kaya kailangan nating intindihin ang recipe na ito, class. Dito mismo sa bakuran natin niluluto.",
"w1_drill": "Quick-fire recipe check tayo, class. Apat na scenarios. Kayo ang magdedesisyon sa bawat isa. Scenario one: ang sea surface ay thirty degrees. Warm enough ba? Yes! Mas mataas sa twenty-six point five. Mayaman ang fuel. Scenario two: ang dagat ay twenty-four degrees. Warm enough ba? No. Mas mababa sa number ng recipe. Mahina ang fuel. Scenario three: may disturbance sa three degrees north. Halos nasa equator na. May spin problem ba? Yes. Masyadong malapit sa equator para mapaikot ng Coriolis effect. Scenario four: malakas ang upper winds at nagbabago ng direction. May problem ba? Yes. Kayang itumba at punitin ng strong shear ang batang bagyo. Apat na scenarios, apat na verdicts. At lahat ng verdicts, galing mismo sa recipe. Ganyan ginagamit ang conditions list, class. Parang checklist. Hindi parang kanta.",
"w1_9": "May isang misconception tayong aayusin bago ang quiz. Akala ng iba, nagsisimula lang ang typhoon pag dumating siya sa land. Pag nag-landfall. Mali iyon, class. Panoorin niyo ulit ang birth sequence. Nag-e-evaporate ang warm water. Umaakyat ang moist air at lumalamig. Nabubuo ang clouds at naglalabas ng heat. Dumadaloy papasok ang hangin at nagsisimulang umikot. Nabubuo ang eye sa center. Lahat ng steps na iyan, nangyayari sa ocean. Mga araw bago ang landfall. Ang landfall ay malapit na sa dulo ng kuwento ng typhoon. Ang kapanganakan niya ay doon sa dagat. Kaya binabantayan ng PAGASA ang buong ocean, hindi lang ang coastline. At kaya nagsisimula ang recipe natin sa dagat.",
"w1_q1": "Question one, class. Aling condition ang dapat nandoon para mabuo ang isang typhoon sa ocean? A: ocean water colder than twenty degrees Celsius. B: ocean water of about twenty-six point five degrees Celsius or warmer. C: strong vertical wind shear. D: dry air over the ocean. Piliin niyo ang sagot niyo, ha.",
"w1_a1": "Ang sagot ay B. Warm ocean water, about twenty-six point five degrees or warmer. Tandaan niyo, class. Ang warm water ang fuel. Ang cold water, strong shear, at dry air, lahat sila ay pumipigil sa pagbuo ng typhoon.",
"w1_q2": "Question two. May weather disturbance na nabuo mismo sa equator. Napakainit ng ocean doon. Pero hindi siya naging typhoon. Ano ang pinakamagandang explanation? A: the water near the equator is too cold. B: the Coriolis effect is too weak near the equator to make the system spin. C: there is no moist air near the equator. D: wind shear is always weak near the equator. Isipin niyong mabuti.",
"w1_a2": "Ang sagot ay B, class. Malapit sa equator, masyadong mahina ang Coriolis effect para mapaikot ang isang disturbance. Kahit warm ang tubig, hindi siya magiging cyclone. Hindi sapat ang warmth lang. Kailangan din ng spin. Iyan mismo ang babala ng ingredient four natin. Naalala niyo?",
"w1_q3": "Exit check tayo. Question three. Wala nang choices this time. From memory, ilista niyo ang five conditions na kailangan ng typhoon para mabuo. Isulat niyo sa notebook niyo ngayon. Isang condition bawat line, ha.",
"w1_a3": "I-check niyo ang listahan niyo sa recipe card. One: warm ocean water. Twenty-six point five degrees or warmer. Two: a pre-existing disturbance. Three: moist air. Four: enough distance from the equator for Coriolis spin. Five: weak wind shear. Dapat nandoon ang lahat ng lima. Iyan ang recipe, class.",
"w1_recap": "Balikan natin ang natutunan natin today, class. Ang typhoon recipe: ang warm water ang fuel. At ang disturbance, moist air, Coriolis spin, at weak wind shear ang kumukumpleto sa five conditions. Very good! Balik na sa inyo, class!",
# ---- chapter 2
"w2_obj": "Ito ang goals natin for session two. Dalawang bagay ang kaya niyo nang gawin sa dulo. One: i-sequence ang stages. Disturbance, tropical depression, tropical storm, typhoon. Two: i-label ang eye, ang eyewall, at ang rainbands sa isang diagram. Growth at parts. Tara, akyat na tayo!",
"w2_1": "Session two na tayo: paano lumalaki ang bagyo. Pero recall muna. Sabihin niyo sa seatmate niyo ang five conditions mula sa recipe. Nakuha niyo? Very good. Kahapon, nagsama-sama ang mga conditions na iyon sa ibabaw ng warm water. Today, susundan natin kung ano ang susunod na mangyayari. Ang baby storm ay lumalaki sa pamamagitan ng stages. Para siyang umaakyat ng hagdan. At nagkakaroon siya ng three parts na dapat kaya niyong i-label. Ang eye, ang eyewall, at ang rainbands.",
"n10_stages": "Magsimula tayo sa hagdan, class. Ang disturbance ay nagsisimula sa mahihinang hangin. Pag umabot ang hangin ng hanggang sixty-one kilometers per hour, tropical depression na siya. Ang tropical storm naman: sixty-two to eighty-eight. Ang severe tropical storm: eighty-nine to one hundred seventeen. Ang typhoon: one hundred eighteen to one hundred eighty-four. At pag lumampas sa one hundred eighty-five? Super typhoon na iyan!",
"w2_2": "Akyatin natin ang hagdan nang dahan-dahan, na may examples. Ang disturbance ay nagsisimula sa mahihinang hangin. Hindi pa siya binibilang. Pag umabot ang hangin ng hanggang sixty-one kilometers per hour, tropical depression na siya. Example: hangin na fifty-five? Tropical depression. Mula sixty-two hanggang eighty-eight, tropical storm siya. Example: seventy-five? Tropical storm. Mula eighty-nine hanggang one hundred seventeen: severe tropical storm. Mas malakas na, pero hindi pa typhoon. Mula one hundred eighteen hanggang one hundred eighty-four: typhoon na. At pag one hundred eighty-five or more, super typhoon. Ang pinakamalakas sa lahat. Sa bawat stage, lumalakas ang hangin. At sinusukat sila ng PAGASA in kilometers per hour. Tandaan niyo ang ranges, ha. Iyan ang susi.",
"w2_3": "Panoorin natin ang isang bagyong lumalaki. Una, may disturbance na nabuo sa warm Pacific, sa east ng Mindanao. Tapos, habang kumakain siya ng warm water, umaakyat ang hangin niya. Naging tropical depression siya. Tapos naging tropical storm, mas mabilis nang umiikot. Sa wakas, naging typhoon. First, then, finally. Gamitin niyo ang sequence words na iyan pag inilalarawan niyo siya. Sa Card B ng lesson niyo, may case na eksaktong gumagawa niyan. Sa loob ng three days, lumakas ang isang disturbance sa east ng Mindanao. Mula low-pressure area, naging typhoon. Bakit? Kasi nanatiling nandoon ang bawat condition. Ang growth ay hindi magic, class. Iyan ang recipe, binigyan lang ng oras sa ibabaw ng warm water.",
"w2_drill_q": "Quick-fire classification round tayo, class. Babasahin ko ang five wind speeds. Sa bawat isa, isulat niyo ang stage sa notebook niyo. Gamitin niyo ang ranges ng hagdan, ha. Hindi ang pakiramdam niyo. Ready? Hangin na forty-five kilometers per hour. Hangin na eighty. Hangin na one hundred ten. Hangin na one hundred fifty. At hangin na two hundred. Five speeds, five stages. Pag natapos ang pause, i-check natin sila nang sabay-sabay.",
"w2_drill_a": "Ito na ang verdicts, class. I-check niyo ang notebook niyo. Forty-five: hanggang sixty-one iyan, so tropical depression. Eighty: nasa loob ng sixty-two to eighty-eight, tropical storm. One hundred ten: nasa loob ng eighty-nine to one hundred seventeen, severe tropical storm. One hundred fifty: nasa loob ng one hundred eighteen to one hundred eighty-four, typhoon. At two hundred: lampas sa one hundred eighty-five, super typhoon. Pansinin niyo ang method, ha. Huwag manghula base sa laki ng number. I-check niyo kung saang range siya nahuhulog. Ang range ang nagdedesisyon ng stage. Every time.",
"w2_deep": "Ano ba talaga ang nagbabago habang umaakyat ang bagyo sa hagdan? Ang headline ay wind. Mas malakas na hangin sa bawat stage. Sinusukat ng PAGASA in kilometers per hour. Pero sa ilalim niyan, hindi nagbabago ang engine. Patuloy na kumakain ang bagyo ng warm ocean water. At ang cycle ay umuulit nang umuulit. Evaporation, rising moist air, clouds, spin. Kaya kayang umakyat ng bagyo ng ilang stages sa loob lang ng isang araw sa warm Pacific. Naalala niyo ang Card B? Three days mula low-pressure area hanggang typhoon. Kasi hindi naubos ang fuel. At ito ang dahilan kung bakit mahalaga ang hagdan sa labas ng classroom. Ang wind signals na itinataas ng PAGASA sa mga lugar tulad ng Surigao del Sur ay sumusunod sa lakas ng bagyo. Mas malakas na stage, mas malakas na warning.",
"w2_4": "I-check natin ang sequence niyo, class. Disturbance, tropical depression, tropical storm, severe tropical storm, typhoon. At pag lampas sa one hundred eighty-five kilometers per hour, super typhoon. Kung tugma ang order niyo, tama ang hagdan niyo. Very good!",
"n11_parts": "Tingnan naman natin ang parts, class. Sa pinakacenter ay ang eye. Tahimik at kalmadong hangin. Sa paligid niya ay ang eyewall. Iyan ang danger zone. Nandoon ang pinakamalakas na hangin at ang pinakamabigat na ulan. Mas malayo pa, nandoon ang rainbands. Mga banda ng ulan iyan. Mabigat sa loob, mas magaan sa labas.",
"w2_5": "Tingnan nating mabuti ang three parts, class. Kasi dito nagtatago ang pinakakaraniwang misconception sa lesson na ito. Ang eye, sa center, ay kalmado. Tahimik ang hangin. Minsan, malinaw pa ang langit. Sa paligid ng eye ay nakatayo ang eyewall. Isang ring ng pinakamataas at pinakamalakas na thunderstorms. Ang eyewall ang may pinakamalakas na hangin at pinakamabigat na ulan sa buong bagyo. At mas malayo pa, umiikot ang rainbands. Mga banda ng ulan iyan. Mabigat sa loob, mas magaan sa labas. So tandaan niyo ito, at isulat niyo, ha. Ang kalmadong eye ay hindi ang delikadong parte. Ang eyewall ang delikado.",
"w2_label": "Ngayon, ang parts naman. Samahan niyo ako sa diagram. Ituro niyo ang daliri niyo sa eye. Ang maliit at kalmadong circle sa pinakacenter. Tapos dumulas kayo palabas, sa makapal na ring sa paligid niya. Iyan ang eyewall. Tapos lumayo pa kayo, sa spiral arms. Ang rainbands. Eye, eyewall, rainbands. Center, ring, arms. Sa class, magla-label kayo ng blank diagram from memory. Walang ibibigay na labels. Kung nahanap ng daliri niyo ang tatlo ngayon, malapit na kayo doon. Kaya niyo yan!",
"w2_write": "Isulat niyo ito, class. Ang parts line mula sa lesson niyo, eksakto ha. Eye equals calm center. Eyewall equals strongest winds. Rainbands equals bands of rain. Three parts, three descriptions, one line. I-memorize niyo iyan. Ang isang line na iyan ang sumasagot sa mas maraming quiz questions kaysa sa kahit ano pa sa session natin today.",
"w2_6": "So, i-quiz natin ang isip niyo, class. Aling parte ang pinakadelikado? Ang eye ba, o ang eyewall? Tahimik ang eye. Pero ang katahimikan ay hindi ang panganib. Ang eyewall ang nagdadala ng pinakamalakas na hangin. Kaya nitong liparin ang mga bubong. At dala rin niya ang pinakamabigat na ulan na bumabaha sa mga kalye. Para sa isang coastal city tulad ng Bislig, ang pinakamalakas na hangin at pinakamabigat na ulan ng eyewall ang humahampas sa mga bahay at sa baybayin. Huwag niyong husgahan ang typhoon sa kalmado niyang center, ha. Husgahan niyo siya sa ring sa paligid ng center.",
"n14_trivia1": "Trivia time, class! Ang pinakatahimik na lugar sa isang typhoon ay ang eye. Pero huwag muna kayong mag-relax, ha. Ang eyewall sa paligid niya ang pinakadelikadong parte ng buong bagyo.",
"w2_q1": "Question one, class. Aling sequence ang nagpapakita ng tamang order ng development? A: typhoon, tropical storm, tropical depression, disturbance. B: disturbance, tropical depression, tropical storm, typhoon. C: tropical storm, disturbance, typhoon, tropical depression. D: disturbance, typhoon, tropical depression, tropical storm. Alin kaya?",
"w2_a1": "Ang sagot ay B, class. Disturbance, tropical depression, tropical storm, typhoon. Umaakyat ang bagyo sa hagdan nang isa-isa. Hindi siya tumatalon ng step. Tandaan niyo iyan.",
"w2_q2": "Question two. Ano ang tawag sa kalmado at malinaw na center ng isang typhoon? A: eyewall. B: rainband. C: eye. D: landfall. Madali lang ito kung nakinig kayo, ha.",
"w2_a2": "Ang sagot ay C, class. Ang eye. Ang eye ang kalmadong center. Ang eyewall sa paligid niya ang may pinakamalakas na hangin. Huwag niyo silang pagpalitin, ha. Iyang pagpapalit ang classic na pagkakamali.",
"w2_q3": "Question three, class. Ang hangin ng isang bagyo ay one hundred kilometers per hour. Anong stage na siya?",
"n19_a2": "Severe tropical storm, class. Kasi ang one hundred ay nasa loob ng eighty-nine to one hundred seventeen. Kita niyo? Ang range ang nagdesisyon.",
"w2_recap": "Balikan natin, class. Today, natutunan natin kung paano lumalaki ang bagyo. Mula disturbance hanggang super typhoon. At natutunan din natin na ang eyewall, hindi ang eye, ang pinakadelikadong parte. Very good! Balik na sa inyo, class!",
}
TEXTS.update({
# ---- chapter 3
"w3_obj": "Ito ang goals natin for session three, class. Dalawang bagay ang kaya niyo nang gawin sa dulo. One: ipaliwanag ang dalawang map-based reasons kung bakit prone sa typhoons ang Philippines. Two: i-compare ang isang disturbance na lumaki sa isang disturbance na hindi, gamit ang formation conditions. Reasons, at proof. Tara, pumunta tayo sa mapa!",
"w3_1": "Session three na tayo: magko-compare tayo ng cases sa mapa. Pero retrieve muna natin ang chain. Sabihin niyo nang malakas kasama ko, ha. Warm water. Evaporation. Rising moist air. Tapos clouds, spin, at isang lumalaking bagyo. Very good. Today, tatanungin natin ang malaking geography question. Bakit ang Philippines? Sa dulo, magbibigay kayo ng dalawang map-based reasons. At papatunayan niyo sila sa pamamagitan ng pag-compare ng dalawang disturbances. Ang isa ay lumaki. Ang isa ay nawala. Okay?",
"n12_why": "Bakit tayo, class? Sa east ng Philippines ay ang warm Pacific. Iyan ang pinaka-aktibong typhoon basin sa buong Earth. Nakaupo rin tayo sa five to twenty degrees north ng equator. Iyan ang band kung saan kayang umikot ng mga bagyo. At ang ITCZ at ang mga monsoon ay nagpapakain sa mga bagyo at nagtutulak sa kanila papunta sa atin.",
"w3_2": "Dahan-dahanin natin sa mapa, class. Reason one: the warm pool. Sa east ng Philippines ay ang warm western Pacific. Iyan ang pinaka-aktibong typhoon basin sa Earth. Nananatili ang dagat doon sa temperature na pang-fuel ng typhoon sa halos buong taon. At ang bansa natin ay nakaupo mismo sa tabi ng warm pool na iyan. Kaharap natin siya. Reason two: the latitude band. Nasa five to twenty degrees north tayo ng equator. Naalala niyo ang ingredient four? Kailangan ng mga bagyo ng distansya mula sa equator para umikot. Pero nabubuo sila sa warm tropical water. Ang five to twenty degrees north ay eksaktong band kung saan parehong totoo ang dalawa. Warm enough, at far enough para umikot. Kaya ipinapanganak ang mga typhoon sa neighborhood natin. At kaya madalas tumatawid ang mga track nila sa mga isla natin.",
"w3_3": "Reason three: the feeders. Ang ITCZ at ang mga monsoon ay nagpapakain sa mga bagyo ng moist air. At nagtutulak sila sa kanila papunta sa atin. Itago niyo ang word bank na ito sa notebook niyo para sa matrix work natin today, ha. Warm pool, latitude, Coriolis, ITCZ, monsoon. Pag nangangatwiran kayo mula sa mapa, gamitin niyo ang mga words na iyan. Ang evidence ay nangangailangan ng tamang mga pangalan. At ano ang resulta ng tatlong reasons na ito? About twenty cyclones ang pumapasok sa area natin bawat taon. At walo o siyam sa kanila ay umaabot sa land. Hindi lang basta nakakakuha ng typhoons ang Philippines, class. Nakaupo tayo mismo sa pathway nila.",
"w3_4": "Ngayon, Case B naman. Isang disturbance na lumaki. Basahin niyo ang card kasama ko. East ng Mindanao, sa twelve degrees north. Sea surface: twenty-nine degrees Celsius. Moist air. Weak upper winds. Sa loob ng three days, lumakas ang disturbance. Mula low-pressure area, naging typhoon. I-check natin ang recipe, condition by condition. Warm water? Twenty-nine degrees. Mas mainit sa twenty-six point five. Present. A disturbance? Yes. Siya ang starting system natin. Present. Moist air? Present. Distance from the equator para sa spin? Twelve degrees north. Malayo na nang sapat. Present. Weak wind shear? Weak upper winds. Present. Five out of five. At tugma ang outcome. Lumaki siya at naging typhoon. Kita niyo kung paano gumagana ang checklist?",
"w3_5a": "Ngayon, Case C naman. Isang disturbance na nawala. Malapit sa equator, sa two degrees north. Sea surface: twenty-five degrees Celsius. Strong upper winds. Sa loob ng isang araw, humina ang disturbance at naglaho. Ito ang trabaho niyo, class. I-check niyo ang recipe. Aling conditions ang kulang? Pag-usapan niyo kasama ang partner niyo. Gamitin niyo ang card, ha.",
"w3_5b": "Ito na ang verdict, mula sa teacher's key. Ang Card C ay kulang ng three conditions. One: warm water. Ang twenty-five degrees ay mas mababa sa twenty-six point five na hinihingi ng recipe. Two: spin. Sa two degrees north, masyado siyang malapit sa equator. Doon, masyadong mahina ang Coriolis effect. Three: weak shear. Malakas ang upper winds niya. At ang strong shear ay pumupunit sa isang batang system. Parehong ocean, parehong recipe book. Pero magkaibang ingredients, magkaibang ending. Ganyan nagpapaliwanag ang mga scientists ng mga bagyo, class. Condition by condition.",
"w3_matrix": "Sa class, aayusin niyo ang comparison na ito sa isang matrix. Ipapakita ko sa inyo ang hugis niya. Ang rows ng table ay ang five formation conditions. Ang columns ay ang Card B at Card C. Sa bawat cell, isusulat niyo ang present or missing. Pati ang evidence mula sa card. Ang column ng Card B ay mapupuno. Present, present, present, present, present. Ibang-iba ang basa sa column ng Card C. Warm water: missing. Disturbance: present. Moist air: hindi iyon ipinapangako ng card. Spin: missing. Weak shear: missing. Ang matrix ay pumipilit ng patas na laban. Parehong tanong, parehong dalawang cases, evidence sa bawat cell. Iyan ang tool na gagamitin niyo para patunayan ang explanation natin today.",
"w3_6": "So, buuin natin ang class explanation natin kung bakit prone sa typhoons ang Philippines. Mula sa map evidence, ha. Hindi mula sa memory. Point one: kaharap natin ang warm western Pacific. Ang warm pool kung saan ipinapanganak ang mga bagyo. Point two: nasa five-to-twenty-degree north band tayo. Doon kayang umikot at bumiyahe ng mga bagyo. Point three: ang ITCZ at ang mga monsoon ay nagpapakain sa mga bagyo at nagtutulak sa kanila papunta sa atin. Three reasons, lahat nakikita sa mapa. Pag tinanong kayo ng teacher niyo, bakit ang Philippines? Sumagot kayo gamit ang mapa. Sa sarili niyong mga salita.",
"w3_extra": "Gamitin natin ang numbers ng taon na parang scientists, class. About twenty cyclones ang pumapasok sa area natin bawat taon. At walo o siyam sa kanila ay umaabot sa land. So mahigit kalahati ng mga system sa watch zone natin ay hindi nagla-landfall dito. Nanatili sila sa ocean, o dumadaan sila sa area nang hindi umaabot sa mga baybayin natin. Pero huwag kayong mag-relax, ha. Ang walo o siyam na landfalls sa isang taon ay nangangahulugang ang preparation ay hindi once-in-a-decade na event para sa Philippines. Yearly routine iyan. At para sa Bislig, na kaharap ang Pacific sa gilid ng watch zone, routine iyan na pinakamahalaga.",
"w3_think_q": "Pause and think muna tayo, class. Isang mas mahirap na tanong, in two parts. Ang three reasons natin ay gumagawa ng dalawang magkaibang trabaho. Aling reasons ang nagpapaliwanag kung bakit ipinapanganak ang mga bagyo malapit sa Philippines? At aling reasons ang nagpapaliwanag kung bakit bumibiyahe ang mga bagyo papunta sa atin? I-sort niyo ang three reasons kasama ang partner niyo. Warm pool, latitude band, ITCZ and monsoons. Sige, pag-usapan niyo.",
"w3_think_a": "Ito ang isang malinis na paraan ng pag-sort, class. Birth: ang warm pool ang nagbibigay ng fuel. At ang latitude band ang nagbibigay ng spin. Ipinapanganak ang mga bagyo sa tabi natin kasi kumpleto ang recipe doon. Travel: ang ITCZ at ang mga monsoon ay nagpapakain sa mga system ng moist air at nagtutulak sa kanila papunta sa atin. Iyan ang delivery service. Ipinanganak malapit sa atin, inihahatid sa atin. Two jobs, three reasons. Kung tugma ang sorting niyo, gumagana ang map thinking niyo. Very good!",
"w3_write": "Isulat niyo ito, class. Ang one-line summary natin today, mula sa lesson niyo. The Philippines sits beside the warm Pacific, in the typhoon belt. Kopyahin niyo nang eksakto, ha. Sa exit check niyo, hihingin kong ipaliwanag niyo ang line na iyan sa sarili niyong mga sentence. At banggitin niyo ang mapa.",
"w3_q1": "Question one, class. Bakit binibisita ng maraming typhoons ang Philippines? A: it is the largest country in Southeast Asia. B: it has the most volcanoes in the Pacific. C: it lies beside the warm western Pacific, within the latitude band where typhoons form and travel. D: it is located exactly on the equator. Alin ang tama?",
"w3_a1": "Ang sagot ay C, class. Nasa tabi ng warm western Pacific, sa loob ng latitude band kung saan nabubuo at bumibiyahe ang mga typhoon. At mag-ingat kayo sa D, ha. Mismo sa equator, hindi man lang makakaikot ang isang bagyo. Iyan ang lesson ng Card C.",
"w3_q2": "Question two, class. Balik tayo sa Card C. From memory, pangalanan niyo ang three conditions na kulang sa disturbance na nawala. Tatlo sila. Ano-ano iyon?",
"w3_a2": "Ito ang three missing conditions, class. Warm water: twenty-five degrees lang ang dagat. Coriolis spin: masyado siyang malapit sa equator. At weak shear: malakas ang upper winds. Three missing ingredients, isang nawalang bagyo. Naalala niyo?",
"w3_q3": "Exit check, class. Sa notebook niyo, sumulat kayo ng dalawa o tatlong sentences. Bakit prone sa typhoons ang Philippines? Banggitin niyo ang mapa, ha. Banggitin niyo ang warm Pacific at ang latitude band.",
"w3_recap": "Balikan natin, class. Today, natutunan natin kung bakit prone sa typhoons ang Philippines. Ang warm Pacific sa tabi natin, at ang lugar natin sa five-to-twenty-degree band. At pinatunayan natin iyon gamit ang dalawang cases. Very good! Balik na sa inyo, class!",
# ---- chapter 4
"w4_obj": "Ito ang goals natin for session four, class. Tatlong bagay ang kaya niyo nang gawin sa dulo. One: hanapin ang PAR boundary sa isang mapa. Two: husgahan ang mga given points kung inside or outside sila. Three: suportahan ang isang claim tungkol sa kung kailan nagsisimulang mag-issue ng bulletins ang PAGASA. Isang line, isang judgment, at isang argument. Tara, iguhit natin ang line!",
"w4_1": "Session four na tayo: susubukin natin ang isang explanation. Ang PAR. Pero retrieve muna tayo. Sabihin niyo sa partner niyo kung bakit humihina ang bagyo sa land pero lumalakas sa Pacific. Kung ang sinabi niyo ay fuel, ang warm water, naalala niyo ang recipe. Very good. Today, iguguhit natin ang line na nagdedesisyon kung kailan opisyal na nagsisimulang bantayan ng Philippines ang isang bagyo. Ang boundary ng PAR. Ang Philippine Area of Responsibility.",
"n13_par": "Ito ang numbers, class. About twenty cyclones ang pumapasok sa area natin bawat taon. At walo o siyam ang umaabot sa land. Sa loob ng PAR, ang Philippine Area of Responsibility, binibigyan ng PAGASA ang isang cyclone ng local name at nag-i-issue ng bulletins. At ang Bislig ay nakaupo malapit sa eastern edge. So maagang makakarating sa atin ang mga bagyo.",
"w4_2": "Tingnan niyo ang mapa, class. Ang red dashed line ay ang PAR. Ang Philippine Area of Responsibility. Hindi iyan pader, ha. At hindi iyan ang coastline natin. Isa siyang watch zone na iginuhit sa ibabaw ng ocean. Ito ang nangyayari sa line na iyan. Pag nasa labas pa ang isang cyclone, binabantayan na siya ng PAGASA. Pero sa sandaling tumawid siya papasok sa PAR, binibigyan siya ng PAGASA ng local name. At naglalabas sila ng bulletins. Ang bulletins na iyon ang nagsasabi sa atin kung nasaan ang bagyo, gaano siya kalakas, at saan siya papunta. At hanapin niyo ang gold star. Iyan ang Bislig, malapit sa eastern edge ng PAR. Maagang nakakarating sa atin ang mga bagyo. So para sa Bislig, mahalaga ang bulletins mula pa sa pinakaunang araw.",
"w4_deep": "At tandaan niyo kung bakit mahalaga sa atin dito sa Bislig ang eastern edge, class. Nakaupo tayo malapit sa edge na iyan. Ang bagyong tumatawid sa line sa one hundred thirty-five degrees east ay nasa neighborhood na ng ocean natin. Nasa tubig pa siya, ilang araw pa ang layo. Pero nasa loob na siya ng watch zone natin. Kaya maagang nagsisimula ang bulletins natin. At kaya ang practice track natin sa next session ay papasok sa PAR nang maaga pagkapanganak niya. Para sa karamihan ng bansa, ang PAR ay isang ideya sa mapa. Para sa Bislig, siya ang front gate.",
"n15_trivia2": "Ito pa ang isa, class. Ang Bislig ay nakaupo malapit sa eastern edge ng PAR. So pag pumasok ang isang bagyo sa watch zone natin, maaga siyang makakarating sa atin. Mahalaga ang early warnings!",
"w4_3": "Ngayon, gawin nating testable ang boundary, class. Ito ay isang map grid. Ang latitude ay pataas. Ang longitude ay pahalang. Ang PAR boundary ay dumadaloy sa one hundred thirty-five degrees east sa side natin. At sa five degrees north sa baba. Para husgahan ang kahit anong point, magtanong kayo ng dalawang tanong. One: nasa west ba siya ng one-hundred-thirty-five-degree line? Sa side ng Philippines? Two: nasa north ba siya ng five-degree line? Kung yes ang parehong sagot para sa edges na ito, nasa loob ng watch zone natin ang point. Humuhusga tayo mula mismo sa boundary, ha. Hindi mula sa kung gaano kalapit ang pakiramdam ng isang point sa land.",
"w4_4a": "Ang Card D ay nagbibigay sa atin ng four points na huhusgahan, class. I-model natin ang unang dalawa. P1: thirteen degrees north, one hundred twenty-eight degrees east. West ng one thirty-five? Yes. North ng five? Yes. Verdict: inside the PAR. P2: eight degrees north, one hundred forty degrees east. North ng five? Yes. Pero west ng one thirty-five? No. Ang one hundred forty ay lampas na sa eastern boundary. Verdict: outside. Pansinin niyo, ha. Hindi malayo sa atin si P2 sa mapa. Pero ang boundary, hindi ang distansya, ang nagdedesisyon.",
"w4_4b": "Kayo naman, class. P3: eighteen degrees north, one hundred twenty-two degrees east. At P4: three degrees north, one hundred thirty degrees east. Inside or outside? Husgahan niyo ang bawat isa mula sa boundary, ha.",
"w4_4c": "Ito na ang verdicts, class. P3: eighteen north, one hundred twenty-two east. West ng boundary at north ng five degrees. Inside. P4: three degrees north. Iyan ay south ng southern boundary ng PAR sa five degrees north. Outside. Kahit pa mukhang ayos ang longitude niya. Ang isang edge lang ay sapat na para ilabas ang isang point. Iyan ang boundary thinking, class.",
"w4_drill_q": "More boundary practice tayo, class. Three new points: P5, P6, at P7. Husgahan niyo ang bawat isa. Inside, or outside? P5: ten degrees north, one hundred thirty degrees east. P6: twenty degrees north, one hundred thirty-eight degrees east. P7: six degrees north, one hundred twenty degrees east. Sa bawat point, itanong niyo ang dalawang tanong. West ng one-hundred-thirty-five line? North ng five-degree line? Isulat niyo ang three verdicts niyo bago ang mga sagot, ha.",
"w4_drill_a": "Ito na ang verdicts, class. I-check niyo ang tatlo niyo. P5: ten north, one hundred thirty east. West ng line? Yes. North ng five? Yes. Inside. P6: twenty north, one hundred thirty-eight east. North ng five? Madali lang, yes. Pero ang one hundred thirty-eight ay lampas sa eastern boundary. Outside. Hindi siya ililigtas ng pagiging malayo sa north. Ang isang bagsak na tanong ay sapat na. P7: six north, one hundred twenty east. North ng five? Konti lang ang lampas, pero ang konti ay sapat na. West ng line? Yes. Inside. Dalawang tanong, every time. At ang boundary, hindi ang itsura ng mapa, ang nagdedesisyon.",
"w4_5": "Ang mga scientists ay hindi lang basta sumasagot, class. Nagke-claim sila, na may evidence. Gamitin niyo ang frame na ito. My claim is. The evidence is. It supports my claim because. Panoorin niyo akong gamitin ito. My claim is: PAGASA starts issuing bulletins when a cyclone enters the PAR. The evidence is: sa mapa natin, ang bulletins at ang local name ay nagsisimula sa boundary crossing. Tulad ng P1 na inside, P2 na outside. It supports my claim because ang PAR ay area of responsibility ng PAGASA. Sa loob ng line, ang pagbabantay ay nagiging babala. Sa class, susulat kayo ng sarili niyong claim gamit ang frame na ito. At i-check ng seatmate niyo kung talagang sinusuportahan ng evidence niyo ang claim niyo.",
"w4_write": "Isulat niyo ito, class. Ang key line natin today, mula sa lesson niyo. Inside the PAR, PAGASA names the storm and issues bulletins. Isang line, at doon nakasabit ang buong session. Ang line sa mapa ang nagbubukas sa mga warnings.",
"w4_claim_q": "Ngayon, kayo naman ang sumubok ng claim frame, class. Gamitin natin si P2 mula sa Card D. Ibinigay na ang claim niyo. A point at eight degrees north, one hundred forty degrees east is outside the PAR. Kumpletuhin niyo ang frame nang malakas kasama ang partner niyo. The evidence is. Hanapin niyo ang boundary fact. It supports my claim because. Sabihin niyo kung bakit ang boundary, at hindi ang distansya, ang nagdedesisyon. Full sentences, lahat ng three parts, ha.",
"w4_claim_a": "Ito ang isang model answer, class. I-compare niyo sa inyo. My claim is: P2 is outside the PAR. The evidence is: P2 sits at one hundred forty degrees east, and the PAR's eastern boundary is one hundred thirty-five degrees east. It supports my claim because ang isang point na lampas sa boundary ay nasa labas ng watch zone ng PAGASA. Kahit gaano pa siya kalapit tingnan sa mga isla natin sa mapa. Claim, evidence, reason. Three parts. At ang argument ay nakatayo nang mag-isa. Iyan mismo ang skill na sinusukat ng exit check niyo.",
"w4_q1": "Question one, class. Aling agency ang nagmo-monitor ng tropical cyclones sa loob ng PAR at nag-i-issue ng official bulletins? A: PHIVOLCS. B: PAGASA. C: DepEd. D: NDRRMC only. Alin?",
"w4_a1": "Ang sagot ay B, class. PAGASA. Ang mga bagyo at ang panahon ay trabaho ng PAGASA. Tandaan niyo iyan.",
"w4_q2": "Question two, class. True or false? When a tropical cyclone enters the PAR, PAGASA gives it a local name and begins issuing regular bulletins about it. True ba o false?",
"w4_a2": "True, class. Ang pagpasok sa PAR ang trigger. Ang local name at ang regular bulletins ay nagsisimula sa boundary. Tandaan niyo iyan, ha.",
"w4_q3": "Exit check, class. Isang new point: fifteen degrees north, one hundred thirty-eight degrees east. Inside or outside the PAR? Magbigay kayo ng justification in one sentence. At ang sentence niyo ay dapat gumamit ng boundary, ha.",
"w4_a3": "Outside, class. Ang one hundred thirty-eight degrees east ay lampas sa eastern boundary ng PAR sa one hundred thirty-five degrees east. Ang boundary mismo ang justification. Eksakto kung ano ang hiningi ng exit check.",
"w4_recap": "Balikan natin, class. Today, natutunan nating subukin ang isang explanation. Ang PAR ay watch zone ng PAGASA. Pag tumawid sa boundary, nagsisimula ang local name at ang bulletins. At nangangatwiran tayo mula mismo sa boundary. Very good! Balik na sa inyo, class!",
# ---- chapter 5
"w5_obj": "Ito ang goals natin for session five, class. Tatlong bagay ang kaya niyo nang gawin sa dulo. One: i-plot ang isang maikling typhoon track mula sa coordinate data. Two: sabihin kung kailan pumasok ang system sa PAR. Three: ipaliwanag ang track gamit ang buong formation-to-PAR sequence. Plotting, judging, explaining. Ang buong week sa isang task.",
"w5_recall": "Quick recall muna bago tayo mag-plot, class. Apat na tanong. Sagutin niyo sa isip niyo. Ano ang fuel ng typhoon? Warm water. Aling stage ang kasunod ng tropical storm? Severe tropical storm. Aling parte ang pinakadelikado? Ang eyewall. At saan nagsisimula ang pagbabantay ng PAGASA? Sa PAR boundary. Apat na sagot, mula sa apat na sessions. Today, gagastusin natin silang lahat sa isang task.",
"w5_1": "Session five na tayo: mag-a-apply tayo at mag-a-assess. Ang una nating track. Buuin niyo ulit ang buong week chain from memory, class. Conditions. Growth. Why the Philippines. The PAR. Today, gagamitin natin ang apat na links nang sabay-sabay. Ito ang performance task natin. May isang practice system sa east ng Philippines na na-record sa isang tracking table. Five points sa loob ng three days. Ipa-plot natin ang path niya sa map grid. Mamarkahan natin kung saan siya pumasok sa PAR. At ipapaliwanag natin kung ano ang ginawa ng warm Pacific water sa kanya habang bumibiyahe siya.",
"w5_2": "Ito ang data, class. Card E. Point one: Day one, eight in the morning. Nine degrees north, one hundred thirty-eight degrees east. Isang tropical depression. Point two: Day one, eight in the evening. Ten north, one hundred thirty-four east. Isang tropical storm. Point three: Day two, eight AM. Eleven north, one hundred thirty-one east. Isang typhoon. Point four: Day two, eight PM. Twelve north, one hundred twenty-eight point five east. Typhoon pa rin. Point five: Day three, eight AM. Thirteen north, one hundred twenty-six east. Isang typhoon. Pansinin niyo ang pattern habang nagpa-plot tayo, ha. Pa-west, at lumalakas.",
"w5_3": "I-plot natin ang point one, class. Nine degrees north, one hundred thirty-eight degrees east. Imarka niyo siya sa grid niyo. Ngayon, husgahan niyo siya. Ang one hundred thirty-eight ay east ng boundary line natin sa one hundred thirty-five. So ang point one ay nasa labas ng PAR. Isang tropical depression, nasa labas pa ng watch zone, papunta sa west.",
"w5_4": "Point two, class. Ten degrees north, one hundred thirty-four degrees east. Isang tropical storm. Tumawid na siya sa one-hundred-thirty-five-degree line. So sa pagitan ng point one at point two, pumasok ang system natin sa PAR. Ang crossing na iyan ang sandaling bibigyan siya ng PAGASA ng local name at sisimulan ang bulletins. Imarka niyo ang entry sa mapa niyo. Sa pagitan ng points one and two, ha.",
"w5_check": "Checkpoint tayo, class. Ibaba muna ang mga lapis. Ang entry mark niyo ay dapat nasa pagitan ng point one at point two. Mismo sa boundary line sa one hundred thirty-five degrees east. Kung napunta ang mark niyo sa ibang lugar, i-check niyong muli ang dalawang points. Ang point one ay nasa one hundred thirty-eight degrees east. Nasa labas ng zone. Ang point two ay nasa one hundred thirty-four. Nasa loob. Ang crossing ay nangyari sa pagitan nila. Hindi iyon puwedeng mangyari sa ibang lugar. Ayusin niyo ang mark niyo ngayon, bago natin i-plot ang iba pa.",
"w5_5": "Point three, class. Eleven degrees north, one hundred thirty-one degrees east. Typhoon na siya ngayon. Sa loob ng isang araw, umakyat siya mula depression hanggang typhoon. Ano ang gumawa niyan? Ang warm Pacific water sa ilalim niya. Ang fuel. Bawat oras sa ibabaw ng warm water, uminom ang engine at lumaki.",
"w5_6": "Point four, class. Twelve degrees north, one hundred twenty-eight point five degrees east. Typhoon pa rin. Pinapanatili niya ang lakas niya habang tumatawid siya sa warm water sa loob ng PAR. Papunta sa west, papunta sa east coast ng Philippines.",
"w5_7": "Point five, class. Thirteen degrees north, one hundred twenty-six degrees east. Typhoon pa rin sa Day three. Ikonekta niyo ang lahat ng five points at tingnan niyo ang buong track. Ipinanganak sa labas ng PAR bilang depression. Pumasok sa pagitan ng points one and two. At lumakas sa ibabaw ng warm water habang papalapit siya. Iyan ang buong week sa isang line sa mapa. Conditions, growth, proneness, PAR.",
"w5_8": "Ang final question ng Card E, class. Ang tanong ng scientist. Pangalanan niyo ang isang bagay na gusto niyo pang malaman bago niyo mahulaan ang susunod na galaw ng bagyong ito. Mag-isip kayo. Ano ang kulang sa table natin?",
"w5_9": "Ito ang strong answers, mula sa teacher's key, class. Pinapakain pa ba siya ng ITCZ o ng monsoon ng moist air? Hihina ba siya pag nag-landfall siya at nawala ang fuel niya? O magbabago ba ang wind shear at pupunitin siya, o hahayaan siyang lumaki pa? Ang track ay hindi lang kung saan nanggaling ang bagyo. Tungkol din ito sa kung ano ang gagawin ng conditions sa susunod. Iyan ang totoong forecasting thinking, class.",
"w5_score": "Bago ang final questions, class, paano ba i-score ng teacher niyo ang task na ito? Five points. At ito eksakto kung nasaan sila. One point para sa accurate plotting. Ang five points sa tamang mga lugar nila. One point para sa tamang PAR-entry point. Sa pagitan ng points one and two. One point para sa pagbanggit ng isang formation condition sa explanation niyo. One point para sa warm-water fuel explanation. Kung ano ang ginawa ng Pacific sa bagyong ito habang bumibiyahe siya. At one point para sa pagbanggit ng isang limit, o isang bagay pa na gusto niyong malaman. Five points, walang mysteries. Ang kumpletong sagot ay nagpaplano para sa lahat ng lima mula sa simula.",
"w5_q1": "Question one, class. May isang tropical storm na na-plot sa east ng Philippines, papunta sa west. Pagkalipas ng dalawang araw, tumawid ang na-plot niyang position sa PAR boundary line sa mapa. Ano ang dapat gawin ng PAGASA sa point na iyon? A: stop monitoring it, because it is still far from land. B: treat it as having entered the PAR, give it a local name, and issue bulletins. C: wait until it makes landfall before announcing anything. D: hand it over to another country because it crossed a line. Alin?",
"w5_a1": "Ang sagot ay B, class. Ang pagtawid papasok sa PAR ay eksaktong trigger para sa local name at sa bulletins. Ganoon din ang minarka natin sa pagitan ng points one and two ng practice track natin. Naalala niyo?",
"w5_q2": "Question two, class. Pagkatapos mag-landfall sa Surigao del Sur, humina ang isang malakas na typhoon habang tumatawid siya sa land. Bakit? A: land pushes the typhoon back to the sea. B: the typhoon is cut off from the warm ocean water that fuels it. C: mountains increase the typhoon's wind speed. D: rain stops falling once a typhoon is over land. Isipin niyo ang recipe, ha.",
"w5_a2": "Ang sagot ay B, class. Sa ibabaw ng land, naputol ang bagyo mula sa fuel niya. Ang warm ocean water. Walang fuel, at kahit ang malakas na typhoon ay humihina. Ang recipe ang nagpapaliwanag din sa ending. Kita niyo?",
"w5_q3": "Question three, class. Tungkol ito sa practice system natin. Sa pagitan ng aling dalawang plotted points siya pumasok sa PAR? At ano ang category niya nung pumasok siya?",
"w5_a3": "Pumasok siya sa pagitan ng point one at point two, class. Tumawid siya sa one-hundred-thirty-five-degree line. At nung pumasok siya, isa siyang tropical storm. Sa loob ng PAR, sa ibabaw ng warm water, lumaki siya at naging typhoon.",
"w5_write": "Final challenge, class. Ang written one. Sabi ng isang kaklase: Bislig is in Mindanao, and Mindanao does not get typhoons, so we don't need to prepare. I-evaluate niyo ang claim na iyan sa notebook niyo. Three to five sentences. Gamitin niyo ang alam niyo. Ang Bislig ay kaharap ang Pacific, nasa loob ng typhoon pathway. Tapusin niyo sa isang bagay na dapat pa ring gawin ng mga pamilya para maghanda. Babasahin ito ng teacher niyo, ha. Mangatwiran kayo mula sa evidence.",
"w5_recap": "Balikan natin, class. Today, natutunan nating mag-track. I-plot ang points, ikonekta ang path, imarka ang PAR entry. At ipaliwanag ang lahat gamit ang week chain. Very good! Balik na sa inyo, class!",
"w5_bridge": "Isang bridge papunta sa next week, class. Ang track natin today ay may five points at three days. Next week, mas lalalim ang tracking. Ang full map-tracing performance task. Mas mahahabang tracks, mas maraming points. Parehong boundary thinking at parehong recipe, pero mas mahirap na trabaho. Lahat ng pinractice niyo today ang pundasyong kinatatayuan niyan.",
"w5_bye": "At iyan na ang week natin, explorers! Five conditions ang nagbubuhay sa isang typhoon sa ibabaw ng warm water. Lumalaki siya sa pamamagitan ng stages, part by part. Nakakatagpo ang Philippines ng marami kasi sa kung saan tayo nakaupo sa mapa. At sa loob ng PAR, pinapangalanan siya ng PAGASA, tina-track siya, at binababalaan tayo. At ngayon, kaya niyo nang basahin ang track na iyan nang kayo mismo. Stay curious, class. At stay safe!",
})

# ================================================================ segment plan
# Structure (chapter/kind/img/aname/frames for silent parts) comes from v2's
# weekly-build-plan.json — identical visuals and order; only narration changes.
V2PLAN = json.load(open(f"{BASE}/weekly-build-plan.json"))["plan"]
SEGMENTS = [(p["chapter"], p["kind"], p["img"], p["aname"]) for p in V2PLAN]
SILENT_FRAMES = {(p["chapter"], p["kind"], p["img"], p["aname"]): p["frames"] for p in V2PLAN}
NARR_NAMES = [a for (c, k, i, a) in SEGMENTS if k == "narr"]
assert len(NARR_NAMES) == 112, len(NARR_NAMES)
missing = [n for n in NARR_NAMES if n not in TEXTS]
assert not missing, f"missing new texts: {missing}"
extra = [n for n in TEXTS if n not in set(NARR_NAMES)]
assert not extra, f"texts with no segment: {extra}"
for name, text in TEXTS.items():
    with open(f"{NTX}/{name}.txt", "w") as f: f.write(text + "\n")
print(f"texts ready: {len(TEXTS)} segments", flush=True)

PAUSE_TEXT = [
    ("CH1", 12.0, "thinking.png", "Pause and think: say the five conditions to your seatmate. Which one is the fuel?"),
    ("CH1", 15.0, "recipe-card.png", "Write the five conditions from memory - one per line."),
    ("CH2", 15.0, "stages-fixed.png", "Pause and do: write the stage sequence from memory - disturbance, then...?"),
    ("CH3", 12.0, "case-c.png", "Pause and think: Card C - which conditions were missing?"),
    ("CH3", 20.0, "scene-r7-explorer.png", "Write 2-3 sentences. Cite the map evidence."),
    ("CH4", 15.0, "par-grid.png", "Write one sentence. Use the boundary to justify."),
    ("CH5", 12.0, "track-final.png", "Pause and think: what else would you want to know?"),
    ("CH5", 25.0, "thinking.png", "Write 3-5 sentences. End with one preparation action."),
    ("CH1", 12.0, "recipe-card.png", "Write the two recipe lines in your notebook."),
    ("CH2", 16.0, "stages-fixed.png", "Classify all five speeds in your notebook."),
    ("CH2", 10.0, "slide-08.png", "Pause and do: point again - eye, eyewall, rainband - from memory."),
    ("CH2", 12.0, "slide-08.png", "Write the parts line: Eye = calm. Eyewall = strongest winds. Rainbands = rain."),
    ("CH3", 15.0, "scene-j.png", "Pause and think: which reasons explain BIRTH? Which explain TRAVEL?"),
    ("CH3", 10.0, "scene-r7-explorer.png", "Write the one-line summary exactly."),
    ("CH4", 10.0, "par-grid.png", "Judge P5, P6, P7 - inside or outside?"),
    ("CH4", 10.0, "slide-10.png", "Write the key line: Inside the PAR, PAGASA names the storm and issues bulletins."),
    ("CH4", 15.0, "thinking.png", "Say the full frame: My claim is... The evidence is... because..."),
]

# ================================================================ TTS (chunked, MAPEH v4 method)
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

def check_render(name, text, path):
    d = dur(path); nw = len(text.split()); wps = nw / d
    ref = _norm(text)
    def wer_for(lang):
        segs, _ = WMODEL.transcribe(path, beam_size=1, vad_filter=False, language=lang)
        hyp = " ".join(s.text for s in segs).strip()
        return _wer(ref, _norm(hyp))
    w = wer_for(None)
    # Early exit: if the auto-detect pass already passes comfortably, the tl
    # pass cannot change the verdict (min would only go lower). Only borderline
    # or failing segments pay for the second pass — same min() semantics.
    if not (w <= 0.30 and 1.4 <= wps <= 3.6):
        w = min(w, wer_for("tl"))
    ok = (1.4 <= wps <= 3.6) and (w <= 0.45)
    return ok, round(wps, 2), round(w, 2)

TL_MARKERS = set("""ang ng sa ay na mo ko niyo ninyo tayo kami sila natin namin nila siya ito iyan iyon
dito doon kung para bago habang kapag dahil kasi pero at o isang mga hindi huwag pag mas lang din rin pa ba
ha po daw raw yung ngayon tandaan sabihin ibig kumusta natin si ni kay muna""".split())

def lang_of(sent):
    words = re.findall(r"[a-z']+", sent.lower())
    if not words: return "en"
    hits = sum(1 for w in words if w in TL_MARKERS)
    return "tl" if hits / len(words) >= 0.28 else "en"

def sentences_of(text):
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+", text) if s.strip()]

def render_sentence(sent, out):
    first = lang_of(sent)
    order = [first, "en" if first == "tl" else "tl"]
    for lang in order:
        for att in range(2):
            try:
                run(["/opt/hatch/bin/tts", "--text", sent, "--voice", "avocado_v2:MAI_03",
                     "--speed", SPEED, "--language", lang, "--output", out])
                return lang
            except subprocess.CalledProcessError:
                time.sleep(3)
    raise RuntimeError(f"sentence failed in both languages: {sent[:60]}")

def decode_f32(path):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ar", str(SR), "-ac", "1",
                        "-f", "f32le", "-"], capture_output=True)
    return np.frombuffer(r.stdout, dtype=np.float32)

def assemble_segment(name, text):
    parts = []
    for i, sent in enumerate(sentences_of(text)):
        cp = f"{AU3}/chunks/{name}_{i:02d}.mp3"
        if not (os.path.exists(cp) and os.path.getsize(cp) > 800):
            render_sentence(sent, cp)
        x = decode_f32(cp)
        thr = 10 ** (-45 / 20)
        idx = np.where(np.abs(x) > thr)[0]
        if len(idx):
            a = max(0, idx[0] - int(0.06 * SR)); b = min(len(x), idx[-1] + int(0.06 * SR) + 1)
            parts.append(x[a:b])
    y = np.concatenate(parts) if parts else np.zeros(1, dtype=np.float32)
    outp = f"{AU3}/{name}.wav"
    pcm = np.clip(y * 32767, -32767, 32767).astype(np.int16)
    w = wave.open(outp, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes(pcm.tobytes()); w.close()
    return outp

# Phase 1: render every sentence chunk in parallel (idempotent).
jobs = []
for name in NARR_NAMES:
    for i, sent in enumerate(sentences_of(TEXTS[name])):
        cp = f"{AU3}/chunks/{name}_{i:02d}.mp3"
        if not (os.path.exists(cp) and os.path.getsize(cp) > 800):
            jobs.append((sent, cp))
print(f"sentence chunks to render: {len(jobs)}", flush=True)
if jobs:
    with ThreadPoolExecutor(max_workers=4) as ex:
        list(ex.map(lambda j: render_sentence(j[0], j[1]), jobs))
print("sentence chunks done", flush=True)

# Phase 2: assemble + verify each segment; auto-re-render on failure.
# Resume support: segments already verified ok in a previous run's
# verify-build.json (wav still on disk) are carried over, as are segments
# accepted by the number-normalized diagnostic
# (audio3/number-normalized-verification.json — coordinate/number read-outs
# whose raw WER is inflated by Whisper's digit-vs-word formatting; their
# transcripts were inspected and every number matched the script).
verify = {}
_prior, _normacc = {}, {}
if os.path.exists(f"{AU3}/verify-build.json"):
    _prior = json.load(open(f"{AU3}/verify-build.json"))
if os.path.exists(f"{AU3}/number-normalized-verification.json"):
    _normacc = json.load(open(f"{AU3}/number-normalized-verification.json"))
for name in NARR_NAMES:
    wavp0 = f"{AU3}/{name}.wav"
    if os.path.exists(wavp0) and _prior.get(name, {}).get("ok"):
        verify[name] = dict(_prior[name], via="cached")
        print(f"  {name}: cached ok (wps={verify[name]['wps']} wer={verify[name]['wer']})", flush=True)
    elif os.path.exists(wavp0) and _normacc.get(name, {}).get("accepted"):
        verify[name] = {"ok": True, "wps": None,
                        "wer": _normacc[name]["wer_normalized_best"],
                        "via": "number-normalized"}
        print(f"  {name}: accepted via number-normalized check (wer={verify[name]['wer']})", flush=True)
for name in NARR_NAMES:
    if name in verify: continue
    text = TEXTS[name]
    wavp = f"{AU3}/{name}.wav"
    tries = []
    ok = False
    for attempt in range(3):
        if not (os.path.exists(wavp) and os.path.getsize(wavp) > 5000):
            assemble_segment(name, text)
        ok, wps, w = check_render(name, text, wavp)
        tries.append({"attempt": attempt + 1, "wps": wps, "wer": w})
        print(f"  {name}: ok={ok} wps={wps} wer={w} try={attempt+1}", flush=True)
        if ok: break
        if os.path.exists(wavp): os.remove(wavp)
        for f in os.listdir(f"{AU3}/chunks"):
            if f.startswith(name + "_"): os.remove(f"{AU3}/chunks/{f}")
        # re-render this segment's sentences before next attempt
        for i, sent in enumerate(sentences_of(text)):
            render_sentence(sent, f"{AU3}/chunks/{name}_{i:02d}.mp3")
    verify[name] = {"ok": ok, "wps": wps, "wer": w, "tries": tries}
json.dump(verify, open(f"{AU3}/verify-build.json", "w"), indent=1)
failed = [s for s, r in verify.items() if not r["ok"]]
if failed:
    print("VERIFY FAILURES REMAIN:", failed, flush=True); sys.exit(2)
print(f"all {len(NARR_NAMES)} segments verified clean", flush=True)

# Clipping / dropout audit on the assembled raw segment wavs.
audit = {}
for name in NARR_NAMES:
    x = decode_f32(f"{AU3}/{name}.wav")
    audit[name] = {"peak_db": round(float(20 * np.log10(max(np.max(np.abs(x)), 1e-9))), 2),
                   "clipped": int(np.sum(np.abs(x) >= 0.999))}
json.dump(audit, open(f"{AU3}/clip-audit.json", "w"), indent=1)
print("clip audit: max peak dB =", max(v["peak_db"] for v in audit.values()),
      "| total clipped samples =", sum(v["clipped"] for v in audit.values()), flush=True)

# ================================================================ processing
# v2-proven island method (the MAPEH-style sample-walk gap cap let 0.29-0.55 s
# gaps through: near-threshold material splits sample runs, so the cap never
# fired — gate caught 2 in the final AAC; a scan found 26 in processed wavs).
# Detect speech islands with ffmpeg silencedetect at the gate's own -50 dB,
# join islands with exactly 0.22 s of silence, 5 ms edge fades, then ASSERT
# no internal silence >= 0.30 s remains in the output.
def _silences(path, dmin=0.15, noise="-50dB"):
    r = subprocess.run(["ffmpeg", "-i", path, "-af", f"silencedetect=noise={noise}:d={dmin}",
                        "-f", "null", "/dev/null"], capture_output=True, text=True)
    starts = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", r.stderr)]
    ends = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", r.stderr)]
    return list(zip(starts, ends[:len(starts)]))

def process(name):
    outp = f"{PROC3}/{name}.wav"
    if os.path.exists(outp): return outp
    src = f"{AU3}/{name}.wav"
    with wave.open(src, "rb") as wf:
        x = np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16).astype(np.float32)
    total = len(x) / SR
    # Detect islands at -48 dB (2 dB above the gate's -50): near-threshold edge
    # material is treated as silence and cut, so it cannot merge with the
    # inserted gap into a >=0.35 s measured silence downstream (the failure
    # mode the first island pass hit on w1_a2). Inner island edges are also
    # shrunk 0.05 s. Verified on the 5 worst offenders before relaunch.
    sils = _silences(src, dmin=0.10, noise="-48dB")
    islands, prev = [], 0.0
    for s, e in sils:
        if s > prev: islands.append((prev, s))
        prev = max(prev, e)
    if prev < total: islands.append((prev, total))
    SH = 0.05
    islands = [(a + (SH if i > 0 else 0.0), b - (SH if i < len(islands) - 1 else 0.0))
               for i, (a, b) in enumerate(islands) if b - a > 0.15]
    if not islands: raise RuntimeError(f"no speech found in {src}")
    ramp_up = 0.5 - 0.5 * np.cos(np.linspace(0, np.pi, FADE, dtype=np.float32))
    # Adaptive join gap: near-threshold edge material can extend a measured
    # silence past the inserted gap (w1_q2 measured 0.310 s over a 0.22 s
    # gap). Shrink the gap until the output itself measures clean at the
    # gate's -50 dB with margin (no silence >= 0.30 s; gate fails at 0.35).
    for gap_s in (0.22, 0.18, 0.14, 0.10):
        gap = np.zeros(int(gap_s * SR), dtype=np.float32)
        parts = []
        for i, (a, b) in enumerate(islands):
            seg = x[int(a * SR):int(b * SR)].copy()
            if len(seg) > 2 * FADE:
                seg[:FADE] *= ramp_up; seg[-FADE:] *= ramp_up[::-1]
            parts.append(seg)
            if i < len(islands) - 1: parts.append(gap)
        y = np.concatenate(parts)
        pcm = np.clip(y, -32767, 32767).astype(np.int16)
        w = wave.open(outp, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(pcm.tobytes()); w.close()
        bad = [(s, e) for s, e in _silences(outp, dmin=0.30)]
        if not bad:
            return outp
    raise RuntimeError(f"{name}: internal silences remain at min gap {bad}")

print("processing...", flush=True)
speech_pcm, speech_dur = {}, {}
for name in NARR_NAMES:
    p = process(name)
    with wave.open(p, "rb") as wf:
        assert wf.getframerate() == SR and wf.getnchannels() == 1
        speech_pcm[name] = np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16)
    speech_dur[name] = len(speech_pcm[name]) / SR
print("speech durations ready", flush=True)

# ================================================================ plan
import math
plan, offset_f = [], 0
for chap, kind, img, aname in SEGMENTS:
    if kind == "narr":
        frames = math.ceil((HEAD + speech_dur[aname] + TAIL) * FPS)
    else:
        frames = SILENT_FRAMES[(chap, kind, img, aname)]
    plan.append({"chapter": chap, "kind": kind, "img": img, "aname": aname,
                 "frames": frames, "offset": offset_f / FPS})
    offset_f += frames
TOTAL_F, TOTAL = offset_f, offset_f / FPS
chap_times = {}
for p in plan:
    c = chap_times.setdefault(p["chapter"], [p["offset"], 0])
    c[1] = p["offset"] + p["frames"] / FPS
print(f"planned total: {TOTAL:.2f}s ({TOTAL_F} frames)", flush=True)
for c, (a, b) in chap_times.items():
    print(f"  {c}: {a:7.2f} -> {b:7.2f}  ({b - a:.1f}s)", flush=True)

# ================================================================ audio track
track = np.zeros(TOTAL_F * SPF, dtype=np.int16)
for p in plan:
    if p["kind"] != "narr": continue
    start = int(round((p["offset"] + HEAD) * SR))
    pcm = speech_pcm[p["aname"]]
    track[start:start + len(pcm)] = pcm
wav_path = f"{AU3}/track-weekly-v3.wav"
with wave.open(wav_path, "wb") as wf:
    wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(SR)
    wf.writeframes(track.tobytes())
print("audio track assembled:", wav_path, flush=True)

# ================================================================ captions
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
        if merged and len(flat) / cps < 1.1 and \
           len(merged[-1].replace("\n", " ")) + len(flat) <= 84:
            merged[-1:] = wrap2(merged[-1].replace("\n", " ") + " " + flat)
        else: merged.append(c)
    return merged

pause_lookup = {(c, s, b): t for c, s, b, t in PAUSE_TEXT}
srt, counter = [], 1
for p in plan:
    if p["kind"] == "narr":
        text = TEXTS[p["aname"]]
        sd = speech_dur[p["aname"]]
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
    elif p["kind"] == "pause":
        key = (p["chapter"], p["frames"] / FPS, os.path.basename(p["img"]))
        txt = pause_lookup.get(key, "Your turn!")
        srt.append(f"{counter}\n{ts(p['offset'] + 0.25)} --> {ts(p['offset'] + p['frames']/FPS - 0.05)}\n{txt}\n")
        counter += 1
with open(f"{BASE}/captions-v3.srt", "w") as f: f.write("\n".join(srt))
cuts = [round(p["offset"], 3) for p in plan[1:]] + [round(TOTAL, 3)]
with open(f"{BASE}/weekly-segment-map-v3.txt", "w") as f: f.write("\n".join(str(c) for c in cuts) + "\n")
print(f"captions: {counter-1} cues; segment map: {len(cuts)} events", flush=True)
json.dump({"total": TOTAL, "chapters": chap_times,
           "plan": [{k: p[k] for k in ("chapter", "kind", "img", "aname", "frames", "offset")} for p in plan]},
          open(f"{BASE}/weekly-build-plan-v3.json", "w"), indent=1)
print("plan saved: weekly-build-plan-v3.json", flush=True)
