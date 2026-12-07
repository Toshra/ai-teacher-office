#!/usr/bin/env python3
"""Week 5 episode EXTENSION (Lente remediation): adds genuine teaching
segments to every chapter (segment slopes step by step, corrected Part II
table builds, predict-then-compute rotunda, Ferris wheel, check questions
with think-pauses, recaps, exit beats) so each chapter reaches ~7-9 minutes.
Original segments, order and verified audio are reused unchanged."""
import os, sys, json, wave
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from video_lib import build_episode, render_episode, make_still, decode_f32
import week5_video as W

PKG = W.PKG; BASE = W.BASE; STILLS = W.STILLS; A = W.A

def still(name, title, bullets):
    p = os.path.join(STILLS, name + ".png"); make_still(p, title, bullets); return p

X = {
 "c1work": still("sx1work", "Session 1 · Segment slopes, step by step", ["AB: (4 - 0) / (2 - 0) = 2", "BC: (12 - 4) / (4 - 2) = 4", "CD: 0 / 2 = 0 - DE: (0 - 12) / (7 - 6) = -12"]),
 "c1check": still("sx1check", "Session 1 · Check question", ["Segment rises 0 to 6 m/s in 3 s. Slope = ?", "Car speeds up going backward. Sign of a?"]),
 "c2work": still("sx2work", "Session 2 · Build the corrected tables", ["t: 0, 2, 4, 6, 8, 10 s", "d: 0, 1, 4, 9, 16, 25 m", "v: 0, 1, 2, 3, 4, 5 m/s - ONE car, a = 0.5"]),
 "c2check": still("sx2check", "Session 2 · Check question", ["At t = 6 s: d = ? v = ?", "Deal item 4: Deal or No Deal? Why?"]),
 "c3work": still("sx3work", "Session 3 · Period and speed", ["Merry-go-round: r = 2 m, T = 4 s", "v = 2 x 3.14 x 2 / 4 = 3.14 m/s", "Velocity is tangent, a_c points to center"]),
 "c3check": still("sx3check", "Session 3 · Check question", ["Released ball: outward, or tangent?", "Constant speed in a circle: a = 0?"]),
 "c4work": still("sx4work", "Session 4 · Rotunda: predict, then compute", ["36 km/h = 10 m/s: F = 47,040 N", "54 km/h = 15 m/s: predict first!", "Answer: 105,920 N - 2.25 times more"]),
 "c4ferris": still("sx4ferris", "Session 4 · Ferris wheel + radius effect", ["Ferris: a_c = 0.66, F = 26.32 N", "Car: r 50 to 100 m: a_c 4.5 to 2.25", "Double r, half a_c"]),
 "c4check": still("sx4check", "Session 4 · Check question", ["Printed key says 0.32 N. Trust it?", "Speed x2 at same r: force x?"]),
 "c5work": still("sx5work", "Session 5 · Case sort", ["Sprinter straight: linear", "Jeepney rotunda: circular", "Braking tricycle: linear, velocity decreasing"]),
 "c5check": still("sx5check", "Session 5 · Check question", ["What is constant in UCM? What changes?", "Is centrifugal a real force?"]),
}
IMG = dict(W.IMG); IMG.update(X)

NEW = {
"CH1": [
 ("narr", IMG["s1a"], "y1_points"),
 ("narr", IMG["c1work"], "y1_slopes"),
 ("narr", IMG["s1b"], "y1_movingman"),
 ("narr", IMG["c1check"], "y1_checkq"),
 ("pause", IMG["think"], None),
 ("narr", IMG["c1check"], "y1_checka"),
 ("narr", IMG["c1work"], "z1_area"),
 ("narr", IMG["s1a"], "y1_exit"),
 ("narr", IMG["c1check"], "w1_model"),
],
"CH2": [
 ("narr", os.path.join(A, "dt-corrected.png"), "y2_buildd"),
 ("narr", os.path.join(A, "vt-corrected.png"), "y2_buildv"),
 ("narr", IMG["s2b"], "y2_dealall"),
 ("narr", IMG["c2check"], "y2_checkq"),
 ("pause", IMG["think"], None),
 ("narr", IMG["c2check"], "y2_checka"),
 ("narr", IMG["s2b"], "z2_sketch"),
 ("narr", IMG["s2a"], "y2_exit"),
 ("narr", IMG["c2check"], "w2_model"),
],
"CH3": [
 ("narr", IMG["s3b"], "y3_demo"),
 ("narr", IMG["c3work"], "y3_speed"),
 ("narr", os.path.join(A, "ucm-circle.png"), "y3_center"),
 ("narr", IMG["c3check"], "y3_checkq"),
 ("pause", IMG["pause"], None),
 ("narr", IMG["c3check"], "y3_checka"),
 ("narr", IMG["c3work"], "z3_fan"),
 ("narr", IMG["s3b"], "y3_exit"),
 ("narr", IMG["c3check"], "w3_model"),
],
"CH4": [
 ("narr", IMG["c4work"], "y4_predict"),
 ("narr", IMG["c4ferris"], "y4_ferris"),
 ("narr", IMG["s4b"], "y4_radius"),
 ("narr", IMG["c4check"], "y4_checkq"),
 ("pause", IMG["think"], None),
 ("narr", IMG["c4check"], "y4_checka"),
 ("narr", IMG["c4work"], "z4_fast"),
 ("narr", IMG["s4a"], "y4_exit"),
 ("narr", IMG["c4check"], "w4_model"),
],
"CH5": [
 ("narr", IMG["c5work"], "y5_sort"),
 ("narr", IMG["s5a"], "y5_table"),
 ("narr", IMG["s5a"], "y5_myth"),
 ("narr", IMG["c5check"], "y5_checkq"),
 ("pause", IMG["pause"], None),
 ("narr", IMG["c5check"], "y5_checka"),
 ("narr", IMG["s5a"], "z5_trip"),
 ("narr", IMG["s5a"], "y5_exit"),
 ("narr", IMG["c5check"], "w5_model"),
],
}

TEXTS = dict(W.TEXTS)
TEXTS.update({
# ---------------- CH1
"y1_points": "Basahin muna natin ang figure nang dahan-dahan, class. Ang graph ay velocity-time graph. Ang points niya ay may pangalan. Point A: time zero, velocity zero. Nagsisimula sa rest ang bagay. Point B: time two seconds, velocity four meters per second. Point C: time four seconds, velocity twelve meters per second. Point D: time six seconds, velocity twelve pa rin. Point E: time seven seconds, velocity zero. Bumalik sa zero. Limang points, apat na segments. A to B, B to C, C to D, D to E. Bawat segment ay isang kabanata ng kwento ng galaw. At bawat segment, babasahin natin ang slope. Kasi sa velocity-time graph, ang slope ay acceleration. Iyan ang gagawin natin ngayon, segment by segment.",
"y1_slopes": "Bilangin natin ang apat na slopes, step by step, class. Segment A B: delta v ay four minus zero, four. Delta t ay two minus zero, two. Four divided by two ay two meters per second squared. Segment B C: delta v ay twelve minus four, eight. Delta t ay four minus two, two. Eight divided by two ay four meters per second squared. Mas matarik, mas malakas ang acceleration. Segment C D: flat ang linya. Delta v ay twelve minus twelve, zero. Ang slope ay zero. Constant velocity. Segment D E: delta v ay zero minus twelve, negative twelve. Delta t ay seven minus six, one. Negative twelve divided by one ay negative twelve meters per second squared. Malaking negative. Mabilis na velocity decreasing sa loob lang ng one second. At mag-ingat, class. Pag pinagpatuloy ang linyang D E lampas sa E, bababa siya sa ilalim ng time axis. Magiging negative ang velocity. Ibig sabihin, babalik ang direksyon ng bagay.",
"y1_movingman": "Ngayon, ang Moving Man experiments, class. Apat na runs. Experiment one: velocity plus three, acceleration zero. Diretso ang takbo, steady. Experiment two: velocity negative three. Same speed, pero paatras ang direksyon. Experiment three: acceleration plus two. Bumibilis siya sa positive direction. Experiment four, ang mahalaga: acceleration negative two, at ang man ay bumibilis paatras. Ulitin natin iyon. Bumibilis siya, pero negative ang acceleration. Bakit? Kasi ang velocity niya ay nagiging mas negative. Ang sign ng acceleration ay sumusunod sa direction ng change ng velocity. Hindi sa salitang bumibilis. Kaya ang rule natin: tingnan ang direction ng change. At pag bumababa ang velocity, ang sabi natin ay velocity decreasing. Hindi lang basta slowing down, kasi puwedeng bumilis ang bagay habang bumababa ang velocity niya papuntang negative.",
"y1_checkq": "Check question, class. Dalawang tanong. Tanong one: ang isang segment ng velocity-time graph ay umakyat mula zero papuntang six meters per second sa loob ng three seconds. Ano ang slope, at ano ang ibig sabihin nito? Tanong two: ang isang kotse ay bumibilis habang umaatras, papunta sa negative direction. Positive ba o negative ang acceleration niya? Isulat ang dalawang sagot kasama ang reasons. Sa tanong two, ang reason ay dapat tungkol sa direction ng change ng velocity. May oras kayo sa pause. Pag-usapan sa seatmate, tapos isulat.",
"y1_checka": "I-check na natin, class. Tanong one: ang slope ay six divided by three. Two meters per second squared. Ibig sabihin, ang acceleration ay two. Tanong two: negative ang acceleration. Bakit? Ang velocity ng kotse ay nagiging mas negative habang umaatras siya nang bumibilis. Ang change ng velocity ay nasa negative direction, kaya negative ang acceleration. Iyan mismo ang Deal or No Deal item four natin bukas. Speeding up ay hindi automatic na positive. Ang direction ang nagdedesisyon ng sign. Kung tama ang dalawang sagot niyo, lalo na ang pangalawa, naintindihan niyo ang pinakamahirap na bahagi ng session na ito. Very good, class.",
"y1_exit": "Recap ng session one, class. Ang multi-segment velocity-time graph ay binabasa segment by segment. Bawat slope ay acceleration ng segment na iyon. A B ay two, B C ay four, C D ay zero, D E ay negative twelve. At ang sign ng acceleration ay sumusunod sa direction ng change ng velocity. Exit beat: sa notebook, sagutin ito. Ang isang segment ay bumaba mula ten meters per second papuntang four, sa loob ng two seconds. Ano ang slope? At sa isang sentence, ano ang ginagawa ng bagay? Isulat ang compute at ang sentence. Sa susunod na session, haharapin natin ang corrected formative. May mga lumang tables na mali, at aayusin natin sila.",
# ---------------- CH2
"y2_buildd": "Buuin natin ang corrected distance table, class, number by number. Iisa lang ang kotse dito. Ang acceleration niya ay zero point five meters per second squared. Time zero: distance zero. Time two seconds: one meter. Time four: four meters. Time six: nine meters. Time eight: sixteen meters. Time ten: twenty-five meters. Pansinin ang pattern ng distance. Zero, one, four, nine, sixteen, twenty-five. Lumalaki ang talon bawat hakbang. One, three, five, seven, nine. Kasi bumibilis ang kotse. Mas malayo ang nalalakbay niya sa bawat dalawang segundo. Pag i-plot natin ito sa position-displacement-time graph, ang hugis ay parabola. Isang curve na pataas nang pataas ang tarik. Hindi tuwid na linya. Kasi hindi constant ang velocity. Tumataas siya. Iyan ang itsura ng accelerating motion sa position-time graph.",
"y2_buildv": "Ngayon, ang velocity table ng same na kotse, class. Time zero: velocity zero. Time two: one meter per second. Time four: two. Time six: three. Time eight: four. Time ten: five meters per second. Pantay ang dagdag. Plus one bawat dalawang segundo. Kasi ang acceleration ay constant na zero point five. Pag i-plot natin ito, tuwid na linya ang lalabas, dumaan sa origin, at ang slope niya ay zero point five. At ito ang check natin. Ang area sa ilalim ng velocity line, mula zero hanggang ten seconds, ay triangle. Half times ten times five ay twenty-five meters. At ang distance table natin ay nagsasabi rin ng twenty-five meters sa time ten. Tugma sila. Isang kotse, dalawang graphs, isang kwento. Ganyan mag-check ang scientist. At tandaan: ang lumang printed table na zero, five, ten, hanggang twenty-five meters per second ay ibang kotse iyon. Acceleration na two point five. Huwag gamitin kasama ng distance table na ito.",
"y2_dealall": "Laruin natin ang buong Deal or No Deal set, class, kasama ang corrected keys. Item one: ang position-time graph ay horizontal na linya. Deal. Nakatigil ang bagay. Item two: ang position line ay tuwid na paakyat. Ang claim: accelerating daw ang bagay. No Deal. Tuwid na paakyat sa position graph ay constant velocity. Item three: constant speed, constant direction. Ang claim: hindi accelerating ang bagay. Deal. Walang change ng velocity. Item four, ang corrected key: ang isang bagay ay bumibilis sa negative direction. Ang claim: positive daw ang acceleration niya. No Deal. Bakit? Ang velocity niya ay nagiging mas negative, kaya negative ang acceleration. Ang direction ang reason. Item five: ang claim: ang uniform acceleration ay ibig sabihin constant ang velocity. No Deal. Ang uniform acceleration ay ibig sabihin steady ang change ng velocity. Lima ang items. Tatlong No Deal, dalawang Deal. At ang item four ang pinaka-importante. No Deal, dahil sa direction.",
"y2_checkq": "Check question, class. Gamitin ang corrected tables natin. Tanong one: sa time six seconds, ano ang distance ng kotse natin? At ano ang velocity niya? Tanong two: Deal or No Deal. Ang isang bagay ay bumibilis habang gumagalaw sa negative direction, kaya positive ang acceleration niya. Deal ba o No Deal? At ano ang reason? Isulat ang mga sagot sa notebook. Ang tanong one ay galing sa tables. Ang tanong two ay galing sa sign rule. May oras kayo sa pause.",
"y2_checka": "I-check na natin, class. Tanong one: sa time six seconds, ang distance ay nine meters, at ang velocity ay three meters per second. Mula iyon sa corrected tables ng isang kotse. Kung ang sagot niyo sa velocity ay fifteen, ginamit niyo ang lumang printed table. Iyon ang ibang kotse. Palitan niyo ng corrected table. Tanong two: No Deal. Ang reason: bumibilis siya sa negative direction, kaya ang velocity niya ay nagiging mas negative, at negative ang acceleration. Ang sign ay sumusunod sa direction ng change. Very good, class. Ang dalawang sagot na iyan ang puso ng buong formative.",
"y2_exit": "Recap ng session two, class. Ang corrected formative ay iisang kotse lang. Distance: zero, one, four, nine, sixteen, twenty-five meters. Velocity: zero, one, two, three, four, five meters per second. Acceleration: zero point five. Ang position graph ay parabola. Ang velocity graph ay tuwid na linya na may slope na zero point five. At ang Deal item four ay No Deal, dahil sa direction. Exit beat: sa notebook, isulat ang dalawang tables mula sa memory, at sa ilalim, isang sentence kung bakit No Deal ang item four. Sa susunod na session, iiwan muna natin ang tuwid na linya. Liliko na tayo. Circular motion na, class.",
# ---------------- CH3
"y3_demo": "Balikan natin ang demo natin, class. Ang soft ball na nakatali sa string. Iniikot natin siya sa ibabaw ng ulo. Ang speed niya ay steady. Pero ang direction niya ay nagbabago sa bawat sandali. Pa-north, tapos pa-east, tapos pa-south, tapos pa-west. Ikot nang ikot. Kaya ang velocity niya ay nagbabago sa bawat sandali, kahit steady ang speed. At pag nagbabago ang velocity, may acceleration. Ngayon, ang tanong ng demo. Pag binitawan ang string, saan lilipad ang ball? Marami ang nagsasabi, palabas, palayo sa center. Pero panoorin niyo. Lilipad siya nang tuwid, sa direksyon ng velocity niya sa sandaling iyon. Ang direksyon na iyon ay tangent sa circle. Tangent. Ibig sabihin, dumadampi lang sa circle at diretso ang lipad. Hindi palabas. Hindi papasok. Tangent, class. Tandaan niyo iyan.",
"y3_speed": "Bilangin natin ang speed sa circle, class. Ang merry-go-round ay may radius na two meters. Ang isang ikot niya ay tumatagal ng four seconds. Ang oras ng isang buong ikot ay ang period. Capital T ang simbolo. Ang formula ng speed ay v equals two pi r over T. Step by step. Two times three point one four times two ay twelve point five six. Iyan ang layo ng isang buong ikot, ang circumference. Tapos i-divide sa period na four. Twelve point five six divided by four ay three point one four meters per second. Iyan ang speed ng bata sa merry-go-round. At tandaan: ang period ay hindi nakadepende sa bigat ng bata. Mabigat o magaan, same ang oras ng isang ikot, same ang speed sa same na radius. Ang mass ay wala sa formula ng speed.",
"y3_center": "Ngayon, ang pinakamahalagang wording ng session na ito, class. Sa uniform circular motion, ang speed ay constant. Pero ang velocity ay nagbabago, kasi nagbabago ang direction. Ang acceleration ay nakaturo sa center ng circle. Ang tawag sa kanya ay centripetal acceleration. At ito ang eksaktong sabi natin tungkol sa kanya. Ang centripetal acceleration ay constant ang magnitude, pero nagbabago ang direction. Ulitin natin. Constant magnitude, changing direction. Huwag kayong magsabi na constant ang acceleration, tapos. Kasi ang direction niya ay umiikot kasama ng bagay. Sa bawat point ng circle, iba ang turo niya, pero palaging papunta sa center. At ang force na nagbibigay ng acceleration na ito ay centripetal force din ang tawag. Papunta rin sa center. Ang string ang humihila sa ball papasok. Ang gravity ang humihila sa moon. Palaging may humihila papunta sa center.",
"y3_checkq": "Check question, class. Dalawang tanong. Tanong one: habang iniikot ang ball sa string, biglang naputol ang string. Saan lilipad ang ball? Palabas ba, palayo sa center? O tuwid, sa tangent? Isulat ang sagot at ang reason. Tanong two: ang isang fan blade ay umiikot nang steady ang speed. Ang claim ng isang kaklase: zero daw ang acceleration niya, kasi constant ang speed. Tama ba siya? Isulat ang verdict at ang reason. Ang reason ay dapat tungkol sa velocity at direction. May oras kayo sa pause.",
"y3_checka": "I-check na natin, class. Tanong one: lilipad ang ball nang tuwid, sa tangent. Hindi palabas. Kasi sa sandaling naputol ang string, wala nang humihila sa kanya papunta sa center. Itutuloy niya ang velocity niya sa sandaling iyon, at ang velocity ay tangent sa circle. Tanong two: mali ang kaklase. Constant ang speed, pero nagbabago ang direction sa bawat sandali, kaya nagbabago ang velocity, kaya may acceleration. Ang acceleration ay centripetal, papunta sa center, constant ang magnitude pero nagbabago ang direction. Kung tama ang dalawang sagot niyo, handa na kayo sa susunod. Bibilangin na natin ang centripetal acceleration at force.",
"y3_exit": "Recap ng session three, class. Uniform circular motion: constant ang speed, nagbabago ang direction, kaya accelerating ang bagay. Ang period ay oras ng isang ikot, at ang speed ay two pi r over T. Ang velocity ay tangent. Pag binitawan, tangent din ang lipad. Ang centripetal acceleration ay papunta sa center, constant ang magnitude, nagbabago ang direction. Exit beat: sa notebook, sagutin ang apat na true or false mula sa lesson. Ang velocity ay tangent. Ang centripetal acceleration ay papunta sa center. Ang centrifugal ay tunay na force. Ang period ay nakadepende sa mass. Isulat ang apat na verdicts. Sa susunod na session, may numbers na ang center. Magko-compute na tayo.",
# ---------------- CH4
"y4_predict": "Ngayon, ang square law, predict muna bago compute, class. Naalala niyo ang rotunda natin? Ang jeepney ay eight thousand kilograms. Ang radius ng rotunda ay seventeen meters. Sa thirty-six kilometers per hour, o ten meters per second, ang centripetal acceleration ay five point eight eight, at ang force ay forty-seven thousand forty newtons. Ngayon, bibilis ang jeepney. Fifty-four kilometers per hour, o fifteen meters per second. Ang speed ay naging one point five times. Hulaan muna ninyo. Ang force ba ay one point five times din? O mas malaki? Isulat ang hula niyo bago natin bilangin. Handa? Ang bagong acceleration ay fifteen squared, two hundred twenty-five, divided by seventeen. Thirteen point two four. Ang bagong force ay eight thousand times thirteen point two four. One hundred five thousand nine hundred twenty newtons. I-compare sa hula. Ang ratio ay two point two five. One point five times ang speed, pero two point two five times ang force. Kasi squared ang speed sa formula. Square law iyan, class. Kaya delikado ang mabilis sa rotunda.",
"y4_ferris": "Ang Ferris wheel naman, class. Isang bata na forty kilograms. Ang radius ng wheel ay thirty-eight meters. Ang speed niya ay five point zero meters per second. Step one: centripetal acceleration. Five squared ay twenty-five. Twenty-five divided by thirty-eight ay zero point six six meters per second squared. Step two: centripetal force. Mass times acceleration. Forty times zero point six six ay twenty-six point three two newtons. Maliit lang na force, kasi mabagal at malaki ang radius. Ngayon, i-compare sa string ball natin. Mass zero point one zero kilograms, speed four, radius zero point five. Ang force ay zero point one times sixteen, divided by zero point five. Three point two newtons. At mag-ingat, class. Ang lumang printed key ay nagsabi ng zero point three two. Mali iyon, kulang ng ten times. Ang tamang sagot ay three point two newtons. Pag may nakita kayong zero point three two sa lumang papel, iyon ang trap.",
"y4_radius": "Ang radius naman ang baguhin natin, class. Isang kotse sa curve. Speed fifteen meters per second, radius fifty meters. Ang centripetal acceleration ay fifteen squared, two hundred twenty-five, divided by fifty. Four point five meters per second squared. Ngayon, mas maluwag na curve. Radius one hundred meters, same speed. Two hundred twenty-five divided by one hundred ay two point two five. Napansin niyo? Dinoble ang radius, nahati ang acceleration. Radius up, acceleration down. Baligtad na relasyon. At ang isa pang corrected answer natin: ang rider na fifty kilograms, speed eight meters per second, radius twenty-four meters. Ang force ay fifty times sixty-four, divided by twenty-four. One hundred thirty-three point three three newtons. Ang lumang printed key ay nagsabi ng one thousand eight hundred seventy-five. Mali iyon. Ginamit ng key ang maling speed. Ang tamang sagot ay one hundred thirty-three point three three newtons. Tandaan ang dalawang corrected answers, class. Three point two, at one hundred thirty-three point three three.",
"y4_checkq": "Check question, class. Dalawang tanong. Tanong one: ang isang lumang papel ay nagsabi na ang sagot sa string ball problem ay zero point three two newtons. Pagkakatiwalaan niyo ba iyon? Ano ang tamang sagot, at bakit? Tanong two: sa same na radius, dinoble ang speed ng isang sasakyan sa curve. Ilang beses ang bagong centripetal force kumpara sa luma? Isulat ang dalawang sagot. Ang tanong two ay tungkol sa square law. May oras kayo sa pause.",
"y4_checka": "I-check na natin, class. Tanong one: huwag pagkatiwalaan ang zero point three two. Ang tamang sagot ay three point two newtons. Ang compute ay zero point one times four squared, divided by zero point five. Zero point one times sixteen ay one point six. One point six divided by zero point five ay three point two. Ang printed key ay mali ng ten times. Tanong two: apat na beses. Four times. Kasi squared ang speed sa formula. Doble ang speed, dalawa squared, apat na beses ang force. Iyan ang square law. Speed times two, force times four. Speed times one point five, force times two point two five. Very good, class.",
"y4_exit": "Recap ng session four, class. Ang centripetal acceleration ay v squared over r, papunta sa center. Ang centripetal force ay mass times v squared over r. Ang speed ay squared, kaya square law ang relasyon. Ang radius ay baligtad: mas malaking radius, mas maliit na acceleration. At ang corrected answers natin ay three point two newtons at one hundred thirty-three point three three newtons. Exit beat: sa notebook, isang compute. Isang bagay na two kilograms ang umiikot sa speed na six meters per second, radius three meters. Ano ang centripetal acceleration? At ano ang centripetal force? Gamitin ang frame. Sa huling session, pagtatabihin natin ang linear at circular. Ang buong dalawang linggo, sa isang table.",
# ---------------- CH5
"y5_sort": "Case sort na tayo, class. Apat na cases. Husgahan kung linear, circular, o pareho ang ideya. Case one: ang sprinter na tumatakbo nang diretso at bumibilis. Linear. Tuwid ang daan, nagbabago ang speed. Case two: ang jeepney sa rotunda, steady ang speed. Circular. Nagbabago ang direction, at ang acceleration ay papunta sa center. Case three: ang fan blade na umiikot nang steady. Circular din iyon. Constant ang speed, nagbabago ang direction. Case four: ang tricycle na nagbe-brake sa tuwid na daan. Linear. Ang velocity niya ay bumababa sa tuwid na linya. Velocity decreasing sa isang direction. Apat na cases, dalawang linear, dalawang circular. Ang tanong sa bawat case: ano ang nagbabago? Speed ba sa tuwid na linya, o direction sa paligid ng center?",
"y5_table": "Buuin natin ang comparison table nang magkasama, class. Row one: ano ang nagbabago? Sa linear, ang speed sa tuwid na linya, o ang direction ng pagbalik. Sa circular, ang direction, habang constant ang speed. Row two: saan nakaturo ang acceleration? Sa linear, kasama ng linya, pasulong o paatras. Sa circular, papunta sa center, palagi. Row three: ano ang constant? Sa uniform linear acceleration, pantay ang change bawat segundo. Sa uniform circular motion, constant ang speed at ang magnitude ng acceleration, pero nagbabago ang direction ng acceleration. Row four: ang formulas. Linear: a equals delta v over delta t. Circular: a sub c equals v squared over r, at F sub c equals m v squared over r. Apat na rows. Iyan ang buong comparison. Isulat niyo ang table sa notebook. Iyan ang review sheet niyo para sa summative.",
"y5_myth": "Balikan natin ang centrifugal myth, class, sa huling beses. Pag lumiliko ang jeepney, pakiramdam niyo ay tinutulak kayo palabas, papunta sa pinto. Ang tawag ng marami doon ay centrifugal force. Pero ito ang totoo. Walang tunay na force na tumutulak sa inyo palabas. Ang katawan niyo ay gustong dumiretso, sa tangent, dahil sa inertia. Ang jeepney ang lumiliko papasok, sa ilalim niyo. Kaya pakiramdam niyo ay palabas kayo napupunta. Ang centrifugal ay perceived lang. Nararamdaman, pero hindi tunay na force. Ang tunay na force ay centripetal, papunta sa center. Ang seat at ang pinto ang nagbibigay nito sa inyo. Tandaan ang demo natin. Ang ball na binitawan ay lumipad sa tangent, hindi palabas. Iyon ang patunay. Ang katawan ay dumidiretso. Ang sasakyan ang lumiliko.",
"y5_checkq": "Check question, class. Dalawang tanong. Tanong one: sa uniform circular motion, ano ang constant, at ano ang nagbabago? Isulat ang dalawang listahan. Tanong two: tunay bang force ang centrifugal? Oo o hindi, at ano ang patunay mula sa demo natin? Isulat ang mga sagot sa notebook. Ang tanong one ay tungkol sa speed, magnitude, at direction. Ang tanong two ay tungkol sa ball at sa string. May oras kayo sa pause.",
"y5_checka": "I-check na natin, class. Tanong one: constant ang speed. Constant din ang magnitude ng centripetal acceleration. Pero nagbabago ang direction ng velocity, at nagbabago rin ang direction ng acceleration. Palaging papunta sa center ang acceleration, at ang center ay iba-iba ang turo mula sa bawat point. Tanong two: hindi tunay na force ang centrifugal. Ang patunay: pag naputol ang string, ang ball ay lumipad nang tuwid sa tangent, hindi palabas. Kung may tunay na palabas na force, palabas siya lilipad. Pero dumiretso siya. Inertia lang iyon. Very good, class. Ang dalawang sagot na iyan ang pinaka-sinusukat sa unit na ito.",
"y5_exit": "Recap ng session five, at ng buong dalawang linggo, class. Ang chain natin: acceleration ay change ng velocity. Binibilang natin siya gamit ang delta v over delta t. Binabasa natin siya sa graphs: slope at area. At sa circle, ang acceleration ay papunta sa center, v squared over r, constant ang magnitude, nagbabago ang direction. Exit beat, ang huli sa Week Five. Sa notebook, isulat ang chain sa isang paragraph, mula sa memory. Tapos isang comparison row: linear laban sa circular. Iyan ang exit check. Handa na kayo sa summative ng Week Five. At sa susunod na linggo, ang same na pag-iisip tungkol sa change ay lilipat sa energy. Very good, class. Balik na sa inyo!",
})

TEXTS.update({
"z1_area": "May isa pang reading ang figure natin, class. Ang area sa ilalim ng bawat segment ay ang distance ng segment na iyon. Bilangin natin. Segment A B: triangle siya. Half times two seconds times four meters per second ay four meters. Segment B C: trapezoid. Ang average ng four at twelve ay eight. Eight times two seconds ay sixteen meters. Segment C D: rectangle. Twelve times two seconds ay twenty-four meters. Segment D E: triangle ulit. Half times one second times twelve ay six meters. Ngayon, pagsamahin natin. Four plus sixteen plus twenty-four plus six ay fifty meters. Iyan ang total distance ng buong galaw sa figure. Kita niyo ang ganda nito? Ang slope ay nagbigay ng acceleration bawat segment. Ang area ay nagbigay ng distance bawat segment. Dalawang readings, isang graph, kumpletong kwento. Pag tinanong kayo kung gaano kalayo, huwag slope ang bilangin. Area. Palaging area.",
"z2_sketch": "Ngayon, ang sketch task natin, step by step, class. Ang description: ang isang bagay ay bumibilis mula sa rest, tapos tumakbo nang constant velocity. Sa velocity-time graph, ganito ang iguguhit. Hakbang one: magsimula sa origin. Zero ang velocity sa time zero, kasi rest siya. Hakbang two: gumuhit ng tuwid na linyang paakyat. Iyan ang pagbilis. Ang slope niya ay ang acceleration. Hakbang three: pagdating sa taas, gumuhit ng horizontal na linya. Flat. Iyan ang constant velocity. Rise, then flat. Paakyat, tapos pantay. Iyan ang sketch na kapalit ng sirang multiple choice question. At isa pang verified question mula sa formative. Ang velocity line ay dumaan mula zero, zero, papuntang five seconds, ten meters per second. Ang slope ay ten divided by five. Two meters per second squared. Iyan ang key ng question four. Na-verify natin iyan. Rise then flat sa sketch, at slope na two sa question four. Dalawang sagot, parehong sigurado.",
"z3_fan": "Isa pang worked example, class. Ang electric fan sa classroom. Ang dulo ng blade niya ay zero point three meters mula sa center. Ang isang buong ikot ay tumatagal ng zero point five seconds. Bilangin natin ang speed ng blade tip. Ang formula ay v equals two pi r over T. Two times three point one four times zero point three ay one point eight eight four. Iyan ang layo ng isang ikot ng blade tip. I-divide sa period na zero point five. Ang sagot ay three point seven seven meters per second. Mabilis pala ang dulo ng blade, kahit maliit lang ang fan. At ang direction ng velocity niya ay tangent sa bawat sandali. Ang acceleration niya ay papunta sa center ng fan, sa motor. Constant ang magnitude, nagbabago ang direction. Same na kwento ng merry-go-round. Same na kwento ng moon sa paligid ng Earth. Ang gravity ang humihila sa moon papunta sa center, tulad ng string sa ball. Iba-iba ang laki, pero iisa ang pattern. Circle, tangent velocity, center ang acceleration.",
"z4_fast": "Extension na tayo, class. Predict muna, bago compute. Ang rotunda natin ulit. Sa thirty-six kilometers per hour, ang force ay forty-seven thousand forty newtons. Ngayon, ang jeepney ay tatakbo ng seventy-two kilometers per hour. Doble ang speed. Ano ang hula niyo sa force? Kung square law ang susundin, doble ang speed ay apat na beses ang force. Bilangin natin. Ang seventy-two kilometers per hour ay twenty meters per second. Ang acceleration ay twenty squared, four hundred, divided by seventeen. Pero gamitin natin ang square law mula sa una nating sagot. Ang acceleration ay five point eight eight times four. Twenty-three point five two meters per second squared. Ang force ay eight thousand times twenty-three point five two. One hundred eighty-eight thousand one hundred sixty newtons. At i-check sa hula: forty-seven thousand forty times four ay one hundred eighty-eight thousand one hundred sixty. Tugma. Doble ang speed, apat na beses ang force. Iyan ang dahilan kung bakit mabagal dapat sa rotunda. Ang force ay lumalaki nang mas mabilis kaysa sa speed.",
"z5_trip": "Buuin natin ang buong chain sa isang kwento, class. Ang jeepney ay umaalis sa terminal ng Bislig. Bumibilis siya. Change ng velocity, may acceleration. Ang acceleration niya ay delta v over delta t. Sa highway, steady na ang takbo niya. Walang change, walang acceleration. Sa graph, ang position line niya ay tuwid na paakyat, at ang velocity line niya ay flat. Pagdating sa rotunda, lumiko siya nang steady ang speed. Circular motion na. Nagbabago ang direction, kaya may acceleration, papunta sa center. Ang lakas ng force ay sumusunod sa square law. Mas mabilis sa liko, mas malaki ang force. Apat na links sa isang biyahe. Definition, compute, graphs, circle. Iyan ang dalawang linggo natin, class. Pag narinig niyo ang kwentong ito, kaya niyo nang sundan ang bawat link. At iyan mismo ang gagawin niyo sa exit check. Sariling kwento, sariling chain.",
})

TEXTS.update({
"w1_model": "Model answer para sa exit beat ng session one, class. Ang segment ay bumaba mula ten meters per second papuntang four, sa loob ng two seconds. Ang slope ay delta v over delta t. Four minus ten ay negative six. Negative six divided by two ay negative three meters per second squared. At ang sentence: ang bagay ay may velocity decreasing nang mabilis, three meters per second ang nababawas bawat segundo. I-check ang inyo. Nakuha niyo ba ang negative sign? Marami ang nakakalimot ng sign. Ang sign ay hindi dekorasyon. Sinasabi niya ang direction ng change. Pag bumaba ang linya, negative ang slope. Palaging isulat ang sign.",
"w2_model": "I-check natin ang exit beat ng session two, class. Ang dalawang tables mula sa memory. Distance: zero, one, four, nine, sixteen, twenty-five meters, sa times na zero, two, four, six, eight, ten seconds. Velocity: zero, one, two, three, four, five meters per second. At ang sentence tungkol sa item four: No Deal siya kasi ang bagay ay bumibilis sa negative direction, kaya negative ang acceleration niya, hindi positive. I-compare ang sinulat niyo, number by number. Kung ang velocity table niyo ay zero, five, ten, mali iyon. Iyon ang lumang printed table ng ibang kotse. Ang corrected table ang gamitin. Isa lang ang kotse natin. Acceleration zero point five, palagi.",
"w3_model": "Sagot sa apat na true or false ng exit beat, class. Una: ang velocity ng umiikot na bagay ay tangent sa circle. True. Pangalawa: ang centripetal acceleration ay papunta sa center. True. Pangatlo: ang centrifugal ay tunay na force na tumutulak palabas. False. Perceived lang siya, hindi tunay na force. Pang-apat: ang period ay nakadepende sa mass ng bagay. False. Ang period ay oras ng isang ikot. Wala siya sa formula ng mass. Dalawang true, dalawang false. I-check ang apat na verdicts niyo. Ang pangatlo at pang-apat ang madalas na mali. Tandaan: ang tunay na force ay papunta sa center, at ang period ay pareho para sa magaan at mabigat sa same na circle.",
"w4_model": "Model answer para sa exit beat ng session four, class. Ang bagay ay two kilograms. Ang speed ay six meters per second. Ang radius ay three meters. Una: centripetal acceleration. Six squared ay thirty-six. Thirty-six divided by three ay twelve meters per second squared. Pangalawa: centripetal force. Mass times acceleration. Two times twelve ay twenty-four newtons. I-check ang frame niyo. Given, unknown, formula, solution, answer. At i-check din ang direction na isinulat niyo. Ang acceleration at force ay papunta sa center. Kung ang sagot niyo ay twenty-four newtons, tama ang compute niyo. Kung iba, hanapin kung saan nadapa. Nasa square ba? Nasa divide ba? Doon tayo natututo.",
"w5_model": "Model paragraph para sa huling exit beat ng Week Five, class. Makinig kayo, tapos i-compare sa paragraph niyo. Ang acceleration ay ang pagbabago ng velocity sa loob ng oras. Sa tuwid na linya, binibilang natin siya gamit ang delta v over delta t, at binabasa natin siya bilang slope ng velocity-time graph. Sa circle, constant ang speed pero nagbabago ang direction, kaya ang acceleration ay papunta sa center, at ang laki niya ay v squared over r. Tapos ang comparison row: sa linear motion, ang acceleration ay kasama ng linya ng galaw. Sa circular motion, ang acceleration ay patayo sa velocity, papunta sa center. Kung ang paragraph niyo ay may definition, may formula, at may comparison, kumpleto kayo. Very good, class. Handa na kayo sa summative.",
})

SEGMENTS2 = []
for (c, k, i, a) in W.SEGMENTS:
    if k == "pause" and c in NEW:
        for (k2, i2, a2) in NEW[c]:
            SEGMENTS2.append((c, k2, i2, a2))
    SEGMENTS2.append((c, k, i, a))

PAUSES2 = list(W.PAUSES) + [
 ("CH1", 15.0, "think.png", "Segment 0 to 6 m/s in 3 s: slope = ? Car speeding up backward: sign of a?"),
 ("CH2", 15.0, "think.png", "At t = 6 s: d = ? v = ? Deal item 4: Deal or No Deal? Why?"),
 ("CH3", 15.0, "pause.png", "Released ball: outward or tangent? Steady fan: a = 0?"),
 ("CH4", 15.0, "think.png", "Printed 0.32 N: trust it? Speed x2: force x?"),
 ("CH5", 15.0, "pause.png", "UCM: what is constant? What changes? Centrifugal: real?"),
]

if __name__ == "__main__":
    # Avoid SILENT key collisions: original pauses are CH1 pause, CH2 pause,
    # CH3 think, CH4 pause, CH5 think. New pauses: CH1 think (distinct),
    # CH2 think (distinct), CH3 pause (distinct), CH4 think (distinct),
    # CH5 pause (distinct). All distinct tuples. Good.
    SILENT3 = {}
    for (c, k, i, a) in SEGMENTS2:
        if k == "pause":
            SILENT3[(c, k, i, a)] = 300 if (c, k, i, a) in W.SEGMENTS else 450
    total, chapters = build_episode(BASE, TEXTS, SEGMENTS2, SILENT3, PAUSES2,
                                    "science8-term3-week5-graphs-circular-episode.mp4")
    print("TOTAL", total, chapters, flush=True)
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
        total, chapters = build_episode(BASE, TEXTS, SEGMENTS2, SILENT3, PAUSES2,
                                        "science8-term3-week5-graphs-circular-episode.mp4")
        audit = json.load(open(f"{BASE}/audio/clip-audit.json"))
        print("post-fix clipped total:", sum(v["clipped"] for v in audit.values()), flush=True)
    render_episode(BASE, "science8-term3-week5-graphs-circular-episode.mp4")
