#!/usr/bin/env python3
"""Week 5 video episode: narration (Taglish teacher standard), stills, build + render."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from video_lib import build_episode, render_episode, make_still

PKG = os.path.expanduser("~/workspace/teacher-office-trial/science8-term3-week5")
BASE = os.path.join(PKG, "video"); STILLS = os.path.join(BASE, "stills"); os.makedirs(STILLS, exist_ok=True)
A = os.path.join(PKG, "assets")

def still(name, title, bullets):
    p = os.path.join(STILLS, name + ".png"); make_still(p, title, bullets); return p

IMG = {
 "open": still("open", "Week 5 · Graphs and Circular Motion", ["Interpreting multi-segment v–t graphs", "The corrected formative tables", "Uniform circular motion and centripetal force"]),
 "s1a": os.path.join(A, "vt-segments.png"),
 "s1b": still("s1b", "The sign of acceleration", ["Sign = direction of velocity change", "Speeding up backward → negative a", "Moving Man Exp 4: a = −2 m/s², speeding up"]),
 "s2a": still("s2a", "Session 2 · The corrected formative", ["Printed tables: two different cars (×5 apart)", "Corrected: ONE car, a = 0.5 m/s²", "v = 0, 1, 2, 3, 4, 5 m/s"]),
 "s2b": still("s2b", "Deal or No Deal · corrected keys", ["Item 4: NO DEAL (speeding up can be negative)", "Sketch task replaces the broken MC Q3", "MC Q4 verified: slope = 2 m/s²"]),
 "s3a": os.path.join(A, "ucm-circle.png"),
 "s3b": still("s3b", "Session 3 · Uniform circular motion", ["Constant speed, changing direction", "Period T: time for one revolution", "v = 2πr / T · velocity is tangent"]),
 "s4a": still("s4a", "Session 4 · Centripetal a and F", ["a_c = v² / r toward the center", "F_c = m v² / r", "Rotunda: 47,040 N at 36 km/h · 105,920 N at 54 km/h"]),
 "s4b": still("s4b", "Corrected answers — print was wrong", ["String ball: 3.2 N (not 0.32 N)", "Rider at v = 8 m/s: 133.33 N (not 1,875 N)", "Ferris wheel: 0.66 m/s² · 26.32 N"]),
 "s5a": still("s5a", "Session 5 · Linear vs circular", ["Linear: speed/direction changes along a line", "Circular: direction changes, a toward center", "Centrifugal = perceived, not real"]),
 "pause": still("pause", "Your turn!", ["Pause and think.", "Write your answer in your notebook."]),
 "think": still("think", "Pause and think", ["Talk to your seatmate.", "Use the words of the lesson."]),
}

TEXTS = {
"w_open": "Kumusta ulit, class! Week Five na tayo. Ako si Teacher Reyn. Last week, gumawa tayo ng graphs. This week, babasahin natin sila tulad ng scientists. Tapos, liliko tayo. Literal. Pag-uusapan natin ang motion in a circle. Ang ceiling fan, ang Ferris wheel, at ang jeepney sa rotunda. Ito ang journey natin. Sessions one and two: graph interpretation at ang corrected formative. Session three: uniform circular motion. Session four: centripetal acceleration and force. Session five: comparison at synthesis. Tara, simulan na natin!",
"s1_figure": "Session one. Ito ang figure natin. Isang velocity-time graph na may five points. A, B, C, D, E. Babasahin natin siya segment by segment. Ang AB ay umaakyat mula zero hanggang four, sa two seconds. Ang slope niya ay two meters per second squared. Ang BC ay mas matarik. Mula four hanggang twelve, sa two seconds. Ang slope niya ay four. Ang CD ay flat. Constant velocity, zero ang acceleration. At ang DE ay biglang pababa. Mula twelve hanggang zero, sa isang segundo lang. Ang slope niya ay minus twelve. Apat na segments, apat na kilos.",
"s1_height": "Mag-ingat sa BC, class. Maraming magsasabi ng three. Kasi twelve divided by four ay three. Iyan ang height trap ulit. Ang slope ay change over change. Twelve minus four ay eight. Four minus two ay two. Eight over two ay four. Dalawang points, dalawang changes. At ang area naman sa ilalim ng buong figure ay mga fifty meters. Iyon ang distance na nilakbay ng bagay. Slope at area. Dalawang readings, parehong ginagamit ng scientists.",
"s1_sign": "Ngayon, ang sign ng acceleration. Sa Moving Man experiment four, ang man ay bumibilis paatras. Negative ang direction ng galaw niya. At ang acceleration niya ay minus two meters per second squared. Bumibilis siya, pero negative ang acceleration. Kaya ang rule ay ito. Ang sign ng acceleration ay sumusunod sa direction ng pagbabago ng velocity. Hindi sa salitang speeding up. Bumibilis paabante, positive. Bumibilis paatras, negative. At ang sabi natin ay velocity decreasing, hindi basta slowing down. Kasi ang slowing down ay nagtatago ng direction.",
"s2_wrong": "Session two. May aaminin ako sa inyo, class. Ang printed tables sa activity sheet ay mali. Ang distance table ay nagsasabi ng acceleration na zero point five. Ang velocity table naman ay two point five. Same car daw, same times. Pero magkaiba ng five times. Imposible iyon. Isang kotse, isang acceleration lang. Kaya inayos natin. Ang correction na ito ay approved ng teacher niyo. Ganyan ang scientists. Pag hindi tugma ang data, inaayos, hindi pinapanggap.",
"s2_corrected": "Ito ang corrected tables. Isang kotse na lang. Ang distance: zero, one, four, nine, sixteen, twenty-five meters. Ang velocity: zero, one, two, three, four, five meters per second. Ang acceleration ay zero point five, sa dalawang tables. Ang distance graph ay parabola na paakyat. Ang velocity graph ay tuwid na linya, slope zero point five. At ang area sa ilalim ng velocity line ay twenty-five meters. Tugma sa huling distance. Kita niyo? Ngayon, isang kotse na talaga sila.",
"s2_deal": "Deal or No Deal naman. Ang item four ay nagsasabi: ang acceleration ng bagay na bumibilis ay positive. Ang printed key ay nagsabi ng Deal. Mali iyon. Ang tamang sagot ay No Deal. Kasi ang bagay na bumibilis paatras ay may negative acceleration. Nakita natin iyan sa Moving Man. At ang isang printed multiple choice item ay walang tamang sagot sa choices. Kaya hindi natin siya ginamit. Sa halip, kayo ang mag-sketch. Umaakyat ang linya mula sa origin, tapos flat. Accelerate from rest, then constant velocity. Kayo ang gumuhit, walang huhulaan.",
"s3_ucm": "Session three. Uniform circular motion. Ibig sabihin, gumagalaw ang bagay sa circle, at constant ang speed niya. Pero nagbabago ang direction niya sa bawat sandali. Kaya nagbabago ang velocity. Kaya may acceleration siya. Ang Ferris wheel, ang merry-go-round, ang dulo ng ceiling fan blade. Lahat sila, accelerating kahit steady ang speed. Naalala niyo ang botohan natin tungkol sa fan? Ito na ang sagot. Yes, accelerating siya.",
"s3_period": "May dalawang formula tayo ngayon. Ang period, big letter T, ay ang oras para sa isang buong ikot. At ang speed ay v equals two pi r over T. Ang two pi r ay ang circumference, ang haba ng isang ikot. I-divide sa period, makukuha ang speed. Halimbawa, ang rotunda na may radius seventeen meters. Kung ang isang ikot ay ten point seven seconds, ang speed ay mga ten meters per second. Circumference over period. Iyan lang.",
"s3_tangent": "At saan nakaturo ang velocity? Sa tangent. Ang tangent ay ang linyang dumadampi sa circle sa mismong point na iyon. Sa demo natin, pinaikot natin ang soft object sa string. Pag binitawan, saan siya lumipad? Sa tangent. Hindi palabas. Hindi radial. Tangent. Kasi walang puwersang humihila palabas. Ang humihila sa kanya ay papasok, papunta sa center. Iyon ang string. Pag nawala ang string, diretso siya sa tangent.",
"s3_words": "At ito ang tamang pagkasabi, class. Ang centripetal acceleration ay nakaturo sa center, palagi. Constant ang magnitude niya, ang laki niya. Pero nagbabago ang direction niya sa bawat sandali. Kaya huwag kayong magsabi ng basta acceleration is constant. Sabihin niyo: constant magnitude, changing direction. At ang centrifugal force? Perceived lang iyon. Pakiramdam lang sa loob ng umiikot na frame. Hindi siya tunay na force. Ang tunay ay ang papasok, ang centripetal.",
"s4_formulas": "Session four. Bibilangin na natin. Ang centripetal acceleration ay a c equals v squared over r. At ang centripetal force ay F c equals m v squared over r. Pansinin niyo, squared ang v. Ibig sabihin, pag dumoble ang speed, apat na beses ang force. At bago mag-compute, convert muna. Kilometers per hour, i-divide sa three point six. Tulad ng dati. Walang exception.",
"s4_rotunda": "Ang jeepney natin sa rotunda. Mass eight thousand kilograms. Radius seventeen meters. Sa thirty-six kilometers per hour, iyon ay ten meters per second. Ang a c ay five point eight eight. Ang force ay forty-seven thousand forty newtons. Ngayon, fifty-four kilometers per hour. Fifteen meters per second. Predict muna. Ang speed ay times one point five. Ang force? Ang sagot ay one hundred five thousand nine hundred twenty newtons. Times two point two five. Kasi squared ang speed. Kaunting dagdag sa speed, malaking dagdag sa force. Iyan ang road safety lesson dito.",
"s4_corrected": "Dalawang corrected answers ang dapat niyong tandaan. Ang string ball. Mass zero point one, speed four, radius zero point five. Ang force ay three point two newtons. Ang printed key ay nagsabi ng zero point three two. Mali, kulang ng ten times. Ang rider naman. Mass fifty, speed eight, radius twenty-four. Ang force ay one hundred thirty-three point three three newtons. Ang printed key ay nagsabi ng one thousand eight hundred seventy-five. Mali, kasi ibang velocity ang ginamit. Kaya nagko-compute tayo mismo. Hindi tayo basta nagtitiwala sa key.",
"s5_compare": "Session five. I-compare natin ang dalawang pamilya ng motion. Linear acceleration: nagbabago ang speed o direction sa isang linya. Ang acceleration ay kasama ng linya. Circular motion: constant ang speed, nagbabago ang direction. Ang acceleration ay papunta sa center. Pero pareho silang acceleration. Kasi sa pareho, nagbabago ang velocity. Iyan ang pagkakaisa nila. Definition pa rin ang hari. Velocity change, acceleration.",
"s5_chain": "Buuin natin ang buong chain ng dalawang linggo. Nagsimula tayo sa definition. Acceleration ay rate of change of velocity. Tapos ang formula, a equals delta v over delta t. Tapos ang graphs. Slope, slope, area. At nagtapos tayo sa circle. a c equals v squared over r, papunta sa center. Apat na links, isang kuwento. Next week, energy naman. Kinetic at potential. At babalik ang squared na iyon. Magkikita ulit ang speed squared doon. Very good, class. Ang galing niyo. Balik na sa inyo!",
}

SEGMENTS = [
 ("OPEN","narr",IMG["open"],"w_open"),
 ("CH1","narr",IMG["s1a"],"s1_figure"), ("CH1","narr",IMG["s1a"],"s1_height"),
 ("CH1","narr",IMG["s1b"],"s1_sign"), ("CH1","pause",IMG["pause"],None),
 ("CH2","narr",IMG["s2a"],"s2_wrong"), ("CH2","narr",IMG["s2a"],"s2_corrected"),
 ("CH2","narr",IMG["s2b"],"s2_deal"), ("CH2","pause",IMG["pause"],None),
 ("CH3","narr",IMG["s3b"],"s3_ucm"), ("CH3","narr",IMG["s3b"],"s3_period"),
 ("CH3","narr",IMG["s3a"],"s3_tangent"), ("CH3","narr",IMG["s3b"],"s3_words"),
 ("CH3","pause",IMG["think"],None),
 ("CH4","narr",IMG["s4a"],"s4_formulas"), ("CH4","narr",IMG["s4a"],"s4_rotunda"),
 ("CH4","narr",IMG["s4b"],"s4_corrected"), ("CH4","pause",IMG["pause"],None),
 ("CH5","narr",IMG["s5a"],"s5_compare"), ("CH5","narr",IMG["s5a"],"s5_chain"),
 ("CH5","pause",IMG["think"],None),
]
SILENT = {(c,k,i,a): 300 for (c,k,i,a) in SEGMENTS if k == "pause"}
PAUSES = [("CH1",10.0,"pause.png","Compute segment BC's slope. Why is 3 wrong?"),
          ("CH2",10.0,"pause.png","Sketch: rise from the origin, then flat."),
          ("CH3",10.0,"think.png","Fan tip: accelerating or not? Defend it."),
          ("CH4",10.0,"pause.png","Predict: speed x1.5, force x? Then check."),
          ("CH5",10.0,"think.png","Say the two-week chain from memory.")]

if __name__ == "__main__":
    total, chapters = build_episode(BASE, TEXTS, SEGMENTS, SILENT, PAUSES,
                                    "science8-term3-week5-graphs-circular-episode.mp4")
    print("TOTAL", total, chapters)
    render_episode(BASE, "science8-term3-week5-graphs-circular-episode.mp4")
