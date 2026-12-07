#!/usr/bin/env python3
"""Week 4 episode EXTENSION (Lente remediation): adds genuine teaching
segments to every chapter (worked examples step by step, guided graph
construction, check questions with think-pauses, recaps, exit beats) so each
chapter reaches the office convention of ~7-9 minutes. Original segments,
order and verified audio are reused unchanged (cached in video_lib)."""
import os, sys, json, wave
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from video_lib import build_episode, render_episode, make_still, decode_f32
import week4_video as W

PKG = W.PKG; BASE = W.BASE; STILLS = W.STILLS; A = W.A

def still(name, title, bullets):
    p = os.path.join(STILLS, name + ".png"); make_still(p, title, bullets); return p

X = {
 "c1work": still("sx1work", "Session 1 · Judge it: A or NA?", ["Pulling away: A - speed changing", "Cruising steady: NA - nothing changes", "Braking: A - velocity decreasing", "Turning at steady speed: A - direction changes"]),
 "c1check": still("sx1check", "Session 1 · Check question", ["A bus turns at steady speed. A or NA?", "A train cruises straight and steady. A or NA?", "Answer with the velocity-change reason"]),
 "c2work": still("sx2work", "Session 2 · Worked examples, step by step", ["LRT: vf = at + vi = 25 m/s", "Car: t = dv / a = 5.67 s", "Convert first: 36 km/h = 10 m/s"]),
 "c2check": still("sx2check", "Session 2 · Check question", ["Tricycle: 4 to 16 m/s in 4 s. a = ?", "Use the frame: Given, Unknown, Formula, Solution, Answer"]),
 "c3work": still("sx3work", "Session 3 · Carabao Race answers", ["Race 1: a = 1.25 m/s squared", "Race 2: a = -1.6 (velocity decreasing)", "Race 3: t = 3 s - Race 4: vf = 9 m/s"]),
 "c3check": still("sx3check", "Session 3 · Check question", ["Changes: +2, +3, +5 m/s each second. Uniform?", "Same push, double mass. Bigger or smaller a?"]),
 "c4work": still("sx4work", "Session 4 · Build d = 5t squared", ["t: 0, 1, 2, 3, 4, 5 s", "d: 0, 5, 20, 45, 80, 125 m", "Interval slopes: 5, 15, 25, 35, 45 m/s - growing!"]),
 "c4build": still("sx4build", "Session 4 · Build d = 2t squared", ["t: 0, 1, 2, 3, 4, 5 s", "d: 0, 2, 8, 18, 32, 50 m", "Gentler curve - smaller acceleration, a = 4"]),
 "c4check": still("sx4check", "Session 4 · Check question", ["Line starts at 10 m, reaches 40 m at 5 s", "Slope = ? And why is 8 wrong?"]),
 "c5work": still("sx5work", "Session 5 · Read the activity graph", ["Rise slope: 15 / 30 = +0.5", "Flat slope: 0 / 20 = 0", "Fall slope: -15 / 30 = -0.5 m/s squared"]),
 "c5area": still("sx5area", "Session 5 · Area, piece by piece", ["Flat part: 15 x 20 s = 300 m", "Triangle: half x base x height", "Area answers: how far?"]),
 "c5check": still("sx5check", "Session 5 · Check question", ["v rises 0 to 10 m/s in 20 s, straight line", "Slope = ? Area = ?"]),
}
IMG = dict(W.IMG); IMG.update(X)

NEW = {
"CH1": [
 ("narr", IMG["s1a"], "x1_deep"),
 ("narr", IMG["c1work"], "x1_cases"),
 ("narr", IMG["s1b"], "x1_arrows"),
 ("narr", IMG["c1check"], "x1_checkq"),
 ("pause", IMG["think"], None),
 ("narr", IMG["c1check"], "x1_checka"),
 ("narr", IMG["c1work"], "z1_drill"),
 ("narr", IMG["s1a"], "x1_exit"),
 ("narr", IMG["c1check"], "w1_model"),
],
"CH2": [
 ("narr", IMG["s2a"], "x2_units"),
 ("narr", IMG["c2work"], "x2_lrt"),
 ("narr", IMG["c2work"], "x2_car"),
 ("narr", IMG["c2check"], "x2_checkq"),
 ("pause", IMG["pause"], None),
 ("narr", IMG["c2check"], "x2_checka"),
 ("narr", IMG["c2work"], "z2_drill"),
 ("narr", IMG["s2b"], "x2_exit"),
 ("narr", IMG["c2check"], "w2_model"),
],
"CH3": [
 ("narr", IMG["s3a"], "x3_athlete"),
 ("narr", IMG["c3work"], "x3_race"),
 ("narr", IMG["s3b"], "x3_nonuni"),
 ("narr", IMG["c3check"], "x3_checkq"),
 ("pause", IMG["think"], None),
 ("narr", IMG["c3check"], "x3_checka"),
 ("narr", IMG["s3a"], "z3_sky"),
 ("narr", IMG["s3a"], "x3_exit"),
 ("narr", IMG["c3check"], "w3_model"),
],
"CH4": [
 ("narr", IMG["s4a"], "x4_axes"),
 ("narr", IMG["c4work"], "x4_build5"),
 ("narr", IMG["c4build"], "x4_build2"),
 ("narr", IMG["c4check"], "x4_checkq"),
 ("pause", IMG["pause"], None),
 ("narr", IMG["c4check"], "x4_checka"),
 ("narr", IMG["s4a"], "z4_read"),
 ("narr", IMG["s4a"], "x4_exit"),
 ("narr", IMG["c4check"], "w4_model"),
],
"CH5": [
 ("narr", IMG["s5a"], "x5_steps"),
 ("narr", IMG["c5work"], "x5_slopes"),
 ("narr", IMG["c5area"], "x5_area"),
 ("narr", IMG["c5check"], "x5_checkq"),
 ("pause", IMG["think"], None),
 ("narr", IMG["c5check"], "x5_checka"),
 ("narr", IMG["s5a"], "z5_compare"),
 ("narr", IMG["s5a"], "x5_exit"),
 ("narr", IMG["c5check"], "w5_model"),
],
}

TEXTS = dict(W.TEXTS)
TEXTS.update({
# ---------------- CH1
"x1_deep": "Laliman pa natin ang velocity, class. Ang velocity ay speed na may direction. Dalawang bahagi. Bilis, at direksyon. Isipin niyo ang jeepney na papuntang Bislig plaza. Mabilis siya, thirty kilometers per hour, papuntang north. Iyan ang velocity niya. Ngayon, kung bumagal siya pero north pa rin, nagbago ang velocity. Kung same speed pero lumiko siya pa-east, nagbago rin ang velocity. Bakit? Kasi ang direction ay kalahati ng velocity. Pag may nagbago sa kahit alin sa dalawa, nagbago ang velocity. At pag nagbago ang velocity sa loob ng oras, may acceleration. Iyan ang buong definition. Walang dagdag, walang kulang. Change of velocity over time.",
"x1_cases": "Ngayon, husgahan natin ang limang cases, isa-isa, step by step. Case one: ang jeepney ay umaalis sa stop, bumibilis. Nagbabago ang speed, so nagbabago ang velocity. Accelerating. Case two: ang jeepney ay tumatakbo nang steady sa tuwid na daan. Walang nagbabago. Not accelerating. Case three: nagbe-brake ang driver para sa kanto. Ang velocity ay bumababa. Velocity decreasing iyan. Accelerating pa rin, kasi may change. Case four: lumiliko ang jeepney sa kanto, steady ang speed. Nagbago ang direction, so accelerating. Case five: nakaparada ang jeepney, makina lang ang umaandar. Zero ang velocity, zero ang change. Not accelerating. Lima, tatlong accelerating. Ang susi sa lahat: may change ba ng velocity?",
"x1_arrows": "Sa klase, guguhit kayo ng arrows para sa bawat case. Ganito ang ginagawa ng scientists. Ang arrow ay nagpapakita ng velocity. Mahaba ang arrow, mabilis. Nakaturo ang arrow sa direction ng takbo. Pag magkaiba ang arrow sa simula at sa dulo, may acceleration. Subukan niyo sa isip. Ang truck na lumiliko: ang unang arrow, pa-east. Ang pangalawang arrow, pa-north. Same haba, iba ang turo. Magkaiba ang arrows, so may acceleration. Ang bicycle na diretso: same haba, same turo. Walang acceleration. Ang arrows ang magsasabi sa inyo. Hindi ang pakiramdam. Hindi ang ingay ng makina. Arrows muna, bago verdict. Ganyan mag-isip ang scientist, class.",
"x1_checkq": "Check question na tayo, class. Dalawang cases. Isulat ang sagot sa notebook, kasama ang reason. Case A: isang bus ang lumiliko sa rotunda, at steady ang speed niya mula simula hanggang dulo. Accelerating ba siya, o hindi? Case B: isang tren ang tumatakbo nang diretso at steady, hindi bumibilis, hindi bumabagal, hindi lumiliko. Accelerating ba siya, o hindi? Para sa bawat case, isang salita ang verdict, at isang sentence ang reason. Ang reason ay dapat tungkol sa velocity. May oras kayo. Pag-usapan muna sa seatmate, tapos isulat. Mamaya, i-check natin.",
"x1_checka": "Ito na ang sagot, class. Case A: ang bus ay accelerating. Bakit? Steady ang speed, pero nagbabago ang direction habang lumiliko siya. Ang direction ay bahagi ng velocity, so nagbabago ang velocity. Case B: ang tren ay not accelerating. Diretso, steady, walang nagbabago sa speed o sa direction. Walang change ng velocity. Kung pareho ang verdict niyo at velocity ang reason niyo, tama kayo. Kung ang reason niyo ay mabilis o mabagal, ayusin niyo. Ang speed lang ay hindi sapat. Laging tanungin: nagbago ba ang velocity? Iyan ang tanong ng session one.",
"x1_exit": "Recap muna bago ang exit beat, class. Ang acceleration ay rate of change of velocity. Ang velocity ay speed plus direction. Tatlong paraan ng pag-accelerate: bumibilis, velocity decreasing, at nagbabago ng direction. At ang mabilis ay hindi automatic na accelerating. Ngayon, ang exit beat natin. Sa notebook, sumulat ng dalawang sentences. Una: isang galaw na accelerating, at bakit. Pangalawa: isang galaw na hindi accelerating, at bakit. Gamitin ang salitang velocity sa dalawang sentences, ha. Iyan ang exit check ng session one. Sa susunod na session, bibilangin na natin ang acceleration. May number na siya. Handa na ba kayo?",
# ---------------- CH2
"x2_units": "Bago tayo mag-compute ulit, ayusin muna natin ang units, class. Ang formula ay gusto ng meters per second. Pero ang mga sasakyan, kilometers per hour ang sinasabi. Kaya may conversion tayo. Divide by three point six. Gawin natin nang dahan-dahan. Thirty-six kilometers per hour. Divide by three point six. Ang sagot: ten meters per second. Isa pa. Seventy-two kilometers per hour. Divide by three point six. Twenty meters per second. Kita niyo ang pattern? Ang thirty-six ay nagiging ten. Ang seventy-two ay nagiging twenty. Bakit kailangan ito? Kasi pag kilometers per hour ang inilagay niyo sa formula, mali ang unit ng sagot. Convert first, compute second. Walang shortcut dito, class.",
"x2_lrt": "Ngayon, ang LRT example, buong frame, step by step. Ang tanong: gaano kabilis ang LRT pagkatapos ng twenty seconds? Step one, Given. Initial velocity ay zero, kasi nagsimula siya sa rest. Acceleration ay one point two five meters per second squared. Time ay twenty seconds. Step two, Unknown. Ang final velocity. Step three, Formula. Dahil final velocity ang hanap, gamitin ang vf equals a t plus vi. Step four, Solution. One point two five times twenty ay twenty-five. Plus zero ay twenty-five. Step five, Answer. Ang final velocity ay twenty-five meters per second. Buo ang frame. Given, unknown, formula, solution, answer. Limang steps, walang talon. Ganyan ang gusto kong makita sa papel niyo, class.",
"x2_car": "Ang car example naman, class. Ngayon, time ang hinahanap. Step one, Given. Ang kotse ay bumilis mula eight meters per second papuntang twenty-five meters per second. Ang acceleration niya ay three meters per second squared. Step two, Unknown. Ang time. Step three, Formula. Gamitin ang t equals delta v over a. Step four, Solution. Delta v ay twenty-five minus eight. Seventeen. Seventeen divided by three ay five point six seven. Step five, Answer. Ang time ay five point six seven seconds. Pansinin niyo, ha. Parehong formula lang ito ng a equals delta v over delta t. Inayos lang natin siya para ang time ang maiwan sa isang side. Isang formula, tatlong mukha. Acceleration, final velocity, time. Alin man ang unknown, may ayos para sa kanya.",
"x2_checkq": "Check question, class. Kayo naman ang mag-compute. Isang tricycle ang bumilis mula four meters per second papuntang sixteen meters per second, sa loob ng four seconds. Ano ang acceleration niya? Gamitin ang buong frame, ha. Given, unknown, formula, solution, answer. Isulat lahat sa notebook. Huwag munang tumingin sa seatmate. Sariling compute muna. Pagkatapos ng pause, i-check natin step by step. Kung mali ang sagot, huwag mag-alala. Hahanapin natin kung aling step ang nadapa. Doon tayo natututo.",
"x2_checka": "I-check na natin, class. Given: initial velocity four, final velocity sixteen, time four seconds. Unknown: acceleration. Formula: a equals delta v over delta t. Solution: delta v ay sixteen minus four. Twelve. Twelve divided by four ay three. Answer: three meters per second squared. Nakuha niyo ba? Kung ang sagot niyo ay twelve, nakalimutan niyo ang divide. Kung ang sagot niyo ay five, baka nag-add kayo imbes na mag-subtract. Ang delta ay laging final minus initial. At ang unit ay meters per second squared, palagi. Very good, class. Iyan ang compute na gusto ko.",
"x2_exit": "Recap ng session two, class. Ang formula ay a equals delta v over delta t. Ang delta v ay final minus initial. Kung final velocity ang hanap, vf equals a t plus vi. Kung time ang hanap, t equals delta v over a. At bago mag-substitute, convert muna: kilometers per hour divide by three point six. Exit beat na tayo. Sa notebook, sagutin ito. Ang motorsiklo ay bumilis mula ten meters per second papuntang twenty-two meters per second sa loob ng six seconds. Isulat ang buong frame at ang sagot. Mamaya sa klase, i-check ng teacher niyo ang frame niyo. Sa susunod na session, tatanungin natin: pantay ba ang change, o hindi? Uniform, o non-uniform?",
# ---------------- CH3
"x3_athlete": "Balikan natin ang athlete natin, class, at basahin ang table nang dahan-dahan. Sa time zero, ang velocity niya ay three point zero meters per second. Pagkatapos ng one second, four point five. Pagkatapos ng two seconds, six point zero. Three seconds, seven point five. Four seconds, nine point zero. Ngayon, bilangin natin ang change bawat segundo. Four point five minus three ay one point five. Six minus four point five ay one point five. Seven point five minus six ay one point five. Nine minus seven point five ay one point five. Pantay lahat. Kaya ang acceleration ay one point five meters per second squared, at uniform ang tawag dito. Ngayon, hulaan niyo. Sa five seconds, ano ang velocity niya? Nine plus one point five. Ten point five meters per second. Ang pattern ang nagbigay ng sagot.",
"x3_race": "Carabao Race na tayo, class. Apat na problems, isa-isa. Race one: ang carabao cart ay bumilis mula five papuntang ten meters per second sa loob ng four seconds. Delta v ay five. Five divided by four ay one point two five meters per second squared. Race two: ang cart ay may velocity decreasing, mula twenty papuntang twelve, sa loob ng five seconds. Delta v ay twelve minus twenty. Negative eight. Negative eight divided by five ay negative one point six. Ang negative sign ay nagsasabi ng direction ng change. Race three: delta v ay nine, acceleration ay three. Ang time ay nine divided by three. Three seconds. Race four: ang athlete natin, nagsimula sa three, acceleration one point five, four seconds. Final velocity ay three plus six. Nine meters per second. Apat na races, apat na sagot. Lahat, iisang formula.",
"x3_nonuni": "Ngayon, paano kung hindi pantay ang change? Tingnan niyo ang isang delivery rider. Unang segundo, dagdag na two meters per second. Pangalawang segundo, dagdag na three. Pangatlong segundo, dagdag na five. Two, three, five. Hindi pantay. Kaya non-uniform ang acceleration niya. Ang test ay simple lang. Ilista ang changes. Pantay ba sila? Kung oo, uniform. Kung hindi, non-uniform. At tandaan ang skydiver natin. Sa unang sandali, halos pantay ang change. Pero habang lumalakas ang air resistance, paliit nang paliit ang dagdag. Kaya non-uniform na siya pagkatapos ng simula. Huwag kayong malito sa laki ng speed, ha. Ang test ay nasa changes, hindi sa bilis.",
"x3_checkq": "Check question, class. Dalawang tanong. Tanong one: ang isang sasakyan ay may velocity changes na plus two, plus three, plus five meters per second bawat segundo. Uniform ba ang acceleration niya, o non-uniform? Isulat ang verdict at ang reason. Tanong two: parehong tulak ang ibinigay sa dalawang carts. Ang isa ay doble ang bigat ng isa. Alin ang may mas malaking acceleration? At bakit? Tandaan, sa session na ito, salita lang ang force at mass. Walang compute ng F equals m a. Isulat ang dalawang sagot. May oras kayo sa pause.",
"x3_checka": "Sagot na tayo, class. Tanong one: non-uniform. Bakit? Ang changes ay two, three, five. Hindi sila pantay. Ang uniform ay nangangailangan ng pantay na change sa pantay na oras. Tanong two: ang mas magaan na cart ang may mas malaking acceleration. Bakit? Pareho ang tulak, pero mas mabigat ang karga ng isa. Mass up, acceleration down. Iyan ang qualitative rule natin. Force up, acceleration up. Mass up, acceleration down. Kung tama ang dalawang verdict niyo at tama ang reasons, handa na kayo. Ang reasons ang mahalaga, class. Hindi lang ang verdict.",
"x3_exit": "Recap ng session three, class. Uniform acceleration: pantay ang change ng velocity sa pantay na oras. Ang athlete natin ay plus one point five bawat segundo. Non-uniform: nagbabago ang change, tulad ng rider at ng skydiver pagkatapos ng unang sandali. At qualitatively, mas malakas na force ay mas malaking acceleration; mas malaking mass ay mas maliit na acceleration. Exit beat: sa notebook, gumawa ng sariling example. Isang uniform at isang non-uniform. Isulat ang velocity changes nila, number by number. Iyan ang patunay na naintindihan niyo. Sa susunod na session, iguguhit na natin ang motion. Graphs na tayo, class.",
# ---------------- CH4
"x4_axes": "Bago tayo mag-plot, buuin muna natin ang graph nang tama, class. Ang graph natin ay position-displacement-time graph. Hakbang one: iguhit ang dalawang axes. Ang horizontal axis ay time, in seconds. Ang vertical axis ay position, in meters. Hakbang two: isulat ang labels at units. Walang label, walang saysay ang graph. Hakbang three: pumili ng scale na pantay. Bawat guhit, same na halaga. Hakbang four: i-plot ang points mula sa table, isa-isa. Hakbang five: ikonekta ang points at tingnan ang hugis. Tandaan niyo ang pangalan, ha. Position-displacement-time graph ang tawag. Hindi distance-time. Kasi position ang pina-plot natin, at ang position ay puwedeng bumaba pag bumalik ang bagay.",
"x4_build5": "Buuin natin ang unang table, class. Ang table ay d equals five t squared. Sa time zero, ang position ay zero. Time one: five times one ay five meters. Time two: five times four ay twenty meters. Time three: five times nine ay forty-five meters. Time four: five times sixteen ay eighty meters. Time five: five times twenty-five ay one hundred twenty-five meters. Ngayon, i-plot natin. Ang points ay umaakyat, pero hindi pantay ang akyat. Tingnan ang interval slopes. Zero to five ay five. Five to twenty ay fifteen. Twenty to forty-five ay twenty-five. Forty-five to eighty ay thirty-five. Eighty to one hundred twenty-five ay forty-five. Lumalaki ang slope bawat segundo. Kaya ang curve ay pataas nang pataas ang tarik. Steepening curve. Ibig sabihin, accelerating ang bagay. Ang acceleration ng table na ito ay ten meters per second squared.",
"x4_build2": "Pangalawang table naman, class. Ang table ay d equals two t squared. Time zero: zero. Time one: two meters. Time two: eight meters. Time three: eighteen meters. Time four: thirty-two meters. Time five: fifty meters. I-plot niyo sa isip ang points. Curve pa rin siya, pataas ang tarik, pero mas banayad kaysa sa una. Tingnan ang interval slopes. Zero to two ay two. Two to eight ay six. Eight to eighteen ay ten. Eighteen to thirty-two ay fourteen. Thirty-two to fifty ay eighteen. Lumalaki rin ang slope, pero mas mabagal ang laki. Ang acceleration dito ay four meters per second squared. Mas maliit kaysa sa ten ng unang table. Kita niyo? Same na hugis ng curve, pero ang tarik ang nagsasabi kung gaano kalakas ang acceleration. Dalawang tables, dalawang curves, dalawang lakas.",
"x4_checkq": "Check question, class. Tingnan niyo ang linya sa screen. Ang isang bagay ay nagsimula sa position na ten meters. Pagkatapos ng five seconds, nasa forty meters na siya. Ang linya niya ay tuwid at hindi dumaan sa origin. Tanong one: ano ang slope ng linya? Tanong two: ang isang kaklase ay sumagot ng eight meters per second, kasi forty divided by five daw. Bakit mali ang sagot niya? Isulat ang dalawang sagot sa notebook. Gamitin ang dalawang points, ha. Simula at dulo. Pagkatapos ng pause, i-check natin.",
"x4_checka": "I-check na natin, class. Ang slope ay delta d over delta t. Forty minus ten ay thirty. Thirty divided by five ay six meters per second. Iyan ang velocity ng bagay. Bakit mali ang eight? Kasi ang eight ay galing sa y over x. Isang point lang ang ginamit, mula sa origin. Pero ang linya ay hindi dumaan sa origin. Nagsimula siya sa ten meters. Ang slope ay change, kaya dalawang points ang kailangan. Rise over run. Delta y over delta x. Iyan ang height trap, class. Ang pinakamaraming nahuhuli dito. Pag hindi dumaan sa origin ang linya, huwag na huwag gagamit ng y over x.",
"x4_exit": "Recap ng session four, class. Ang graph natin ay position-displacement-time graph. Ang slope niya ay velocity. Horizontal na linya ay nakatigil. Tuwid na paakyat ay constant velocity. Curve na pataas ang tarik ay accelerating. At ang slope ay delta d over delta t, dalawang points palagi. Exit beat: sa notebook, sagutin ito. Ang isang linya ay dumaan sa two seconds, ten meters, at sa six seconds, thirty meters. Ano ang slope, at ano ang ibig sabihin nito? Isulat ang compute at ang sentence. Sa susunod na session, babaguhin natin ang y-axis. Velocity na ang ipa-plot natin. Bagong graph, bagong readings.",
# ---------------- CH5
"x5_steps": "Buuin natin ang velocity-time graph nang step by step, class. Hakbang one: axes. Ang horizontal ay time in seconds pa rin. Pero ang vertical ay velocity na, in meters per second. Hakbang two: i-plot ang bawat point mula sa table. Hakbang three: ikonekta ang points ayon sa pagkakasunod. Hakbang four: basahin ang graph. Dalawang readings ang dala ng graph na ito. Ang slope ay acceleration. Ang area sa ilalim ng linya ay distance. Mag-ingat sa isang bagay, ha. Ang hugis na tuwid na paakyat sa position-time graph ay constant velocity. Pero ang same na hugis sa velocity-time graph ay constant acceleration. Same hugis, iba ang ibig sabihin. Kaya axes first. Basahin muna ang labels, bago husgahan ang hugis.",
"x5_slopes": "Bilangin natin ang slopes ng activity graph natin, class, segment by segment. Segment one: ang velocity ay umakyat mula zero papuntang fifteen meters per second, sa loob ng thirty seconds. Delta v ay fifteen. Fifteen divided by thirty ay plus zero point five meters per second squared. Segment two: flat ang linya sa fifteen, sa loob ng twenty seconds. Delta v ay zero. Zero divided by twenty ay zero. Constant velocity, zero acceleration. Segment three: ang velocity ay bumaba mula fifteen papuntang zero, sa loob ng thirty seconds. Sabi natin, velocity decreasing. Delta v ay negative fifteen. Negative fifteen divided by thirty ay negative zero point five meters per second squared. Tatlong segments: plus zero point five, zero, negative zero point five. Rise, hold, fall. Bawat segment, sariling slope, sariling kwento.",
"x5_area": "Ngayon, ang area naman, piece by piece, class. Ang area sa ilalim ng velocity-time graph ay distance. Unahin natin ang flat part. Ang velocity ay fifteen meters per second sa loob ng twenty seconds. Ang area ay rectangle. Fifteen times twenty ay three hundred meters. Iyan ang nalakbay habang steady ang velocity. Isa pang example. Ang velocity ay umakyat nang tuwid mula zero papuntang ten meters per second sa loob ng twenty seconds. Ang area ay triangle. Half times base times height. Half times twenty times ten ay one hundred meters. Kita niyo ang method? Hanapin ang hugis sa ilalim ng linya. Rectangle ba, o triangle? Tapos bilangin ang area. Bawat area ay distance. Pag ang tanong ay gaano kalayo, area ang sagot.",
"x5_checkq": "Check question, class. Isang velocity-time graph ang nasa screen. Ang velocity ay umakyat nang tuwid mula zero papuntang ten meters per second, sa loob ng twenty seconds. Dalawang tanong. Tanong one: ano ang slope ng linya, at ano ang ibig sabihin nito? Tanong two: ano ang area sa ilalim ng linya, at ano ang ibig sabihin nito? Isulat ang dalawang compute at ang dalawang sentences sa notebook. Tandaan: slope at area ay magkaibang readings. Huwag silang pagpalitin. May oras kayo sa pause.",
"x5_checka": "I-check na natin, class. Tanong one: ang slope ay delta v over delta t. Ten divided by twenty ay zero point five meters per second squared. Ibig sabihin, ang acceleration ay zero point five. Tanong two: ang area ay triangle. Half times twenty times ten ay one hundred meters. Ibig sabihin, ang bagay ay lumakbay ng one hundred meters. Slope ay acceleration. Area ay distance. Kung napagpalit niyo sila, iyon ang aayusin natin. Ang tanong ang magsasabi kung aling reading ang gagamitin. Gaano kabilis magbago ang velocity? Slope. Gaano kalayo ang nalakbay? Area. Very good, class.",
"x5_exit": "Recap ng session five, at ng buong Week Four, class. Tatlong readings ang dala natin ngayon. Sa position-displacement-time graph, ang slope ay velocity. Sa velocity-time graph, ang slope ay acceleration, at ang area ay distance. At ang acceleration mismo ay rate of change of velocity, binibilang gamit ang a equals delta v over delta t. Exit beat, ang huli sa week na ito. Sa notebook, isulat ang tatlong readings mula sa memory. Tapos sagutin ito: ang isang velocity-time graph ay flat sa eight meters per second sa loob ng ten seconds. Ano ang acceleration? Ano ang distance? Isulat ang dalawang sagot. Next week, mas mahahabang graphs ang babasahin natin, segment by segment, at liliko tayo sa circular motion. Very good, class. Balik na sa inyo!",
})

TEXTS.update({
"z1_drill": "Quick-fire drill na tayo, class. Anim na cases. Sa bawat isa, sabihin sa isip: accelerating, o not accelerating? Una: ang jeepney ay nagbe-brake papalapit sa stop. Accelerating. Velocity decreasing iyon. Pangalawa: ang eroplano ay lumilipad nang diretso at steady sa taas. Not accelerating. Walang nagbabago. Pangatlo: ang bata sa merry-go-round, steady ang ikot. Accelerating. Nagbabago ang direction bawat sandali. Pang-apat: ang kotse ay nakaparada, umaandar ang makina, pero hindi gumagalaw. Not accelerating. Zero ang velocity, zero ang change. Panlima: ang tricycle ay lumiliko sa kanto nang dahan-dahan pero steady ang speed. Accelerating. Direction ang nagbago. Pang-anim: ang elevator ay umaakyat nang steady, hindi bumibilis, hindi bumabagal. Not accelerating. Anim na cases, tatlo-tatlo ang hati. Ang drill na ito ang magiging exit check niyo sa klase. Practice pa lang ito. Kaya niyo yan!",
"z2_drill": "Practice set pa tayo, class. Tatlong mabilis na problems. Problem one: i-convert ang fifty-four kilometers per hour. Divide by three point six. Fifteen meters per second. Problem two: ang pedicab ay nagsimula sa rest. Ang acceleration niya ay two meters per second squared sa loob ng three seconds. Ano ang final velocity niya? Vf equals a t plus vi. Two times three ay six. Plus zero ay six meters per second. Problem three: ang bus ay bumilis mula twelve meters per second papuntang twenty meters per second sa loob ng four seconds. Delta v ay eight. Eight divided by four ay two meters per second squared. Tatlong problems, tatlong skills. Convert, rearrange, compute. Pansinin niyo ang problem two, ha. Nagsimula sa rest, kaya zero ang initial velocity. Ang rest ay laging zero. Huwag kayong mag-iwan ng blank doon. Isulat ang zero.",
"z3_sky": "Basahin natin ang skydiver nang may numbers, class. Sa unang segundo ng pagtalon, ang dagdag sa velocity niya ay halos ten meters per second. Pangalawang segundo, dagdag na eight na lang. Pangatlo, dagdag na six. Pang-apat, dagdag na four. Tingnan ang changes. Ten, eight, six, four. Paliit nang paliit. Pantay ba sila? Hindi. Kaya non-uniform ang acceleration ng skydiver. Bakit paliit? Kasi habang bumibilis siya, lumalakas ang air resistance. Ang hangin ay tumutulak pataas, laban sa gravity. Sa dulo, ang dagdag ay magiging zero. Steady na ang velocity niya. Ang tawag doon ay terminal velocity. Pero huwag kayong magkakamali, ha. Sa pinakaunang sandali, halos ten ang dagdag, halos uniform. Kaya ang sabi natin: ang skydiver ay uniform lang sa simula. Pagkatapos noon, non-uniform na. Ang numbers ang nagpapatunay. Ten, eight, six, four. Hindi pantay, hindi uniform.",
"z4_read": "Reading practice pa tayo, class. Tatlong linya sa position-displacement-time graph. Linya one: tuwid at matarik na paakyat. Ang slope ay malaki at constant. Ibig sabihin, mabilis ang bagay, at constant ang velocity niya. Linya two: tuwid pero banayad ang akyat. Constant pa rin ang velocity, pero mas mabagal. Ang tarik ang nagsasabi ng bilis. Linya three: curve na umaakyat pero paplat nang paplat. Ang slope ay paliit nang paliit. Ibig sabihin, ang velocity ay paliit nang paliit. Velocity decreasing ang bagay. Pansinin niyo ang linya three, ha. Kabaligtaran siya ng curve ng accelerating na bagay. Ang accelerating curve ay pataas ang tarik. Ang velocity decreasing curve ay paplat. Same na graph, kabaligtarang hugis, kabaligtarang kwento. Pag nakita niyo ang hugis, itanong muna: lumalaki ba ang slope, constant ba, o lumiliit? Doon magsisimula ang basa niyo.",
"z5_compare": "Ang pinakamalaking trap ng week na ito, class. Same shape, different graph. Tingnan niyo ang tuwid na linyang paakyat. Sa position-displacement-time graph, ang slope niya ay velocity. Halimbawa, umakyat siya ng twenty meters sa loob ng ten seconds. Ang slope ay two meters per second. Constant velocity ang ibig sabihin. Ngayon, ang same na hugis sa velocity-time graph. Ang slope niya ay acceleration. Umakyat siya ng twenty meters per second sa loob ng ten seconds. Ang slope ay two meters per second squared. Constant acceleration ang ibig sabihin. Kita niyo? Same na linya, iba ang binabasa. Iba ang unit. Iba ang kwento. At ang flat line? Sa position graph, flat ay nakatigil. Sa velocity graph, flat ay constant velocity, gumagalaw pero steady. Kaya ang rule natin ay hindi nagbabago. Axes first. Basahin ang labels at units, bago ang hugis. Ang hugis ay nagsisinungaling pag hindi niyo binasa ang axes.",
})

TEXTS.update({
"w1_model": "Ito ang model answer para sa exit beat ng session one, class. I-compare niyo sa sinulat niyo. Accelerating na galaw: ang jeepney na umaalis sa stop. Accelerating siya kasi nagbabago ang velocity niya habang bumibilis siya. Hindi accelerating na galaw: ang jeepney na tumatakbo nang diretso at steady sa highway. Hindi siya accelerating kasi walang nagbabago sa velocity niya. Dalawang sentences. Bawat isa ay may verdict at may velocity na reason. Kung ang sentences niyo ay may verdict pero walang velocity, dagdagan niyo ngayon. Ang reason ang nagbibigay ng puntos. Ganyan sumagot ang scientist. Verdict, tapos reason, tapos tapos.",
"w2_model": "Model answer para sa exit beat ng session two, class. Ang motorsiklo ay bumilis mula ten meters per second papuntang twenty-two, sa loob ng six seconds. Given: ten, twenty-two, six seconds. Unknown: acceleration. Formula: a equals delta v over delta t. Solution: twenty-two minus ten ay twelve. Twelve divided by six ay two. Answer: two meters per second squared. I-check ang frame niyo. Kumpleto ba ang limang parts? Given, unknown, formula, solution, answer. Kung may kulang, idagdag niyo ngayon. Ang frame ang nagpoprotekta sa inyo sa mahihirap na problems. Pag sanay na kayo sa frame, hindi na kayo maliligaw kahit baligtarin ang tanong.",
"w3_model": "Model examples para sa exit beat ng session three, class. Uniform example: ang isang cart ay may velocity na two, five, eight, eleven meters per second bawat segundo. Ang changes ay three, three, three. Pantay, kaya uniform. Ang acceleration ay three meters per second squared. Non-uniform example: ang isang rider ay may velocity na zero, one, five, seven. Ang changes ay one, four, two. Hindi pantay, kaya non-uniform. I-compare sa examples niyo. Ang inyo ba ay may numbers na nakalista, at pantay o hindi pantay ang changes? Kung wala pang numbers, hindi pa patunay iyon. Ang numbers ang ebidensya. Isulat sila nang malinaw, isa-isa, tulad ng model. Ganyan magpakita ng pag-intindi.",
"w4_model": "Model answer para sa exit beat ng session four, class. Ang linya ay dumaan sa two seconds, ten meters, at sa six seconds, thirty meters. Ang slope ay delta d over delta t. Thirty minus ten ay twenty. Six minus two ay four. Twenty divided by four ay five meters per second. Ibig sabihin: ang bagay ay gumagalaw nang five meters per second, constant, kasi tuwid ang linya. I-check ang sagot niyo. Ginamit niyo ba ang dalawang points? O nahulog kayo sa height trap? Kung ang sagot niyo ay fifteen, mula sa thirty divided by two, iyon ang trap. Dalawang points, palagi. Change over change. Iyan ang slope.",
"w5_model": "Model answer para sa huling exit beat ng Week Four, class. Ang velocity-time graph ay flat sa eight meters per second sa loob ng ten seconds. Una: ang acceleration. Flat ang linya, kaya zero ang slope. Zero meters per second squared ang acceleration. Constant ang velocity. Pangalawa: ang distance. Ang area sa ilalim ng flat line ay rectangle. Eight times ten ay eighty meters. I-check ang dalawang sagot niyo. Zero, at eighty meters. At ang tatlong readings mula sa memory: position graph slope ay velocity. Velocity graph slope ay acceleration. Velocity graph area ay distance. Kung nasulat niyo silang tatlo, kumpleto ang Week Four niyo. Very good, class!",
})

SEGMENTS2 = []
for (c, k, i, a) in W.SEGMENTS:
    if k == "pause" and c in NEW:
        for (k2, i2, a2) in NEW[c]:
            SEGMENTS2.append((c, k2, i2, a2))
    SEGMENTS2.append((c, k, i, a))

SILENT2 = {(c, k, i, a): (450 if a is None and (c, k, i, a) not in [(cc, kk, ii, aa) for (cc, kk, ii, aa) in W.SEGMENTS] else 300)
           for (c, k, i, a) in SEGMENTS2 if k == "pause"}
# simpler: original pauses 300, new pauses 450 — rebuild by identity of order
SILENT2 = {}
_newpause_seen = set()
for (c, k, i, a) in SEGMENTS2:
    if k != "pause": continue
    key = (c, k, i, a)
    if key in W.SILENT: SILENT2[key] = 300
    else: SILENT2[key] = 450
# NOTE: dict keys collide for identical (chapter,kind,img,None) tuples — handle below instead.
PAUSES2 = list(W.PAUSES) + [
 ("CH1", 15.0, "think.png", "Bus turning steady: A or NA? Train cruising straight: A or NA?"),
 ("CH2", 15.0, "pause.png", "Tricycle 4 to 16 m/s in 4 s. Write the whole frame."),
 ("CH3", 15.0, "think.png", "Changes +2, +3, +5: uniform? Double mass: bigger or smaller a?"),
 ("CH4", 15.0, "pause.png", "Starts at 10 m, 40 m at 5 s. Slope = ? Why is 8 wrong?"),
 ("CH5", 15.0, "think.png", "v rises 0 to 10 in 20 s. Slope = ? Area = ?"),
]

if __name__ == "__main__":
    # Pause frames: the lib keys SILENT_FRAMES by full tuple; original and new
    # pauses in the same chapter share img for CH2/CH4 (pause.png). To avoid a
    # key collision, new CH2/CH4 pauses use think.png instead.
    SEGMENTS3 = []
    for (c, k, i, a) in SEGMENTS2:
        if k == "pause" and (c, k, i, a) not in W.SEGMENTS:
            if c in ("CH2", "CH4"): i = IMG["think"]
        SEGMENTS3.append((c, k, i, a))
    PAUSES3 = [(c, s, ("think.png" if (s == 15.0 and c in ("CH2", "CH4")) else b), t) for (c, s, b, t) in PAUSES2]
    SILENT3 = {}
    for (c, k, i, a) in SEGMENTS3:
        if k == "pause":
            SILENT3[(c, k, i, a)] = 300 if (c, k, i, a) in W.SEGMENTS else 450
    total, chapters = build_episode(BASE, TEXTS, SEGMENTS3, SILENT3, PAUSES3,
                                    "science8-term3-week4-acceleration-episode.mp4")
    print("TOTAL", total, chapters, flush=True)
    # clip audit fix: scale any clipped segment wav to 0.90 and rebuild track data
    audit = json.load(open(f"{BASE}/audio/clip-audit.json"))
    clipped = [n for n, v in audit.items() if v["clipped"] > 0]
    print("clipped segments:", clipped, flush=True)
    if clipped:
        for n in clipped:
            for sub in ("", "processed/"):
                p = f"{BASE}/audio/{sub}{n}.wav"
                if os.path.exists(p):
                    x = decode_f32(p)
                    pcm = np.clip(x * 0.90 * 32767, -32767, 32767).astype(np.int16)
                    w = wave.open(p, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(44100)
                    w.writeframes(pcm.tobytes()); w.close()
        print("gain-fixed; re-running build to rebuild the track", flush=True)
        total, chapters = build_episode(BASE, TEXTS, SEGMENTS3, SILENT3, PAUSES3,
                                        "science8-term3-week4-acceleration-episode.mp4")
        audit = json.load(open(f"{BASE}/audio/clip-audit.json"))
        print("post-fix clipped total:", sum(v["clipped"] for v in audit.values()), flush=True)
    render_episode(BASE, "science8-term3-week4-acceleration-episode.mp4")
