#!/usr/bin/env python3
"""Week 4 video episode: narration (Taglish teacher standard), stills, build + render."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from video_lib import build_episode, render_episode, make_still

PKG = os.path.expanduser("~/workspace/teacher-office-trial/science8-term3-week4")
BASE = os.path.join(PKG, "video"); STILLS = os.path.join(BASE, "stills"); os.makedirs(STILLS, exist_ok=True)
A = os.path.join(PKG, "assets")

def still(name, title, bullets):
    p = os.path.join(STILLS, name + ".png"); make_still(p, title, bullets); return p

IMG = {
 "open": still("open", "Week 4 · Acceleration and Motion Graphs", ["Acceleration: how velocity changes", "Computing a = Δv/Δt", "Position–time and velocity–time graphs"]),
 "s1a": still("s1a", "Session 1 · What is acceleration?", ["Acceleration = rate of change of velocity", "Unit: m/s²", "Velocity = speed + direction"]),
 "s1b": still("s1b", "Three ways to accelerate", ["Speed increases", "Velocity decreases (braking)", "Direction changes (turning)"]),
 "s2a": still("s2a", "Session 2 · a = Δv / Δt", ["a = (vf − vi) / t", "Convert first: km/h ÷ 3.6 = m/s", "Frame: Given · Unknown · Formula · Solution · Answer"]),
 "s2b": still("s2b", "Worked examples", ["Jeepney 17 → 23 m/s in 5 s: a = 1.2 m/s²", "LRT from rest: vf = 25 m/s", "Car: t = 5.67 s"]),
 "s3a": still("s3a", "Session 3 · Uniform or not?", ["Uniform: equal Δv in equal times", "Athlete: +1.5 m/s every second", "Skydiver: uniform only at the very start"]),
 "s3b": still("s3b", "Force and mass (words only)", ["Bigger force → bigger acceleration", "Bigger mass → smaller acceleration", "F = ma is NOT computed in this unit"]),
 "s4a": still("s4a", "Session 4 · Position–time graphs", ["Slope = Δd/Δt = velocity", "Horizontal = at rest", "Steepening curve = accelerating"]),
 "s4b": os.path.join(A, "dt-nonorigin.png"),
 "s5a": still("s5a", "Session 5 · Velocity–time graphs", ["Slope = acceleration", "Area under the line = distance", "Flat line = constant velocity"]),
 "s5b": os.path.join(A, "vt-area.png"),
 "pause": still("pause", "Your turn!", ["Pause and think.", "Write your answer in your notebook."]),
 "think": still("think", "Pause and think", ["Talk to your seatmate.", "Use the words of the lesson."]),
}

TEXTS = {
"w_open": "Kumusta, class! Welcome to Week Four. Ako si Teacher Reyn. This week, sasagutin natin ang isang tanong na araw-araw niyong naririnig. Ano ba talaga ang acceleration? At paano natin siya iguguhit sa graph? Ito ang journey natin. Session one: the meaning of acceleration. Session two: computing, gamit ang formula. Session three: uniform or not uniform. Session four: position-time graphs. At session five: velocity-time graphs. Five sessions, one story. Handa na ba kayo? Tara, simulan na natin!",
"s1_obj": "Ito ang goals natin for session one. Sa dulo, kaya niyo nang husgahan ang kahit anong galaw. Accelerating ba siya, o hindi? Dalawang salita lang ang susi dito. Velocity, at change. Tandaan niyo sila, ha.",
"s1_def": "Ano ang acceleration? Ang acceleration ay ang rate of change of velocity. Ibig sabihin, gaano kabilis nagbabago ang velocity. At ano ang velocity? Ang velocity ay speed na may direction. Speed plus direction. Kaya kung magbago ang speed, o magbago ang direction, o pareho, nagbabago ang velocity. At pag nagbago ang velocity, may acceleration. Ang unit niya ay meters per second squared. Isulat niyo iyan, ha.",
"s1_ways": "May three ways para mag-accelerate ang isang bagay. One: bumibilis siya. Tulad ng jeepney na umaalis sa stop. Two: ang velocity niya ay bumababa. Tulad ng tricycle na nagbe-brake. Tandaan, ang sabi natin ay velocity decreasing. Hindi lang basta slowing down. Kasi mahalaga ang direction sa sign. Three: nagbabago ang direction niya. Tulad ng jeepney na lumiliko sa kanto, kahit steady ang speed. Three ways. Lahat sila, change of velocity.",
"s1_truck": "Ito ang famous test natin, class. Isang truck ang lumiliko pa-east, at constant ang speed niya. Ang isang bicycle naman, diretso ang takbo, constant din ang speed. Sino ang accelerating? Ang truck! Kasi nagbago ang direction niya. Ang bicycle, hindi. Walang nagbago sa velocity niya. Kita niyo? Ang direction ay bahagi ng velocity. Pag nagbago iyon, may acceleration.",
"s1_fast": "At ito ang misconception na aayusin natin. Akala ng iba, pag mabilis, accelerating na. Mali iyon. Ang kotse na tumatakbo ng one hundred kilometers per hour sa tuwid na highway, steady lang. Mabilis siya, pero walang nagbabago. So hindi siya accelerating. Ang acceleration ay tungkol sa change, hindi sa laki ng speed. Ulitin natin. Change, hindi laki. Very good!",
"s2_formula": "Session two na tayo. Ngayon, bibilangin na natin ang acceleration. Ang formula ay simple lang. a equals delta v over delta t. Ang delta ay ibig sabihin, change. So delta v ay final velocity minus initial velocity. Tapos i-divide sa time. At may isang rule bago mag-substitute. Ang velocity ay dapat nasa meters per second. Kung kilometers per hour ang ibinigay, i-divide muna sa three point six. Convert first, compute second. Tandaan niyo iyan.",
"s2_jeepney": "Gawin natin ang jeepney example nang dahan-dahan. Ang jeepney ay tumakbo mula seventeen meters per second, papuntang twenty-three meters per second, sa loob ng five seconds. Delta v ay twenty-three minus seventeen. Anim. Tapos anim divided by five. Ang sagot: one point two meters per second squared. Kita niyo ang frame natin? Given, unknown, formula, solution, answer. Ganyan palagi, ha. Para walang maligaw.",
"s2_rearr": "Minsan, hindi acceleration ang hinahanap. Kaya may two rearrangements tayo. Kung final velocity ang unknown, gamitin ang vf equals a t plus vi. Halimbawa, ang LRT. Nagsimula siya sa rest, acceleration one point two five, sa loob ng twenty seconds. Ang final velocity niya ay twenty-five meters per second. Kung time naman ang unknown, gamitin ang t equals delta v over a. Isang kotse, mula eight papuntang twenty-five, acceleration three. Ang time ay five point six seven seconds. Parehong formula, inayos lang.",
"s3_uniform": "Session three. Uniform acceleration. Ibig sabihin, pantay ang pagbabago ng velocity sa pantay na oras. Tingnan niyo ang athlete natin sa Palarong Pambansa. Bawat segundo, dagdag na one point five meters per second. One point five, one point five, one point five. Pantay. Kaya uniform. Ang acceleration niya ay one point five meters per second squared. Pag hindi pantay ang dagdag, non-uniform iyon. Ganoon lang kasimple ang test. Pantay ba ang change, oo o hindi?",
"s3_skydiver": "Pero mag-ingat tayo sa skydiver, class. Sa pinakaunang sandali ng pagtalon, halos free fall siya. Halos uniform ang acceleration. Pero habang bumibilis siya, lumalakas ang air resistance. Ang hangin ay tumutulak pataas. Kaya paliit nang paliit ang acceleration niya. Sa dulo, zero na, at steady na ang bilis niya. Kaya ang skydiver ay uniform lang sa simula. Pagkatapos noon, non-uniform na. Huwag kayong magsabi ng uniform all the way, ha.",
"s3_forcemass": "Ngayon, ang force at mass. Sa salita lang muna tayo. Hindi natin bibilangin ang F equals m a sa unit na ito. Ganito lang. Kung mas malakas ang tulak, mas malaki ang acceleration. Kung mas mabigat ang bagay, sa parehong tulak, mas maliit ang acceleration. Kaya ang punong jeepney ay mas mabagal umalis kaysa sa walang laman. Ang carabao din. Mas mabigat ang karga, mas mabagal ang arangkada. Force up, acceleration up. Mass up, acceleration down. Iyan ang qualitative rule.",
"s4_name": "Session four. Graphs na tayo. Ang una nating graph ay position-time graph. Displacement-time din ang tawag dito. Bakit hindi distance-time? Kasi ang pina-plot natin ay position. Isipin niyo, lumayo kayo tapos bumalik. Ang distance niyo ay lumalaki pa rin. Pero ang graph ay bumababa, kasi bumabalik ang position niyo. Kaya position-time ang tamang pangalan. Ang x-axis ay time, in seconds. Ang y-axis ay position, in meters. Laging may label at unit, ha.",
"s4_slope": "Ano ang binabasa natin sa position-time graph? Ang slope. Ang slope ay delta d over delta t. At iyon ay ang velocity. Mas matarik ang linya, mas mabilis. Kung horizontal ang linya, nakatigil ang bagay. At kung curve na pataas nang pataas ang tarik, accelerating ang bagay. May dalawang tables tayo sa lesson. Ang isa, d equals five t squared, acceleration ten. Ang isa, d equals two t squared, acceleration four. Parehong curve, magkaiba ang tarik.",
"s4_trap": "Ngayon, ang pinakasikat na trap sa graphs. Ang height trap. Maraming students ang nagbabasa ng slope bilang y over x. Mula sa origin, isang point lang. Mali iyon pag hindi dumaan sa origin ang linya. Tingnan niyo si Object P. Nagsimula siya sa ten meters. Sa five seconds, nasa forty meters siya. Kung y over x, forty over five, eight. Mali! Ang slope ay change. Forty minus ten, thirty, over five. Anim meters per second. Slope ay delta y over delta x. Dalawang points, palagi. Tandaan niyo iyan, class. Iyan ang pinakamaraming nahuhuli.",
"s5_readings": "Session five. Ang velocity-time graph naman. Dito, nagbabago ang readings. Ang slope ng v-t graph ay acceleration. At ang area sa ilalim ng linya ay distance travelled. Flat ang linya? Constant velocity, zero ang acceleration. Paakyat ang linya? Uniform acceleration. Pababa? Velocity decreasing. At mag-ingat. Ang parehong hugis ng linya ay magkaiba ang ibig sabihin sa dalawang graphs. Kaya basahin muna ang axes, bago ang hugis. Axes first, ha.",
"s5_plot": "I-plot natin ang activity data natin. Ang velocity ay umaakyat mula zero hanggang fifteen, sa loob ng thirty seconds. Tapos steady na fifteen, twenty seconds. Tapos bumababa hanggang zero, sa eighty seconds. Tatlong segments. Ang slope ng pag-akyat ay plus zero point five. Ang flat ay zero. Ang pababa ay minus zero point five meters per second squared. Rise, hold, fall. Tatlong kilos, isang graph.",
"s5_area": "At ang area? Bilangin natin ang area sa ilalim ng linya. Iyon ang distance. Pag pinagsama natin ang lahat ng piraso, nine hundred meters ang total. Kita niyo ang dalawang readings? Slope para sa acceleration. Area para sa distance. Huwag silang pagpalitin. Pag ang tanong ay gaano kalayo, area. Pag ang tanong ay gaano kabilis magbago ang velocity, slope. Iyan ang huling rule ng week natin.",
"s5_recap": "Balikan natin ang Week Four, class. Ang acceleration ay rate of change of velocity. Binibilang natin siya gamit ang a equals delta v over delta t. Pantay ang change? Uniform. Sa graphs, tatlong readings ang dala natin. d-t slope ay velocity. v-t slope ay acceleration. v-t area ay distance. Next week, babasahin natin ang mas mahahabang graphs, at liliko tayo papunta sa circular motion. Very good, class! Balik na sa inyo!",
}

SEGMENTS = [
 ("OPEN","narr",IMG["open"],"w_open"),
 ("CH1","narr",IMG["s1a"],"s1_obj"), ("CH1","narr",IMG["s1a"],"s1_def"),
 ("CH1","narr",IMG["s1b"],"s1_ways"), ("CH1","narr",IMG["s1b"],"s1_truck"),
 ("CH1","narr",IMG["s1b"],"s1_fast"), ("CH1","pause",IMG["pause"],None),
 ("CH2","narr",IMG["s2a"],"s2_formula"), ("CH2","narr",IMG["s2b"],"s2_jeepney"),
 ("CH2","narr",IMG["s2b"],"s2_rearr"), ("CH2","pause",IMG["pause"],None),
 ("CH3","narr",IMG["s3a"],"s3_uniform"), ("CH3","narr",IMG["s3a"],"s3_skydiver"),
 ("CH3","narr",IMG["s3b"],"s3_forcemass"), ("CH3","pause",IMG["think"],None),
 ("CH4","narr",IMG["s4a"],"s4_name"), ("CH4","narr",IMG["s4a"],"s4_slope"),
 ("CH4","narr",IMG["s4b"],"s4_trap"), ("CH4","pause",IMG["pause"],None),
 ("CH5","narr",IMG["s5a"],"s5_readings"), ("CH5","narr",IMG["s5b"],"s5_plot"),
 ("CH5","narr",IMG["s5b"],"s5_area"), ("CH5","narr",IMG["s5a"],"s5_recap"),
 ("CH5","pause",IMG["think"],None),
]
SILENT = {(c,k,i,a): 300 for (c,k,i,a) in SEGMENTS if k == "pause"}
PAUSES = [("CH1",10.0,"pause.png","Write the three ways velocity can change."),
          ("CH2",10.0,"pause.png","Compute: jeepney 10 to 16 m/s in 3 s. a = ?"),
          ("CH3",10.0,"think.png","Uniform or not? Say the equal-interval test."),
          ("CH4",10.0,"pause.png","Slope of P: (40 - 10) / 5 = ? Say why 8 is wrong."),
          ("CH5",10.0,"think.png","Say the three readings from memory.")]

if __name__ == "__main__":
    total, chapters = build_episode(BASE, TEXTS, SEGMENTS, SILENT, PAUSES,
                                    "science8-term3-week4-acceleration-episode.mp4")
    print("TOTAL", total, chapters)
    render_episode(BASE, "science8-term3-week4-acceleration-episode.mp4")
