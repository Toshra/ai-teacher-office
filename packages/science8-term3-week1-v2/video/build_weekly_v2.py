#!/usr/bin/env python3
"""Lente WEEKLY episode build (2026-11-29, new packaging standard):
ONE episode per week, CHAPTERED BY SESSION — 5 chapters mapped exactly to the
5 sessions of ilaw-plan.md, each ~7-9 min, each ending with QUIZ TIME
(checked quiz.md items + ILAW exit checks) and a ~10s recap card.

Format/motion rules inherited from v4 (gate-proven design):
- STATIC stills + HARD CUTS ONLY. No transforms of any kind.
- Segment lengths are exact multiples of 1/30s; cuts land on segment-map times.
- Narration re-edited so no internal pause exceeds 0.22s; head/tail silence
  0.30/0.12s — the only silences >=0.35s span segment cuts (gate-whitelisted).
- Captions contiguous per narration segment, last cue ends 0.10s before cut.
Outputs: weekly-build-plan.json, audioW/track-weekly.wav,
         captions-weekly.srt, weekly-segment-map.txt, narrationW/*.txt
Rendering is render_weekly.py (segment-wise, restart-resistant)."""
import subprocess, os, re, json, math, wave
from concurrent.futures import ThreadPoolExecutor
import numpy as np

BASE = os.path.expanduser("~/workspace/teacher-office-trial/science8-term3-week1-v2/video")
SC3, SL, A4, AW = f"{BASE}/scenes3", f"{BASE}/slides", f"{BASE}/scenes4", f"{BASE}/scenesW"
AU4, PROC4 = f"{BASE}/audio4", f"{BASE}/audio4/processed"
AUW, PROCW = f"{BASE}/audioW", f"{BASE}/audioW/processed"
NTX = f"{BASE}/narrationW"
for d in (AUW, PROCW, NTX): os.makedirs(d, exist_ok=True)
FPS, SR = 30, 44100
HEAD, TAIL, GAP = 0.30, 0.12, 0.22
SPF = SR // FPS

def dur(path):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries",
        "format=duration", "-of", "csv=p=0", path]).strip())

def run(cmd, **kw):
    subprocess.run(cmd, check=True, capture_output=True, text=True, **kw)

# ================================================================ narration texts
TEXTS = {
# ---- opening
"w_contents": "Welcome back, explorers! I am Teacher Reyn, and this week we answer one big question: where do typhoons come from — and why do they keep visiting the Philippines? Here is our journey. Session one: the typhoon recipe — what a storm needs to form. Session two: how a storm grows — its stages and its parts. Session three: we compare two cases on the map. Session four: the PAR — PAGASA's watch zone. And session five: we plot a typhoon track ourselves. Five sessions, one story. Let's begin!",
# ---- chapter 1
"w1_1": "Session one: model the typhoon recipe. Remember our cold open? Signal Number One over Surigao del Sur. But here is the mystery: the typhoon did not start in Bislig. It was born far away, over the ocean, long before PAGASA announced it. So — where was this storm before the announcement? Was it already a typhoon, far out in the Pacific? By the end of this session, you will know exactly what a typhoon needs to be born: its recipe of five conditions.",
"w1_2": "Ingredient one — the fuel. A typhoon is like an engine, and its fuel is warm ocean water. The sea surface must be twenty-six point five degrees Celsius, or warmer. Here is how the fuel works. Warm water evaporates. The moist air rises, and as it rises it keeps feeding the storm with heat and moisture. Round and round, the storm drinks from the warm sea below it. But cut off the fuel, and the engine dies — that is why typhoons are born over warm tropical seas, and never over cold water. No warm water, no typhoon. Say it with me: no warm water, no typhoon.",
"w1_3": "Ingredient two — a disturbance. This is a cluster of thunderstorms over the ocean — a patch of unsettled weather with a starting swirl. Think of it as the seed of the storm. Without a disturbance, there is nothing to grow: the warm sea can evaporate all day, but no storm organizes itself. Every typhoon you will ever hear about began as a humble disturbance.",
"w1_4": "Ingredient three — moist air. The air above the ocean must be loaded with water vapor. Why? Because as the moist air rises, it cools and forms clouds — and cloud-making releases heat that powers the storm further. If the air were dry, the rising air would dry out and the clouds would fall apart. Moist air keeps the cloud factory running. That is ingredient three.",
"w1_5": "Ingredient four — spin. As air rushes toward the storm's center, the rotation of the Earth turns it — this is the Coriolis effect, and it is what makes the storm spin instead of just blowing straight in. But here is the catch: the Coriolis effect is weak near the equator, and stronger farther away. So a disturbance needs enough distance from the equator to get its spin. Too close to the equator — no spin, no typhoon, even over warm water. Remember that; it solves a quiz question later.",
"w1_6": "Ingredient five — weak wind shear. Wind shear means the winds change speed or direction as you go higher. Strong shear is like a giant hand tipping the young storm over and tearing its top away from its base. But when the shear is weak, the winds stay gentle and even, and the storm can stand tall and keep growing. Ingredient five: weak wind shear.",
"w1_7": "Now let's check the recipe like scientists — this is Card A from your lesson. Match each condition to why it matters. Warm ocean water, twenty-six point five degrees or warmer — why? It is the fuel; evaporation feeds the storm. A pre-existing disturbance — why? It gives the storm a starting swirl, a seed to grow from. Moist air — why? So the rising air keeps making clouds instead of drying out. Distance from the equator — why? So the Coriolis effect can spin the system. And weak wind shear — why? So the young storm is not torn apart. Five conditions, five jobs. Miss one, and the recipe fails.",
"w1_8": "Now apply it to home. Look east from Bislig: the wide Pacific Ocean. Which of our five conditions does that ocean supply for much of the year? Warm water — yes, the tropical Pacific stays warm. Moist air — yes, above that warm sea. Disturbances — yes, clusters of thunderstorms form there again and again. So the ocean east of Mindanao is like a kitchen where the recipe's ingredients are almost always on the shelf. That is why we must understand this recipe — it cooks in our own backyard.",
"w1_q1": "Question one. Which condition must be present for a typhoon to develop over the ocean? A — ocean water colder than twenty degrees Celsius. B — ocean water of about twenty-six point five degrees Celsius or warmer. C — strong vertical wind shear. D — dry air over the ocean. Choose your answer.",
"w1_a1": "The answer is B — warm ocean water, about twenty-six point five degrees or warmer. Warm water is the fuel. Cold water, strong shear, and dry air all prevent a typhoon from developing.",
"w1_q2": "Question two. A weather disturbance forms directly over the equator, where the ocean is very warm. It does not develop into a typhoon. What is the best explanation? A — the water near the equator is too cold. B — the Coriolis effect is too weak near the equator to make the system spin. C — there is no moist air near the equator. D — wind shear is always weak near the equator.",
"w1_a2": "The answer is B. Near the equator, the Coriolis effect is too weak to spin a disturbance into a cyclone — even over warm water. Warmth alone is not enough; the storm needs spin. That is exactly what ingredient four warned us about.",
"w1_q3": "Exit check — question three, no choices this time. From memory, list the five conditions a typhoon needs to form. Write them in your notebook now — one condition per line.",
"w1_a3": "Check your list against the recipe card. One: warm ocean water — twenty-six point five degrees or warmer. Two: a pre-existing disturbance. Three: moist air. Four: enough distance from the equator for Coriolis spin. Five: weak wind shear. All five must be present — that is the recipe.",
"w1_recap": "Today we learned the typhoon recipe: warm water is the fuel, and a disturbance, moist air, Coriolis spin, and weak wind shear complete the five conditions. Back to you, class!",
# ---- chapter 2
"w2_1": "Session two: investigate how a storm grows. First, recall — tell your seatmate the five conditions from the recipe. Got them? Good. Yesterday those conditions came together over warm water. Today we follow what happens next: the baby storm grows through stages, like climbing a ladder — and it develops three parts you must be able to label: the eye, the eyewall, and the rainbands.",
"w2_2": "Let's climb the ladder slowly, with examples. A disturbance starts with weak winds — it is not even counted yet. When the winds reach up to sixty-one kilometers per hour, it becomes a tropical depression. Example: winds of fifty-five? Tropical depression. From sixty-two to eighty-eight, it is a tropical storm. Example: seventy-five — tropical storm. From eighty-nine to one hundred seventeen: a severe tropical storm — stronger, but not yet a typhoon. From one hundred eighteen to one hundred eighty-four: a typhoon. And at one hundred eighty-five or more — a super typhoon, the strongest of all. At every stage, the winds get stronger, and PAGASA measures them in kilometers per hour.",
"w2_3": "Watch one storm grow. First, a disturbance forms over the warm Pacific, east of Mindanao. Then, feeding on warm water, its winds climb — it becomes a tropical depression. Then a tropical storm, spinning faster. Finally, a typhoon. First, then, finally — use those sequence words when you describe it. In your lesson's Card B, a case does exactly this: over three days, a disturbance east of Mindanao strengthens from a low-pressure area all the way to a typhoon — because every condition stayed present. Growth is not magic; it is the recipe, given time over warm water.",
"w2_4": "Check your sequence: disturbance, tropical depression, tropical storm, severe tropical storm, typhoon — and beyond one hundred eighty-five kilometers per hour, a super typhoon. If your order matches, your ladder is correct.",
"w2_5": "Let's look closer at the three parts — because here hides the most common misconception in this lesson. The eye, at the center, is calm: quiet air, sometimes even clear sky. Around the eye stands the eyewall — a ring of the tallest, strongest thunderstorms. The eyewall has the strongest winds and the heaviest rain of the whole storm. And farther out spiral the rainbands — bands of rain that are heavy on the inside and lighter on the outside. So remember this, and write it down: the calm eye is not the dangerous part. The eyewall is.",
"w2_6": "So — quiz your thinking. Which part is most dangerous: the eye, or the eyewall? The eye feels peaceful. But peace is not the danger. The eyewall carries the strongest winds that can tear roofs, and the heaviest rain that floods streets. For a coastal city like Bislig, it is the eyewall's strongest winds and heaviest rain that batter homes and coasts. Never judge a typhoon by its calm center; judge it by the ring around the center.",
"w2_q1": "Question one. Which sequence shows the correct order of development? A — typhoon, tropical storm, tropical depression, disturbance. B — disturbance, tropical depression, tropical storm, typhoon. C — tropical storm, disturbance, typhoon, tropical depression. D — disturbance, typhoon, tropical depression, tropical storm.",
"w2_a1": "The answer is B: disturbance, tropical depression, tropical storm, typhoon. The storm climbs the ladder one step at a time — it never skips a step.",
"w2_q2": "Question two. What is the calm, clear center of a typhoon called? A — eyewall. B — rainband. C — eye. D — landfall.",
"w2_a2": "The answer is C — the eye. The eye is the calm center; the eyewall around it holds the strongest winds. Do not mix them up — that mix-up is the classic mistake.",
"w2_q3": "Question three. A storm's winds blow at one hundred kilometers per hour. What stage is it?",
"w2_recap": "Today we learned how a storm grows — disturbance to super typhoon — and that the eyewall, not the eye, is the most dangerous part. Back to you, class!",
# ---- chapter 3
"w3_1": "Session three: compare cases on the map. First, retrieve the chain — say it aloud with me: warm water… evaporation… rising moist air… then clouds, spin, and a growing storm. Good. Today we ask the big geography question: why the Philippines? By the end, you will give two map-based reasons — and prove them by comparing two disturbances: one that grew, and one that fizzled.",
"w3_2": "Let's slow down on the map. Reason one: the warm pool. East of the Philippines stretches the warm western Pacific — the most active typhoon basin on Earth, where the sea stays at typhoon-fuel temperature for much of the year. Our country sits right beside that warm pool, facing it. Reason two: the latitude band. We lie five to twenty degrees north of the equator. Remember ingredient four — storms need distance from the equator to spin, but they form over warm tropical water. Five to twenty degrees north is exactly the band where both are true: warm enough, and far enough to spin. That is why typhoons are born in our neighborhood — and why their tracks so often cross our islands.",
"w3_3": "Reason three: the feeders. The ITCZ and the monsoons feed storms with moist air and push them our way. Keep this word bank in your notebook for today's matrix work: warm pool, latitude, Coriolis, ITCZ, monsoon. When you argue from the map, use these words — evidence needs the right names. And the result of all three reasons? About twenty cyclones enter our area each year, and eight or nine of them reach land. The Philippines does not just get typhoons; it sits in their pathway.",
"w3_4": "Now, Case B — a disturbance that grew. Read the card with me. East of Mindanao, at twelve degrees north. Sea surface: twenty-nine degrees Celsius. Moist air. Weak upper winds. Over three days, the disturbance strengthens from a low-pressure area into a typhoon. Let's check the recipe, condition by condition. Warm water? Twenty-nine degrees — warmer than twenty-six point five: present. A disturbance? Yes — it is our starting system: present. Moist air? Present. Distance from the equator for spin? Twelve degrees north — far enough: present. Weak wind shear? Weak upper winds: present. Five out of five — and the outcome matches: it grew into a typhoon.",
"w3_5a": "Now Case C — a disturbance that fizzled. Near the equator, at two degrees north. Sea surface: twenty-five degrees Celsius. Strong upper winds. Within a day, the disturbance weakens and disappears. Your job: check the recipe. Which conditions were missing? Discuss with your partner — use the card.",
"w3_5b": "Here is the verdict, from the teacher's key. Card C was missing three conditions. One: warm water — twenty-five degrees is below the twenty-six point five the recipe demands. Two: spin — at two degrees north, it sits too close to the equator, where the Coriolis effect is too weak. Three: weak shear — its upper winds were strong, and strong shear tears a young system apart. Same ocean, same recipe book — different ingredients, different ending. That is how scientists explain storms: condition by condition.",
"w3_6": "So let's build our class explanation of why the Philippines is prone to typhoons — from map evidence, not memory. Point one: we face the warm western Pacific, the warm pool where storms are born. Point two: we lie in the five-to-twenty-degree north band, where storms can spin and travel. Point three: the ITCZ and the monsoons feed storms and push them our way. Three reasons, all visible on the map. When your teacher asks, why the Philippines? — answer with the map, in your words.",
"w3_q1": "Question one. Why is the Philippines visited by many typhoons? A — it is the largest country in Southeast Asia. B — it has the most volcanoes in the Pacific. C — it lies beside the warm western Pacific, within the latitude band where typhoons form and travel. D — it is located exactly on the equator.",
"w3_a1": "The answer is C. Beside the warm western Pacific, inside the latitude band where typhoons form and travel. And watch out for D — exactly on the equator, a storm could not even spin; that is Card C's lesson.",
"w3_q2": "Question two — back to Card C. From memory, name the three conditions that were missing for the disturbance that fizzled.",
"w3_a2": "The three missing conditions: warm water — the sea was only twenty-five degrees. Coriolis spin — it was too close to the equator. And weak shear — the upper winds were strong. Three missing ingredients, one fizzled storm.",
"w3_q3": "Exit check. In your notebook, write two or three sentences: why is the Philippines prone to typhoons? Cite the map — mention the warm Pacific and the latitude band.",
"w3_recap": "Today we learned why the Philippines is prone to typhoons — the warm Pacific beside us, our place in the five-to-twenty-degree band — and we proved it with two cases. Back to you, class!",
# ---- chapter 4
"w4_1": "Session four: test an explanation — the PAR. First, retrieve: tell your partner why a storm weakens over land but strengthens over the Pacific. If you said fuel — warm water — you remembered the recipe. Today we draw the line that decides when the Philippines officially starts watching a storm: the boundary of the PAR, the Philippine Area of Responsibility.",
"w4_2": "Look at the map. The red dashed line is the PAR — the Philippine Area of Responsibility. It is not a wall, and it is not our coastline; it is a watch zone drawn over the ocean. Here is what happens at that line. When a cyclone is still outside, PAGASA is already watching it. The moment it crosses into the PAR, PAGASA gives it a local name and sends out bulletins. Those bulletins tell us where the storm is, how strong it is, and where it is moving. And find the gold star: that is Bislig, near the eastern edge of the PAR. Storms reach us early — so for Bislig, the bulletins matter from the very first day.",
"w4_3": "Now let's make the boundary testable. This is a map grid — latitude going up, longitude going across. The PAR boundary runs along one hundred thirty-five degrees east on our side, and five degrees north at the bottom. To judge any point, ask two questions. Is it west of the one-hundred-thirty-five-degree line — on the Philippines side? And is it north of the five-degree line? If both answers are yes for these edges, the point is inside our watch zone. We judge from the boundary itself — never from how close a point feels to land.",
"w4_4a": "Card D gives us four points to judge. Let's model the first two. P1: thirteen degrees north, one hundred twenty-eight degrees east. West of one thirty-five? Yes. North of five? Yes. Verdict: inside the PAR. P2: eight degrees north, one hundred forty degrees east. North of five — yes. But west of one thirty-five? No — one hundred forty is beyond the eastern boundary. Verdict: outside. Notice: P2 is not far from us on the map, but the boundary — not the distance — decides.",
"w4_4b": "Your turn. P3: eighteen degrees north, one hundred twenty-two degrees east. And P4: three degrees north, one hundred thirty degrees east. Inside or outside — judge each from the boundary.",
"w4_4c": "Here are the verdicts. P3: eighteen north, one hundred twenty-two east — west of the boundary and north of five degrees: inside. P4: three degrees north — that is south of the PAR's southern boundary at five degrees north: outside, even though its longitude looks fine. One edge is enough to put a point outside. That is boundary thinking.",
"w4_5": "Scientists don't just answer — they claim, with evidence. Use this frame: My claim is… The evidence is… It supports my claim because… Watch me use it. My claim is: PAGASA starts issuing bulletins when a cyclone enters the PAR. The evidence is: on our map, the bulletins and the local name begin at the boundary crossing — like P1 inside, P2 outside. It supports my claim because the PAR is PAGASA's area of responsibility: inside the line, watching becomes warning. In class, you will write your own claim with this frame — and your seatmate will check whether your evidence really supports it.",
"w4_q1": "Question one. Which agency monitors tropical cyclones inside the PAR and issues official bulletins? A — PHIVOLCS. B — PAGASA. C — DepEd. D — NDRRMC only.",
"w4_a1": "The answer is B — PAGASA. Storms and weather are PAGASA's job.",
"w4_q2": "Question two — true or false? When a tropical cyclone enters the PAR, PAGASA gives it a local name and begins issuing regular bulletins about it.",
"w4_a2": "True. Entering the PAR is the trigger: the local name and the regular bulletins begin at the boundary.",
"w4_q3": "Exit check. One new point: fifteen degrees north, one hundred thirty-eight degrees east. Inside or outside the PAR? Justify in one sentence — and your sentence must use the boundary.",
"w4_a3": "Outside. One hundred thirty-eight degrees east lies beyond the PAR's eastern boundary at one hundred thirty-five degrees east. The boundary itself is the justification — exactly what the exit check asked for.",
"w4_recap": "Today we learned to test an explanation: the PAR is PAGASA's watch zone — cross the boundary, and the local name and bulletins begin. And we justify from the boundary itself. Back to you, class!",
# ---- chapter 5
"w5_1": "Session five: apply and assess — our first track. Rebuild the whole week chain from memory: conditions… growth… why the Philippines… the PAR. Today we use all four links at once. Our performance task: a practice system east of the Philippines has been recorded in a tracking table — five points over three days. We will plot its path on the map grid, mark where it entered the PAR, and explain what the warm Pacific water did to it along the way.",
"w5_2": "Here is the data — Card E. Point one: Day one, eight in the morning — nine degrees north, one hundred thirty-eight degrees east — a tropical depression. Point two: Day one, eight in the evening — ten north, one hundred thirty-four east — a tropical storm. Point three: Day two, eight AM — eleven north, one hundred thirty-one east — a typhoon. Point four: Day two, eight PM — twelve north, one hundred twenty-eight point five east — still a typhoon. Point five: Day three, eight AM — thirteen north, one hundred twenty-six east — a typhoon. Watch the pattern as we plot: westward, and strengthening.",
"w5_3": "Plot point one: nine degrees north, one hundred thirty-eight degrees east. Mark it on your grid. Now judge it: one hundred thirty-eight is east of our boundary line at one hundred thirty-five — so point one sits outside the PAR. A tropical depression, still outside the watch zone, moving west.",
"w5_4": "Point two: ten degrees north, one hundred thirty-four degrees east — a tropical storm. It has crossed the one-hundred-thirty-five-degree line. So somewhere between point one and point two, our system entered the PAR. That crossing is the moment PAGASA would give it a local name and start the bulletins. Mark the entry on your map — between points one and two.",
"w5_5": "Point three: eleven degrees north, one hundred thirty-one degrees east — now a typhoon. In one day it climbed from depression to typhoon. What did that? The warm Pacific water beneath it — the fuel. Every hour over warm water, the engine drank and grew.",
"w5_6": "Point four: twelve degrees north, one hundred twenty-eight point five degrees east — still a typhoon, holding its strength as it crosses the warm water inside the PAR, moving west toward the Philippine east coast.",
"w5_7": "Point five: thirteen degrees north, one hundred twenty-six degrees east — still a typhoon on Day three. Connect all five points and look at the whole track: born outside the PAR as a depression, entered between points one and two, and strengthened over warm water as it approached. That is the whole week in one line on a map: conditions, growth, proneness, PAR.",
"w5_8": "Card E's final question — the scientist's question. Name one thing you would still want to know before predicting this storm's next move. Think — what is missing from our table?",
"w5_9": "Strong answers, from the teacher's key: Is the ITCZ or the monsoon still feeding it with moist air? Will it weaken when it makes landfall and loses its fuel? Or will the wind shear change and tear at it — or let it grow more? A track is not just where the storm has been; it is what the conditions will do next. That is real forecasting thinking.",
"w5_q1": "Question one. A tropical storm is plotted east of the Philippines, moving west. Two days later, its plotted position crosses the PAR boundary line on the map. What should PAGASA do at that point? A — stop monitoring it, because it is still far from land. B — treat it as having entered the PAR, give it a local name, and issue bulletins. C — wait until it makes landfall before announcing anything. D — hand it over to another country because it crossed a line.",
"w5_a1": "The answer is B. Crossing into the PAR is exactly the trigger for the local name and the bulletins — the same thing we marked between points one and two of our practice track.",
"w5_q2": "Question two. After making landfall in Surigao del Sur, a strong typhoon weakens as it crosses land. Why? A — land pushes the typhoon back to the sea. B — the typhoon is cut off from the warm ocean water that fuels it. C — mountains increase the typhoon's wind speed. D — rain stops falling once a typhoon is over land.",
"w5_a2": "The answer is B. Over land, the storm is cut off from its fuel — the warm ocean water. No fuel, and even a strong typhoon weakens. The recipe explains the ending, too.",
"w5_q3": "Question three — about our practice system. Between which two plotted points did it enter the PAR? And what was its category when it entered?",
"w5_a3": "It entered between point one and point two, crossing the one-hundred-thirty-five-degree line — and when it entered, it was a tropical storm. Inside the PAR, over warm water, it grew into a typhoon.",
"w5_write": "Final challenge — the written one. A classmate says: Bislig is in Mindanao, and Mindanao does not get typhoons, so we don't need to prepare. Evaluate that claim in your notebook — three to five sentences. Use what you know: Bislig faces the Pacific, inside the typhoon pathway. End with one thing families should still do to prepare. Your teacher will read these — argue from evidence.",
"w5_recap": "Today we learned to track: plot the points, connect the path, mark the PAR entry — and explain it all with the week chain. Back to you, class!",
"w5_bye": "And that's our week, explorers! Five conditions birth a typhoon over warm water. It grows through the stages, part by part. The Philippines meets so many because of where we sit on the map. And inside the PAR, PAGASA names it, tracks it, and warns us — and now you can read that track yourselves. Stay curious, and stay safe!",
}

TEXTS.update({
"w_obj": "By the end of the week, you can do four things. One: name what a typhoon needs to form. Two: tell how a typhoon grows, step by step. Three: explain why the Philippines gets many typhoons. And four: find the PAR on a map, and plot a storm's path. Keep those four goals in sight — every session builds one of them.",
"w1_obj": "By the end of this session, you can do two things: name the formation conditions a typhoon needs, and explain why warm ocean water — about twenty-six point five degrees Celsius or warmer — is its fuel. Two goals. Let's hunt them down, one ingredient at a time.",
"w1_write": "Get your notebooks ready — write this. Line one: A typhoon's fuel is warm ocean water — twenty-six point five degrees Celsius or warmer. Line two: Also needed — a disturbance, moist air, Coriolis spin, and weak wind shear. Those two lines are the whole recipe in ink. Everything else in this session explains them. Write them exactly; your exit check will ask for them from memory.",
"w1_drill": "Quick-fire recipe check — four scenarios, and you decide each one. Scenario one: the sea surface is thirty degrees. Warm enough? Yes — above twenty-six point five, the fuel is rich. Scenario two: the sea is twenty-four degrees. Warm enough? No — below the recipe's number; the fuel is too weak. Scenario three: a disturbance sits at three degrees north, almost on the equator. Spin problem? Yes — too close to the equator for the Coriolis effect to spin it. Scenario four: the upper winds are strong and changing direction. Problem? Yes — strong shear can tip the young storm over and tear it apart. Four scenarios, four verdicts — and every verdict came straight from the recipe. That is how you use a conditions list: as a checklist, not a song.",
"w1_9": "One misconception to fix before the quiz. Some people think a typhoon only starts when it reaches land — at landfall. Wrong. Watch the birth sequence once more: warm water evaporates; the moist air rises and cools; clouds form and release heat; air rushes in and starts to spin; the eye forms at the center. Every step happens over the ocean, days before landfall. Landfall is near the end of a typhoon's story — its birth is out at sea. That is why PAGASA watches the whole ocean, not just the coastline — and why our recipe starts with the sea.",
"w2_obj": "By the end of this session, you can do two things: sequence the stages — disturbance, tropical depression, tropical storm, typhoon — and label the eye, the eyewall, and the rainbands on a diagram. Growth and parts. Let's climb.",
"w2_drill_q": "Quick-fire classification round. I will read five wind speeds. For each one, write the stage in your notebook — use the ladder's ranges, not your gut. Ready? Winds of forty-five kilometers per hour. Winds of eighty. Winds of one hundred ten. Winds of one hundred fifty. And winds of two hundred. Five speeds, five stages. When the pause ends, we check them together.",
"w2_drill_a": "Here are the verdicts — check your notebook. Forty-five: that is up to sixty-one, so — tropical depression. Eighty: inside sixty-two to eighty-eight — tropical storm. One hundred ten: inside eighty-nine to one hundred seventeen — severe tropical storm. One hundred fifty: inside one hundred eighteen to one hundred eighty-four — typhoon. And two hundred: beyond one hundred eighty-five — super typhoon. Notice the method: never guess from how big the number feels. Check which range it falls inside. The range decides the stage — every time.",
"w2_deep": "What actually changes as a storm climbs the ladder? The headline is wind: stronger winds at every stage, measured by PAGASA in kilometers per hour. But underneath, the engine never changes. The storm keeps feeding on warm ocean water, and the cycle — evaporation, rising moist air, clouds, spin — repeats and repeats. That is how a storm can climb several stages in a single day over the warm Pacific. Remember Card B: three days from a low-pressure area to a typhoon, because the fuel never ran out. And this is why the ladder matters beyond the classroom: the wind signals PAGASA raises over places like Surigao del Sur follow the storm's strength. Stronger stage, stronger warning.",
"w2_label": "Now the parts — point with me, on the diagram. Put your finger on the eye — the small, calm circle at the very center. Now slide outward to the thick ring around it — that is the eyewall. Now move farther out, to the spiral arms — the rainbands. Eye, eyewall, rainbands: center, ring, arms. In class, you will label a blank diagram from memory — no labels given. If your finger found all three just now, you are most of the way there.",
"w2_write": "Write this — the parts line from your lesson, exactly: Eye equals calm center. Eyewall equals strongest winds. Rainbands equals bands of rain. Three parts, three descriptions, one line. Memorize it — this single line answers more quiz questions than anything else in today's session.",
"w3_obj": "By the end of this session, you can do two things: explain two map-based reasons the Philippines is prone to typhoons, and compare a disturbance that developed with one that did not, using the formation conditions. Reasons, and proof. Let's go to the map.",
"w3_matrix": "In class, you will organize this comparison in a matrix — let me show you its shape. The rows of the table are the five formation conditions. The columns are Card B and Card C. In every cell, you write present or missing, plus the evidence from the card. Card B's column fills up: present, present, present, present, present. Card C's column reads very differently: warm water — missing; disturbance — present; moist air — the card does not promise it; spin — missing; weak shear — missing. A matrix forces a fair fight: same questions, both cases, evidence in every cell. That is the tool you will use to prove today's explanation.",
"w3_extra": "Let's use the year's numbers like scientists. About twenty cyclones enter our area each year, and eight or nine of them reach land. So more than half of the systems in our watch zone never make landfall here — they stay over the ocean, or pass through the area without reaching our shores. But do not relax: eight or nine landfalls in a single year means preparation is not a once-in-a-decade event for the Philippines. It is a yearly routine — and for Bislig, facing the Pacific at the edge of the watch zone, it is a routine that matters most.",
"w3_think_q": "Pause and think — a harder question, in two parts. Our three reasons do two different jobs. Which reasons explain why storms are BORN near the Philippines? And which reasons explain why storms TRAVEL toward us? Sort the three reasons with your partner — warm pool, latitude band, ITCZ and monsoons.",
"w3_think_a": "Here is one clean way to sort them. Birth: the warm pool supplies the fuel, and the latitude band supplies the spin — storms are born beside us because the recipe is complete there. Travel: the ITCZ and the monsoons feed systems with moist air and push them our way — that is the delivery service. Born near us, delivered to us. Two jobs, three reasons. If your sorting matches, your map thinking is working.",
"w3_write": "Write this — today's one-line summary, from your lesson: The Philippines sits beside the warm Pacific, in the typhoon belt. Copy it exactly. Your exit check will ask you to explain that line in your own sentences, citing the map.",
"w4_obj": "By the end of this session, you can do three things: locate the PAR boundary on a map; judge given points inside or outside it; and support a claim about when PAGASA begins issuing bulletins. A line, a judgment, and an argument. Let's draw the line.",
"w4_deep": "And remember why the eastern edge matters to us, here in Bislig. We sit near that edge. A storm crossing the line at one hundred thirty-five degrees east is already in our neighborhood of ocean — still over water, still days away, but inside our watch zone. That is why our bulletins can begin early, and why next session's practice track will enter the PAR so soon after it forms. For most of the country, the PAR is a map idea. For Bislig, it is the front gate.",
"w4_drill_q": "More boundary practice — three new points: P5, P6, and P7. Judge each one: inside, or outside? P5: ten degrees north, one hundred thirty degrees east. P6: twenty degrees north, one hundred thirty-eight degrees east. P7: six degrees north, one hundred twenty degrees east. For every point, ask the two questions: west of the one-hundred-thirty-five line? North of the five-degree line? Write your three verdicts before the answers.",
"w4_drill_a": "The verdicts — check your three. P5: ten north, one hundred thirty east. West of the line — yes. North of five — yes. Inside. P6: twenty north, one hundred thirty-eight east. North of five — easily. But one hundred thirty-eight lies beyond the eastern boundary — outside. Being far north does not save it; one failed question is enough. P7: six north, one hundred twenty east. North of five — just barely, and barely is enough. West of the line — yes. Inside. Two questions, every time — and the boundary, not the map's look, decides.",
"w4_write": "Write this — today's key line, from your lesson: Inside the PAR, PAGASA names the storm and issues bulletins. One line, and the whole session hangs on it: the line on the map switches the warnings on.",
"w4_claim_q": "Now you try the claim frame — with P2 from Card D. Your claim is given: A point at eight degrees north, one hundred forty degrees east is outside the PAR. Complete the frame aloud with your partner. The evidence is… — find the boundary fact. It supports my claim because… — say why the boundary, and not the distance, decides. Full sentences, all three parts.",
"w4_claim_a": "Here is a model answer — compare it with yours. My claim is: P2 is outside the PAR. The evidence is: P2 sits at one hundred forty degrees east, and the PAR's eastern boundary is one hundred thirty-five degrees east. It supports my claim because a point beyond the boundary lies outside PAGASA's watch zone, no matter how close it looks to our islands on the map. Claim, evidence, reason — three parts, and the argument stands on its own. That is exactly the skill your exit check measures.",
"w5_obj": "By the end of this session, you can do three things: plot a short typhoon track from coordinate data; state when the system entered the PAR; and explain the track using the whole formation-to-PAR sequence. Plotting, judging, explaining — the full week in one task.",
"w5_recall": "Quick recall before we plot — four questions, answer in your head. What is a typhoon's fuel? … Warm water. Which stage comes after tropical storm? … Severe tropical storm. Which part is the most dangerous? … The eyewall. And where does PAGASA's watch begin? … At the PAR boundary. Four answers, from four sessions. Today, we spend them all on one task.",
"w5_check": "Checkpoint — pens down for a moment. Your entry mark should sit between point one and point two, right on the boundary line at one hundred thirty-five degrees east. If your mark landed somewhere else, re-check the two points: point one is at one hundred thirty-eight degrees east — outside the zone. Point two is at one hundred thirty-four — inside. The crossing happened between them; it cannot be anywhere else. Fix your mark now, before we plot the rest.",
"w5_score": "Before the final questions — how will your teacher score this task? Five points, and here is exactly where they live. One point for accurate plotting: the five points in their right places. One point for the correct PAR-entry point: between points one and two. One point for citing a formation condition in your explanation. One point for the warm-water fuel explanation — what the Pacific did to this storm as it traveled. And one point for naming a limit, or one more thing you would still want to know. Five points, no mysteries. A complete answer plans for all five from the start.",
"w5_bridge": "One bridge to next week. Today's track had five points and three days. Next week, the tracking goes deeper: the full map-tracing performance task — longer tracks, more points, the same boundary thinking and the same recipe, put to harder work. Everything you practiced today is the foundation it stands on.",
})

# ================================================================ segment plan
R1, R2, R4, R5, R6, R7 = (f"{SC3}/scene-r{i}-{n}.png" for i, n in
    [(1, "studio"), (2, "ocean"), (4, "trivia"), (5, "quiz"), (6, "thumbsup"), (7, "explorer")])
SCB, SCD, SCJ = f"{SC3}/scene-b.png", f"{SC3}/scene-d.png", f"{SC3}/scene-j.png"
THINK, SURP, WAVE = f"{A4}/thinking.png", f"{A4}/surprised.png", f"{A4}/waving.png"
QUIZCARD, TRIVIACARD, TITLE = f"{A4}/chapter-quiz.png", f"{A4}/chapter-trivia.png", f"{A4}/title.png"
STAGES = f"{A4}/stages-fixed.png"
S08, S10 = f"{SL}/slide-08.png", f"{SL}/slide-10.png"
V4 = "v4"; NEW = "new"
# (chapter, kind, image, narration)  narration = None | (V4, name) | (NEW, name)
# kind "narr" = narration segment; "card" = fixed silent; "pause" = fixed silent w/ caption
SEGMENTS = [
 # opening
 ("OPEN", "narr", SCB, (V4, "n01_cold")),
 ("OPEN", "card", TITLE, 2.6),
 ("OPEN", "narr", f"{AW}/contents.png", (NEW, "w_contents")),
 ("OPEN", "narr", f"{AW}/contents.png", (NEW, "w_obj")),
 # chapter 1 — Session 1: Model the Typhoon Recipe
 ("CH1", "card", f"{AW}/session-1.png", 3.5),
 ("CH1", "narr", R1, (NEW, "w1_obj")),
 ("CH1", "narr", R1, (NEW, "w1_1")),
 ("CH1", "narr", SURP, (V4, "n03_def")),
 ("CH1", "narr", R2, (NEW, "w1_2")),
 ("CH1", "narr", f"{A4}/cond-disturbance.png", (NEW, "w1_3")),
 ("CH1", "narr", f"{A4}/cond-moist.png", (NEW, "w1_4")),
 ("CH1", "narr", f"{A4}/cond-coriolis.png", (NEW, "w1_5")),
 ("CH1", "narr", f"{A4}/cond-shear.png", (NEW, "w1_6")),
 ("CH1", "narr", SCD, (V4, "n09_formation")),
 ("CH1", "narr", f"{AW}/recipe-card.png", (NEW, "w1_7")),
 ("CH1", "narr", f"{AW}/recipe-card.png", (NEW, "w1_write")),
 ("CH1", "pause", f"{AW}/recipe-card.png", 12.0),
 ("CH1", "narr", SCJ, (NEW, "w1_8")),
 ("CH1", "narr", SCD, (NEW, "w1_drill")),
 ("CH1", "narr", R1, (NEW, "w1_9")),
 ("CH1", "pause", THINK, 12.0),
 ("CH1", "card", QUIZCARD, 1.5),
 ("CH1", "narr", R5, (NEW, "w1_q1")),
 ("CH1", "pause", THINK, 5.0),
 ("CH1", "narr", R6, (NEW, "w1_a1")),
 ("CH1", "narr", R5, (NEW, "w1_q2")),
 ("CH1", "pause", THINK, 5.0),
 ("CH1", "narr", R6, (NEW, "w1_a2")),
 ("CH1", "narr", R5, (NEW, "w1_q3")),
 ("CH1", "pause", f"{AW}/recipe-card.png", 15.0),
 ("CH1", "narr", f"{AW}/recipe-card.png", (NEW, "w1_a3")),
 ("CH1", "narr", f"{AW}/recap-1.png", (NEW, "w1_recap")),
 # chapter 2 — Session 2: Investigate How a Storm Grows
 ("CH2", "card", f"{AW}/session-2.png", 3.5),
 ("CH2", "narr", R1, (NEW, "w2_obj")),
 ("CH2", "narr", R1, (NEW, "w2_1")),
 ("CH2", "narr", STAGES, (V4, "n10_stages")),
 ("CH2", "narr", STAGES, (NEW, "w2_2")),
 ("CH2", "narr", SCD, (NEW, "w2_3")),
 ("CH2", "narr", STAGES, (NEW, "w2_drill_q")),
 ("CH2", "pause", STAGES, 16.0),
 ("CH2", "narr", STAGES, (NEW, "w2_drill_a")),
 ("CH2", "narr", STAGES, (NEW, "w2_deep")),
 ("CH2", "pause", STAGES, 15.0),
 ("CH2", "narr", R6, (NEW, "w2_4")),
 ("CH2", "narr", S08, (V4, "n11_parts")),
 ("CH2", "narr", S08, (NEW, "w2_5")),
 ("CH2", "narr", S08, (NEW, "w2_label")),
 ("CH2", "pause", S08, 10.0),
 ("CH2", "narr", S08, (NEW, "w2_write")),
 ("CH2", "pause", S08, 12.0),
 ("CH2", "narr", SCJ, (NEW, "w2_6")),
 ("CH2", "card", TRIVIACARD, 1.5),
 ("CH2", "narr", R4, (V4, "n14_trivia1")),
 ("CH2", "card", QUIZCARD, 1.5),
 ("CH2", "narr", R5, (NEW, "w2_q1")),
 ("CH2", "pause", THINK, 5.0),
 ("CH2", "narr", R6, (NEW, "w2_a1")),
 ("CH2", "narr", R5, (NEW, "w2_q2")),
 ("CH2", "pause", THINK, 5.0),
 ("CH2", "narr", S08, (NEW, "w2_a2")),
 ("CH2", "narr", R5, (NEW, "w2_q3")),
 ("CH2", "pause", THINK, 5.0),
 ("CH2", "narr", STAGES, (V4, "n19_a2")),
 ("CH2", "narr", f"{AW}/recap-2.png", (NEW, "w2_recap")),
 # chapter 3 — Session 3: Compare Cases on the Map
 ("CH3", "card", f"{AW}/session-3.png", 3.5),
 ("CH3", "narr", R1, (NEW, "w3_obj")),
 ("CH3", "narr", R1, (NEW, "w3_1")),
 ("CH3", "narr", R7, (V4, "n12_why")),
 ("CH3", "narr", R7, (NEW, "w3_2")),
 ("CH3", "narr", R7, (NEW, "w3_3")),
 ("CH3", "narr", f"{AW}/case-b.png", (NEW, "w3_4")),
 ("CH3", "narr", f"{AW}/case-c.png", (NEW, "w3_5a")),
 ("CH3", "pause", f"{AW}/case-c.png", 12.0),
 ("CH3", "narr", f"{AW}/case-c.png", (NEW, "w3_5b")),
 ("CH3", "narr", f"{AW}/case-b.png", (NEW, "w3_matrix")),
 ("CH3", "narr", SCJ, (NEW, "w3_6")),
 ("CH3", "narr", R7, (NEW, "w3_extra")),
 ("CH3", "narr", SCJ, (NEW, "w3_think_q")),
 ("CH3", "pause", SCJ, 15.0),
 ("CH3", "narr", SCJ, (NEW, "w3_think_a")),
 ("CH3", "narr", R7, (NEW, "w3_write")),
 ("CH3", "pause", R7, 10.0),
 ("CH3", "card", QUIZCARD, 1.5),
 ("CH3", "narr", R5, (NEW, "w3_q1")),
 ("CH3", "pause", THINK, 5.0),
 ("CH3", "narr", R6, (NEW, "w3_a1")),
 ("CH3", "narr", R5, (NEW, "w3_q2")),
 ("CH3", "pause", THINK, 5.0),
 ("CH3", "narr", f"{AW}/case-c.png", (NEW, "w3_a2")),
 ("CH3", "narr", R5, (NEW, "w3_q3")),
 ("CH3", "pause", R7, 20.0),
 ("CH3", "narr", f"{AW}/recap-3.png", (NEW, "w3_recap")),
 # chapter 4 — Session 4: Test an Explanation: The PAR
 ("CH4", "card", f"{AW}/session-4.png", 3.5),
 ("CH4", "narr", R1, (NEW, "w4_obj")),
 ("CH4", "narr", R1, (NEW, "w4_1")),
 ("CH4", "narr", S10, (V4, "n13_par")),
 ("CH4", "narr", S10, (NEW, "w4_2")),
 ("CH4", "narr", S10, (NEW, "w4_deep")),
 ("CH4", "narr", THINK, (V4, "n15_trivia2")),
 ("CH4", "narr", f"{AW}/par-grid.png", (NEW, "w4_3")),
 ("CH4", "narr", f"{AW}/par-points.png", (NEW, "w4_4a")),
 ("CH4", "narr", f"{AW}/par-points.png", (NEW, "w4_4b")),
 ("CH4", "pause", f"{AW}/par-points.png", 5.0),
 ("CH4", "narr", f"{AW}/par-points.png", (NEW, "w4_4c")),
 ("CH4", "narr", f"{AW}/par-grid.png", (NEW, "w4_drill_q")),
 ("CH4", "pause", f"{AW}/par-grid.png", 10.0),
 ("CH4", "narr", f"{AW}/par-grid.png", (NEW, "w4_drill_a")),
 ("CH4", "narr", R1, (NEW, "w4_5")),
 ("CH4", "narr", S10, (NEW, "w4_write")),
 ("CH4", "pause", S10, 10.0),
 ("CH4", "narr", R1, (NEW, "w4_claim_q")),
 ("CH4", "pause", THINK, 15.0),
 ("CH4", "narr", R1, (NEW, "w4_claim_a")),
 ("CH4", "card", QUIZCARD, 1.5),
 ("CH4", "narr", R5, (NEW, "w4_q1")),
 ("CH4", "pause", THINK, 5.0),
 ("CH4", "narr", R6, (NEW, "w4_a1")),
 ("CH4", "narr", R5, (NEW, "w4_q2")),
 ("CH4", "pause", THINK, 5.0),
 ("CH4", "narr", R6, (NEW, "w4_a2")),
 ("CH4", "narr", R5, (NEW, "w4_q3")),
 ("CH4", "pause", f"{AW}/par-grid.png", 15.0),
 ("CH4", "narr", f"{AW}/par-grid.png", (NEW, "w4_a3")),
 ("CH4", "narr", f"{AW}/recap-4.png", (NEW, "w4_recap")),
 # chapter 5 — Session 5: Apply and Assess: First Track
 ("CH5", "card", f"{AW}/session-5.png", 3.5),
 ("CH5", "narr", f"{AW}/chain-card.png", (NEW, "w5_obj")),
 ("CH5", "narr", f"{AW}/chain-card.png", (NEW, "w5_recall")),
 ("CH5", "narr", f"{AW}/chain-card.png", (NEW, "w5_1")),
 ("CH5", "narr", f"{AW}/track-table.png", (NEW, "w5_2")),
 ("CH5", "narr", f"{AW}/track-1.png", (NEW, "w5_3")),
 ("CH5", "narr", f"{AW}/track-2.png", (NEW, "w5_4")),
 ("CH5", "narr", f"{AW}/track-2.png", (NEW, "w5_check")),
 ("CH5", "narr", f"{AW}/track-3.png", (NEW, "w5_5")),
 ("CH5", "narr", f"{AW}/track-4.png", (NEW, "w5_6")),
 ("CH5", "narr", f"{AW}/track-5.png", (NEW, "w5_7")),
 ("CH5", "narr", R5, (NEW, "w5_8")),
 ("CH5", "pause", f"{AW}/track-final.png", 12.0),
 ("CH5", "narr", f"{AW}/track-final.png", (NEW, "w5_9")),
 ("CH5", "narr", f"{AW}/track-final.png", (NEW, "w5_score")),
 ("CH5", "card", QUIZCARD, 1.5),
 ("CH5", "narr", R5, (NEW, "w5_q1")),
 ("CH5", "pause", THINK, 5.0),
 ("CH5", "narr", R6, (NEW, "w5_a1")),
 ("CH5", "narr", R5, (NEW, "w5_q2")),
 ("CH5", "pause", THINK, 5.0),
 ("CH5", "narr", R6, (NEW, "w5_a2")),
 ("CH5", "narr", R5, (NEW, "w5_q3")),
 ("CH5", "pause", THINK, 5.0),
 ("CH5", "narr", f"{AW}/track-final.png", (NEW, "w5_a3")),
 ("CH5", "narr", R5, (NEW, "w5_write")),
 ("CH5", "pause", THINK, 25.0),
 ("CH5", "narr", f"{AW}/recap-5.png", (NEW, "w5_recap")),
 ("CH5", "narr", WAVE, (NEW, "w5_bridge")),
 ("CH5", "narr", WAVE, (NEW, "w5_bye")),
 ("CH5", "card", f"{AW}/outro-week.png", 3.5),
]
PAUSE_CAPTIONS = {  # by segment index in SEGMENTS (filled after plan is known)
}
# pause captions keyed by (chapter, seconds, image-basename) -> text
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

# ================================================================ TTS (new narration)
for name, text in TEXTS.items():
    with open(f"{NTX}/{name}.txt", "w") as f: f.write(text + "\n")

def tts_one(name):
    out = f"{AUW}/{name}.mp3"
    if os.path.exists(out): return
    run(["/opt/hatch/bin/tts", "--text", TEXTS[name], "--voice", "avocado_v2:MAI_03",
         "--speed", "108", "--output", out])

new_names = [n for (c, k, i, n_) in SEGMENTS if k == "narr" and n_ and n_[0] == NEW
             for n in [n_[1]]]
with ThreadPoolExecutor(max_workers=4) as ex:
    list(ex.map(tts_one, sorted(set(new_names))))
print(f"TTS done: {len(set(new_names))} new clips", flush=True)

# ================================================================ narration processing
def silences(path, dmin=0.15):
    r = subprocess.run(["ffmpeg", "-i", path, "-af", f"silencedetect=noise=-50dB:d={dmin}",
                        "-f", "null", "/dev/null"], capture_output=True, text=True)
    starts = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", r.stderr)]
    ends = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", r.stderr)]
    return list(zip(starts, ends[:len(starts)]))

def process_narration(src_mp3, out_wav):
    """Rebuild one TTS clip: speech islands joined by 0.22s silence (v4 method)."""
    if os.path.exists(out_wav): return out_wav
    tmp = out_wav.replace(".wav", "-raw.wav")
    run(["ffmpeg", "-y", "-v", "error", "-i", src_mp3, "-ac", "1", "-ar", str(SR),
         "-c:a", "pcm_s16le", tmp])
    with wave.open(tmp, "rb") as wf:
        pcm = np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16)
    total = len(pcm) / SR
    sils = silences(src_mp3)
    islands, prev = [], 0.0
    for s, e in sils:
        if s > prev: islands.append((prev, s))
        prev = max(prev, e)
    if prev < total: islands.append((prev, total))
    islands = [(a, b) for a, b in islands if b - a > 0.05]
    if not islands: raise RuntimeError(f"no speech found in {src_mp3}")
    gap = np.zeros(int(GAP * SR), dtype=np.int16)
    parts = []
    for i, (a, b) in enumerate(islands):
        parts.append(pcm[int(a * SR):int(b * SR)])
        if i < len(islands) - 1: parts.append(gap)
    joined = np.concatenate(parts)
    with wave.open(out_wav, "wb") as wf:
        wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(SR)
        wf.writeframes(joined.tobytes())
    os.remove(tmp)
    bad = [(s, e) for s, e in silences(out_wav, dmin=0.30)
           if s > 0.05 and e < dur(out_wav) - 0.05]
    if bad: raise RuntimeError(f"{src_mp3}: internal silences remain {bad}")
    return out_wav

V4_TEXT = {}
for fn in sorted(os.listdir(f"{BASE}/narration4")):
    with open(f"{BASE}/narration4/{fn}") as f:
        V4_TEXT[fn[:-4]] = f.read().strip()

speech_pcm, speech_dur, narr_text = {}, {}, {}
for chap, kind, img, narr in SEGMENTS:
    if kind != "narr": continue
    src, name = narr
    if src == V4:
        w = f"{PROC4}/{name}.wav"; narr_text[name] = V4_TEXT[name]
    else:
        w = process_narration(f"{AUW}/{name}.mp3", f"{PROCW}/{name}.wav")
        narr_text[name] = TEXTS[name]
    with wave.open(w, "rb") as wf:
        assert wf.getframerate() == SR and wf.getnchannels() == 1
        speech_pcm[name] = np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16)
    speech_dur[name] = len(speech_pcm[name]) / SR
print("speech durations ready", flush=True)

# ================================================================ plan
plan, offset_f = [], 0
for chap, kind, img, narr in SEGMENTS:
    if kind == "narr":
        frames = math.ceil((HEAD + speech_dur[narr[1]] + TAIL) * FPS)
        plan.append({"chapter": chap, "kind": kind, "img": img, "aname": narr[1],
                     "frames": frames, "offset": offset_f / FPS})
    else:
        frames = round(narr * FPS)
        plan.append({"chapter": chap, "kind": kind, "img": img, "aname": None,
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
wav_path = f"{AUW}/track-weekly.wav"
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
            merged[-1] = wrap2(merged[-1].replace("\n", " ") + " " + flat)[0]
        else: merged.append(c)
    return merged

pause_lookup = {(c, s, b): t for c, s, b, t in PAUSE_TEXT}
srt, counter = [], 1
for p in plan:
    if p["kind"] == "narr":
        text = narr_text[p["aname"]]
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
with open(f"{BASE}/captions-weekly.srt", "w") as f: f.write("\n".join(srt))
cuts = [round(p["offset"], 3) for p in plan[1:]] + [round(TOTAL, 3)]
with open(f"{BASE}/weekly-segment-map.txt", "w") as f: f.write("\n".join(str(c) for c in cuts) + "\n")
print(f"captions: {counter-1} cues; segment map: {len(cuts)} events", flush=True)
json.dump({"total": TOTAL, "chapters": chap_times,
           "plan": [{k: p[k] for k in ("chapter", "kind", "img", "aname", "frames", "offset")} for p in plan]},
          open(f"{BASE}/weekly-build-plan.json", "w"), indent=1)
print("plan saved: weekly-build-plan.json", flush=True)
