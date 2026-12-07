# -*- coding: utf-8 -*-
"""Week 11 deck builder: 78 slides, all runs >=24pt, SAY/ASK/POINT AT notes on every slide."""
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
import os
D=os.path.dirname(os.path.abspath(__file__))
NAVY=RGBColor(0x14,0x2B,0x4D); TEAL=RGBColor(0x0E,0x7C,0x86); GOLD=RGBColor(0xF2,0xB8,0x05)
WHITE=RGBColor(0xFF,0xFF,0xFF); DARK=RGBColor(0x1A,0x1A,0x1A); LIGHT=RGBColor(0xCB,0xD8,0xE4); RED=RGBColor(0xC0,0x39,0x2B)
prs=Presentation(); prs.slide_width=Inches(13.33); prs.slide_height=Inches(7.5)
BLANK=prs.slide_layouts[6]
CS="The learners demonstrate understanding of the interrelationships among integrative Music and Arts of the Philippines and selected Southeast Asian countries."
PS="The learners integrate their informed understanding of the customs and traditions of the Philippines and selected Southeast Asian countries using relevant conventional, contemporary, and/or emerging concepts, processes, and/or practices in Music and Arts."
DEF="Integrative art, also referred to as interdisciplinary art, is a form of artistic expression that blends two or more traditionally separate art forms to create a unified whole. This can involve combining mediums like painting, sculpture, and architecture, or performance art forms like dance, music, and theater."

def RF(tf,size,color=None,bold=None,align=None):
    for para in tf.paragraphs:
        if align is not None: para.alignment=align
        for r in para.runs:
            r.font.size=Pt(size)
            if color is not None: r.font.color.rgb=color
            if bold is not None: r.font.bold=bold

def add_slide(session,title,bullets,write,visual="boxes",bridge=False,route=True):
    s=prs.slides.add_slide(BLANK)
    bg=s.shapes.add_shape(1,0,0,prs.slide_width,prs.slide_height); bg.fill.solid(); bg.fill.fore_color.rgb=NAVY; bg.line.fill.background()
    # visual: original shape diagram on right
    cols=[TEAL,GOLD,RED,TEAL]
    labels=visual_labels.get(visual,["ONE","WORK","MANY","ARTS"])
    for i in range(4):
        sh=s.shapes.add_shape(1 if i%2==0 else 9, Inches(9.3), Inches(1.5+i*1.25), Inches(3.4), Inches(1.0))
        sh.fill.solid(); sh.fill.fore_color.rgb=cols[i]; sh.line.fill.background()
        tf=sh.text_frame; tf.word_wrap=True; tf.text=labels[i]
        RF(tf,24,WHITE,True,PP_ALIGN.CENTER)
    ey=s.shapes.add_textbox(Inches(0.5),Inches(0.25),Inches(8.3),Inches(0.55)); tf=ey.text_frame; tf.word_wrap=True
    tf.text=f"SESSION {session} · WEEK 11 · TERM SYNTHESIS"
    RF(tf,24,GOLD,True)
    tb=s.shapes.add_textbox(Inches(0.5),Inches(0.85),Inches(8.3),Inches(1.5)); tf=tb.text_frame; tf.word_wrap=True
    tf.text=title
    RF(tf,36,WHITE,True)
    bb=s.shapes.add_textbox(Inches(0.5),Inches(2.5),Inches(8.3),Inches(3.2)); tf=bb.text_frame; tf.word_wrap=True
    for i,b in enumerate(bullets):
        p=tf.paragraphs[0] if i==0 else tf.add_paragraph(); p.text="• "+b; p.space_after=Pt(10)
    RF(tf,28,WHITE)
    wb=s.shapes.add_shape(1,Inches(0.5),Inches(6.35),Inches(12.33),Inches(0.8)); wb.fill.solid(); wb.fill.fore_color.rgb=GOLD; wb.line.fill.background()
    tf=wb.text_frame; tf.word_wrap=True; tf.text="WRITE THIS: "+write
    RF(tf,24,DARK,True)
    notes=f"SAY: Teach this slide in simple words: {title}. Read every bullet aloud, slowly. ASK: Ask the class the check question for this slide and take two answers. POINT AT: Point at the diagram boxes on the right, one box per bullet."
    if route: notes+=" NON-READER ROUTE: Read all text on this slide aloud. Learners may answer orally or through their partner; a partner may scribe the learner's own words."
    if bridge: notes+=" BISAYA BRIDGE: Explain the hard idea in Bisaya in one short sentence, give a local example, then say the English term once more."
    s.notes_slide.notes_text_frame.text=notes
    return s

visual_labels={"boxes":["ONE WORK","MANY ARTS","ONE MEANING","OUR TERM"],"pairs":["PLAYS","EPICS","PUPPETS","FESTIVALS"],
"lenses":["MEDIUM","STYLE","SYMBOL","CONTEXT"],"feldman":["DESCRIBE","ANALYZE","INTERPRET","JUDGE"],
"plan":["SUBJECT","MEDIUM","TECHNIQUE","PRACTICE"],"map":["PAIR","LENS","PLAN","OUR WORK"]}

# 1 title
s=prs.slides.add_slide(BLANK)
bg=s.shapes.add_shape(1,0,0,prs.slide_width,prs.slide_height); bg.fill.solid(); bg.fill.fore_color.rgb=NAVY; bg.line.fill.background()
t=s.shapes.add_textbox(Inches(0.7),Inches(1.2),Inches(11.9),Inches(2.6)); tf=t.text_frame; tf.word_wrap=True
tf.text="Our Term in Integrative Arts"
RF(tf,54,WHITE,True,PP_ALIGN.CENTER)
t2=s.shapes.add_textbox(Inches(0.7),Inches(4.0),Inches(11.9),Inches(1.6)); tf=t2.text_frame; tf.word_wrap=True
tf.text="Grade 7 MAPEH · Music and Arts · Term 3 · Week 11 — Term Synthesis and Review"
RF(tf,30,GOLD,None,PP_ALIGN.CENTER)
s.notes_slide.notes_text_frame.text="SAY: Welcome the class to the last week of the term. ASK: What is one art work you still remember from this term? POINT AT: Point at the title, then at the subtitle. NON-READER ROUTE: Read the title and subtitle aloud; all answers oral."
# 2 standards
add_slide(1,"Our Content Standard",[ "Content standard: "+CS ],"Content standard: understanding how PH and SEA arts connect.","boxes",bridge=True)
add_slide(1,"Our Performance Standard",[ "Performance standard: "+PS ],"Performance standard: use customs in our own works.","boxes",bridge=True)
# Content slides data: (session,title,bullets,write,visual,bridge)
C=[
(1,"Week 11: What We Will Do",["Session 1: the term journey — a recap trail","Session 2: review stations and a team quiz-game","Session 3: our class concept map + reflection"],"S1 recap · S2 stations · S3 class map.","map",True),
(1,"The Big Idea of the Term",["Integrative art blends two or more art forms","The blend makes ONE whole work","Music, dance, story and visual art can live together"],"Integrative art = many arts, one whole.","boxes",True),
(1,"The Definition, Word for Word",[DEF],"Integrative art blends art forms into one whole.","boxes",True),
(1,"Pair 1: Musical Plays",["Komedya — Philippines","Hát Bội — Vietnam","Both join music, acting and story"],"Pair 1: Komedya / Hát Bội — musical plays.","pairs",False),
(1,"Komedya in One Look",["Actors speak in verse","A brass band plays","Dark = Christian · Red = Moor"],"Komedya: verse + brass band; dark/red costumes.","pairs",True),
(1,"Hát Bội in One Look",["Vietnam's classical musical play","Bold painted faces","The face shows the character"],"Hát Bội: painted faces show character.","pairs",False),
(1,"Pair 2: Epics",["Biag ni Lam-Ang — Philippines (Ilocos)","Ramakien — Thailand","Epics are long hero stories"],"Pair 2: Lam-Ang / Ramakien — epics.","pairs",False),
(1,"Lam-Ang in One Look",["Born in Nalbuan, La Union","Courts Ines in Kalanutian","White rooster and dog help him"],"Lam-Ang: Nalbuan hero; rooster + dog.","pairs",False),
(1,"Ramakien in One Look",["Thailand's version of the Ramayana","Danced in Khon with masks","Kings, heroes and battles"],"Ramakien: Thailand's Ramayana.","pairs",False),
(1,"Pair 3: Shadow Puppetry",["Carillo — Philippines","Wayang Kulit — Indonesia","Figures, a screen, and light"],"Pair 3: Carillo / Wayang Kulit — shadows.","pairs",False),
(1,"Wayang Kulit in One Look",["Leather puppets behind a screen","The dalang tells the story","Gamelan music plays"],"Wayang: leather, screen, dalang, gamelan.","pairs",True),
(1,"Pair 4: Festivals",["Sinulog — Philippines (Cebu)","Thingyan — Myanmar (New Year)","Big public celebrations"],"Pair 4: Sinulog / Thingyan — festivals.","pairs",False),
(1,"Thingyan in One Look",["Myanmar New Year festival","Water means cleansing","Water washes the old year away"],"Thingyan: water = cleansing, fresh start.","pairs",True),
(1,"Fiesta or Festival?",["Fiesta: religious, for a patron saint","Fiesta has a Mass and a procession","Festival: wider themes, larger scale; may be secular"],"Fiesta = saint + Mass + procession.","pairs",True),
(1,"Check: Fiesta or Festival?",["A town honors its patron saint with a Mass — fiesta","A city holds a huge street party for many themes — festival","Secular means: not religious"],"Secular = not religious.","pairs",True),
(1,"The Four Lenses",["Lens 1: medium and materials","Lens 2: performance styles and techniques","Lens 3: visual elements and symbolism","Lens 4: cultural and historical context"],"Four lenses: medium, style, symbol, context.","lenses",True),
(1,"Lens 1: Medium and Materials",["Ask: what is it made of?","Leather, wood, cloth, paint, bamboo","The material can carry meaning too"],"Lens 1: What is it made of?","lenses",False),
(1,"Lens 2: Styles and Techniques",["Ask: how is it performed or made?","Verse speech, masked dance, puppet moves","Technique = the way of doing it"],"Lens 2: How is it done?","lenses",True),
(1,"Lens 3: Visual Elements and Symbolism",["Ask: what do colors and designs mean?","Red can mean the Moors in Komedya","A design can stand for an idea"],"Lens 3: What do colors/designs mean?","lenses",True),
(1,"Lens 4: Cultural and Historical Context",["Ask: what beliefs and history are inside?","Faith shaped the Komedya","Old stories carry a people's values"],"Lens 4: What beliefs/history are inside?","lenses",True),
(1,"Tradition to Today",["Old forms can carry new stories","What stayed? What changed?","That is Competency 2 of our term"],"Tradition today: what stayed, what changed?","boxes",False),
(1,"Our Own Works This Term",["Weeks 6-8: we produced our works","Week 9: the showcase","Week 10: we evaluated and revised"],"Our works: produce, showcase, revise.","map",False),
(1,"Session 1 Exit Check",["Name one pair — both works","Name one lens fact","Oral or written — both are fine"],"Exit: one pair + one lens fact.","map",False),
(2,"Session 2: Review Stations",["Five stations, five competencies","Short task at each station","Move, settle, work — 7 minutes each"],"Five stations = five competencies.","map",True),
(2,"Station 1: Pairs",["Match each work to its pair","Komedya/Hát Bội · Lam-Ang/Ramakien","Carillo/Wayang · Sinulog/Thingyan"],"Station 1: match works to pairs.","pairs",False),
(2,"Station 2: Lenses",["Use all four lenses on Wayang Kulit","One answer per lens","Say the lens name before the answer"],"Station 2: four lenses on Wayang.","lenses",False),
(2,"Station 3: Plan Choices",["Choose a subject for a shadow scene","Choose a medium and a technique","Say WHY each choice fits"],"Station 3: subject + medium + technique + why.","plan",True),
(2,"Choosing a Subject",["Subject = what the work is about","A local legend is a strong subject","The subject should carry a custom or story"],"Subject = what the work is about.","plan",True),
(2,"Choosing a Medium",["Medium = what the work is made of","Flat figures and a screen for shadows","Local materials are a smart choice"],"Medium = what it is made of.","plan",False),
(2,"Choosing a Technique",["Technique = how the work is made or done","Moving figures behind light makes shadows act","The technique must fit the form"],"Technique = how it is made/done.","plan",True),
(2,"Station 4: Feldman Steps",["Put the four steps in order","Describe our class work in one sentence","Steps: Description, Analysis, Interpretation, Judgement"],"Feldman order: D, A, I, J.","feldman",False),
(2,"Feldman Step 1: Description",["Ask: what do I see?","Name colors, shapes, figures, sounds","No opinions yet — just look"],"Description: What do I see?","feldman",False),
(2,"Feldman Step 2: Analysis",["Ask: how are the parts arranged?","Center or side? Loud or soft? Fast or slow?","How do the parts work together?"],"Analysis: How are parts arranged?","feldman",True),
(2,"Feldman Step 3: Interpretation",["Ask: what does it mean?","What feeling or idea does it give?","Use what you saw as your proof"],"Interpretation: What does it mean?","feldman",True),
(2,"Feldman Step 4: Judgement",["Ask: is it good? Why?","Judge with proof from steps 1-3","A fair judgement names strengths and gaps"],"Judgement: Is it good? Proof from 1-3.","feldman",False),
(2,"Station 5: Our Work",["Name one custom in your group's work","Point to where it shows","Say what the custom means"],"Station 5: custom + where + meaning.","map",False),
(2,"The Quiz-Game Rules",["Teacher reads each question aloud","Teams answer together","Partner may scribe the team's words"],"Quiz-game: listen, team answer, scribe helps.","map",True),
(2,"Hard Words, Made Easy",["Contemporary = of today, new","Secular = not religious","Symbolism = a design stands for an idea"],"Contemporary = today; secular = not religious.","boxes",True),
(2,"Session 2 Exit Check",["Team reads its best answer aloud","One complete task + one correct idea = 2 points","Missed ideas return in Session 3"],"Exit: team best answer, read aloud.","map",False),
(3,"Session 3: Our Term Map",["One big map: Our Term in Integrative Arts","Each group builds ONE branch","Branches must CONNECT, not just list"],"Class map: branches must connect.","map",True),
(3,"The Five Branches",["Branch 1: a pair","Branch 2: a lens","Branch 3: a plan part","Branch 4: a Feldman step · Branch 5: our work"],"Five branches: pair, lens, plan, Feldman, work.","map",False),
(3,"A Good Branch",["True term content","At least two connecting lines","A word written on each line"],"Good branch: true content + labeled lines.","map",True),
(3,"Connecting Words",["because · so · shows · is part of","same family · different stories","Words on lines show HOW ideas connect"],"Connecting words: because, so, shows.","map",True),
(3,"Branch: A Pair (Example)",["Shadow puppetry in the center of the branch","Carillo (PH) — same family — Wayang (Indonesia)","Second line: different stories"],"Example: same family, different stories.","pairs",False),
(3,"Branch: A Lens (Example)",["Lens 3: visual elements and symbolism","Red in Komedya means the Moors","Colors can speak before actors do"],"Lens 3 example: red = Moors.","lenses",False),
(3,"Branch: A Plan Part (Example)",["Our plan: subject, medium, technique","Subject: a local legend","Medium: figures + screen · Technique: shadow moves"],"Plan branch: subject, medium, technique.","plan",False),
(3,"Branch: A Feldman Step (Example)",["Judgement is the last step","It stands on Description, Analysis, Interpretation","No proof, no fair judgement"],"Judgement stands on steps 1-3.","feldman",False),
(3,"Branch: Our Work (Example)",["Our work joined dance and our own music","The dance honors our patron saint","Our work shows respect for our town's faith"],"Our work: custom + meaning.","map",True),
(3,"My Term Reflection",["Name one custom or tradition","Say where it showed in a work","Say what it means — oral, written, or drawn"],"Reflection: custom + where + meaning.","map",True),
(3,"The Term Exam: A Calm Preview",["The term exam has 50 questions","It covers the whole term, like this week","Listen, read with the teacher, answer calmly"],"Term exam: 50 items, whole term.","map",True),
(3,"How to Answer Well",["Listen to the whole question first","Think of the pair, lens, or step it asks about","Choose the answer that matches what was taught"],"Answer: listen, match, choose.","map",False),
(3,"The Term in One Sentence",["Southeast Asian customs shaped integrative arts, and we used them to make our own works","That sentence is the whole term","Say it with your partner now"],"Whole term in one sentence (left).","boxes",True),
(3,"Thank You, Class",["You matched, analyzed, planned, judged, and created","Your map stays in our portfolio","Good luck on the term exam — kaya ninyo!"],"Term done: matched, planned, judged, created.","map",False),
]

C+=[
(1,"Words to Own: Blend and Whole",["Blend = to mix together","Whole = one complete work","Say both words with your partner"],"Blend = mix; whole = one complete work.","boxes",True),
(1,"The Recap Trail: How It Works",["Walk to a corner card with your partner","Teacher reads the card aloud","Say the pair the card belongs to"],"Trail: walk, listen, name the pair.","map",True),
(1,"Trail Stop A: Plays",["Music, acting and story in one work","Komedya or Hát Bội?","Costumes and faces give the clues"],"Stop A: musical plays.","pairs",False),
(1,"Trail Stop B: Epics",["A long hero story","Lam-Ang or Ramakien?","Hero, journey, and a return home"],"Stop B: epics.","pairs",False),
(1,"Trail Stop C: Shadows",["Figures, screen and light","Carillo or Wayang Kulit?","Same family, different stories"],"Stop C: shadow puppetry.","pairs",False),
(1,"Trail Stop D: Celebrations",["A big public celebration","Sinulog or Thingyan?","Saint, water, street, music"],"Stop D: festivals.","pairs",False),
(1,"Why Neighbors Share Art Ideas",["Peoples traded, traveled and told stories","Customs and beliefs traveled with them","That is Southeast Asian influence"],"Influence: customs traveled between neighbors.","boxes",True),
(1,"Portfolio Memories",["Look at our Weeks 6-8 works","Name the custom inside one work","Tell your partner where it shows"],"Portfolio: custom + where it shows.","map",False),
(2,"Moving Between Stations",["Walk, do not run","Sit at the whistle — one minute to settle","Bring only your team record sheet"],"Stations: walk, settle in one minute.","map",False),
(2,"Team Roles at Stations",["Reader: reads the card aloud","Scribe: writes the team's words","Speaker: reads the best answer aloud"],"Roles: reader, scribe, speaker.","map",True),
(2,"What a Good Team Answer Has",["The term word (pair, lens, step)","One true fact","One example from our lessons"],"Good answer: term + fact + example.","boxes",False),
(2,"Worked Example: Wayang by Lenses",["Medium: leather figures","Style: dalang moves and narrates","Symbol: shadow heroes fight evil · Context: Hindu epics"],"Wayang by lenses: see left.","lenses",False),
(2,"Worked Example: Feldman on Our Work",["Description: red costumes, fast dance","Analysis: dancers fill the center","Interpretation: it feels brave and joyful","Judgement: strong — the custom is clear"],"Feldman worked example: D, A, I, J.","feldman",False),
(2,"Common Mix-Ups",["Medium is not technique","Fiesta is not every festival","Interpretation is not Judgement","Fix the mix-up when you hear it"],"Mix-ups: medium/technique; fiesta/festival.","boxes",True),
(3,"Materials for the Map",["One big Manila paper for the class","One branch sheet per group","Markers — dark colors read best"],"Map materials: Manila paper, markers.","map",False),
(3,"Jobs in the Group",["Drawer: draws the branch","Writer: writes the labels (partner helps)","Presenter: speaks for 1-2 minutes","Checker: checks facts with the deck"],"Group jobs: draw, write, present, check.","map",True),
(3,"Check Your Branch",["Is every fact true?","Are there two connecting lines?","Is a word written on each line?"],"Branch check: true, connected, labeled.","map",False),
(3,"Presenting Our Branch",["Say the branch topic first","Read the connecting words aloud","Point at the center: how does it join the whole?"],"Present: topic, connections, center.","map",False),
(3,"The Whole Map, Together",["Five branches, one center","Our Term in Integrative Arts","Every group can explain one other branch"],"Whole map: five branches, one center.","map",False),
(3,"Reflection Choices",["Say it: oral reflection","Write it: three short lines","Draw it: a picture with a caption"],"Reflection: say, write, or draw.","map",True),
(3,"Sentence Starters",["One custom I learned is ...","It showed in the work when ...","It means ... to our people"],"Starters: custom / showed / means.","map",True),
(3,"Portfolio: What Goes Inside",["Our plan and drafts","The final work","Feldman evaluation + revision","This reflection"],"Portfolio: plan, drafts, work, reflection.","map",False),
(3,"Before the Exam: Rest and Review",["Review a little each day","Use the map photo in your portfolio","Sleep well the night before"],"Review: map photo, a little each day.","map",False),
]
for args in C: add_slide(args[0],args[1],args[2],args[3],args[4],bridge=args[5])
print("slides:",len(prs.slides.__iter__.__self__._sldIdLst))
prs.save(D+"/lesson-ppt.pptx")
