#!/usr/bin/env python3
"""Tanghal deck builder — MAPEH 7 Term 3 Week 8: Production III (Finish, Trailer, Run-Through).
All text runs >=24pt. Notes on EVERY slide: SAY / ASK / POINT AT + WRITE THIS
+ NON-READER ROUTE; BISAYA BRIDGE lines where flagged. Original shape visuals only."""
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

NAVY = RGBColor(0x14, 0x2B, 0x4D); BG = RGBColor(0x10, 0x20, 0x36)
TEAL = RGBColor(0x0E, 0x7C, 0x86); GOLD = RGBColor(0xF2, 0xB8, 0x05)
WHITE = RGBColor(0xFF, 0xFF, 0xFF); LIGHT = RGBColor(0xDC, 0xE6, 0xF0)

prs = Presentation()
prs.slide_width = Inches(13.333); prs.slide_height = Inches(7.5)
BLANK = prs.slide_layouts[6]

S = []
def add(sess, title, bullets, vis, wt, bridge=False): S.append((sess, title, bullets, vis, wt, bridge))
add('WEEK 8','Production III: Finish, Trailer, Run-Through',['Week 7 revised our works. Week 8 finishes them', 'Finish the work · Make the trailer · Run the whole show', 'MAPEH 7 · Music and Arts · Term 3 · Week 8'],'FINISH · TRAILER · RUN','Production III — finish, trailer, run-through',True)
add('STANDARDS','Our Standards',['Content: The learners demonstrate understanding of the interrelationships among integrative Music and Arts of the Philippines and selected Southeast Asian countries.', 'Performance: The learners integrate their informed understanding of the customs and traditions of the Philippines and selected Southeast Asian countries using relevant conventional, contemporary, and/or emerging concepts, processes, and/or practices in Music and Arts.'],'TWO STANDARDS','Copy the two standards',True)
add('WEEK 8','Our Competency This Week',['Produce integrative creative works using relevant conventional, contemporary, and/or emerging concepts, processes, and/or practices in Music and Arts', '...showing an informed understanding of the customs and traditions of the Philippines and selected Southeast Asian countries', 'In short: FINISH the work — and let the tradition show inside it'],'FINISH THE WORK','Competency 5: produce integrative creative works',False)
add('REVIEW','Remember: Integrative Art',['Integrative art, also referred to as interdisciplinary art, is a form of artistic expression that blends two or more traditionally separate art forms to create a unified whole.', 'It can combine painting, sculpture, and architecture — or dance, music, and theater.'],'MANY ARTS, ONE WORK','Integrative art = 2+ art forms blended into one',False)
add('REVIEW','Our Four Lenses (Week 1)',['1 · Medium and materials — what is it made of?', '2 · Performance styles and techniques — how is it done?', '3 · Visual elements and symbolism — what do the designs mean?', '4 · Cultural and historical context — what beliefs and history are inside?'],'FOUR LENSES','Four lenses: medium · performance · meaning · context',False)
add('REVIEW',"Feldman's Four Steps (Week 5)",['1 Description — list what you see and hear', '2 Analysis — how the parts are arranged', '3 Interpretation — the meaning, from evidence', '4 Judgement — strengths, with support'],"FELDMAN'S STEPS",'Feldman: Describe · Analyze · Interpret · Judge',False)
add('REVIEW','The Three Finishing Layers (Week 7)',['LAYER 1: Music and sound — the sound of the tradition', 'LAYER 2: Costume colour and symbols — colours that mean something', 'LAYER 3: Movement polish — clean starts, stops, and lines', 'This week we FINISH all three layers in our works'],'THREE LAYERS','Finishing layers: sound · colour/symbols · movement',False)
add('REVIEW','Where We Are: The Term Road',['Weeks 1–4: we studied, researched, and planned', 'Week 5: we learned to judge fairly (Feldman)', 'Weeks 6–7: production — build, deepen, revise', 'Week 8 (now): Production III — finish, trailer, run-through. Week 9: the showcase!'],'TERM ROAD','W8 = finish + trailer + run-through; W9 = showcase',False)
add('WEEK 8','This Week in Three Moves',['MOVE 1 (S1): Final build — close the Week 7 fixes, finish, rehearse', 'MOVE 2 (S2): Trailer — plan and perform a live 60-second trailer', 'MOVE 3 (S3): Run-through — the whole show once, in showcase order'],'THREE MOVES','S1 finish · S2 trailer · S3 run-through',False)
add('WEEK 8','Words of the Week',['TRAILER: a short preview that shows the best parts of a work', "HOOK: the exciting first part that grabs the audience's attention", 'RUN-THROUGH: one full practice of the whole show, start to finish', 'TRANSITION: the move between one group ending and the next group starting'],'WORD WALL','Trailer · hook · run-through · transition',True)
add('SESSION 1','Session 1: Final Build and Rehearse',['Today: groups FINISH their works', 'First: close out the Week 7 revision fixes', 'Then: finish building, then rehearse the full piece', 'No new big parts this week — finish what we promised'],'FINAL BUILD','S1: close fixes · finish · rehearse',False)
add('SESSION 1','The Fix-First Rule',['FIRST: finish your Week 7 revision fixes', 'SECOND: finish building what your plan promised', 'THIRD: polish — starts, stops, transitions', 'New ideas go on the margin. Week 8 is for finishing.'],'FIX FIRST','Fix first, build second, polish third',True)
add('SESSION 1','Your Week 7 Decision Leads',['Your plan sheet holds your Week 7 revision decision', 'Teacher reads your fixes aloud — listen for your group', 'Fix 1 first. Fix 2 second. Both must CLOSE today', 'A fix is closed when a viewer can SEE or HEAR the change'],'DECISION LEADS','Close Fix 1, then Fix 2 — visibly',False)
add('SESSION 1','Finishing Means Complete',['A finished part works EVERY time, not just once', 'Costume stays on · sound maker does not break · steps are remembered', 'Test each part two times in a row', 'If it breaks on test two, it is not finished yet'],'COMPLETE = TWICE','Finished = it works two times in a row',False)
add('SESSION 1','Finish the Sound Layer',['Is the sound of your tradition IN the work?', 'Does it start and stop at the right moments?', 'Is it loud enough to hear — never loud enough to hurt?', 'Every member can say WHY the sound belongs to the tradition'],'SOUND: FINISHED?','Sound layer: in, timed, right level, explained',True)
add('SESSION 1','Finish the Colour and Symbols Layer',['Every colour on the work must MEAN something', "Every symbol must connect to your tradition's story", 'Hold the work far away: can a viewer see the symbols?', 'Too small to see = too small to count. Make it bigger.'],'COLOUR: FINISHED?','Symbols must be seen from far away',False)
add('SESSION 1','Finish the Movement Layer',['Clean STARTS: everyone begins together', 'Clean STOPS: everyone ends together, still', 'Lines straight · formations clear · no bumping or waiting', 'Polish until a new viewer can follow the story'],'MOVEMENT: FINISHED?','Movement: starts, stops, lines — clean',False)
add('SESSION 1','Transitions Inside Your Work',['A transition moves the work from one part to the next', 'Walk, turn, or freeze — never wander or stop and chat', 'The music or sound can COVER the transition', 'Practice each transition three times'],'SMOOTH MOVES','Transitions: walk/turn/freeze — never wander',True)
add('SESSION 1','Demo: A Clean Transition',['Watch the teacher: group ends, holds, exits in line', 'Next part enters on the sound cue', 'No gap, no noise, no running', 'Your turn: copy the demo with your group'],'WATCH THE DEMO','Demo: exit in line, enter on the cue',False)
add('SESSION 1','Safety and Process Rules',['Scissors closed, points down; tools stay at the table', 'Floor clear: bags under chairs, movement space empty', 'Sound: loud enough to hear, never to hurt', 'Stop signal: raised hand + FREEZE = tools down, bodies still'],'SAFE PRODUCTION','Safety: tools · floor · sound · freeze',False)
add('SESSION 1','Build Time: The Rules of the Floor',['Materials are ready at your table — no long lines', 'Voices at work level; music only when your turn comes', 'Teacher circulates: ask with a raised hand, keep building', 'Five-minute warning before clean-up — plan for it'],'WORK FLOOR','Build: materials ready, keep working',False)
add('SESSION 1','Final Build (22 Minutes)',['Minutes 1–10: close the Week 7 fixes', 'Minutes 11–18: finish building the promised parts', 'Minutes 19–22: quick test — run each finished part twice', 'Time keeper: call the minutes out loud for your group'],'BUILD CLOCK','Build: fixes, then parts, then test twice',False)
add('SESSION 1','Full Rehearsal: Run It Once',['Run the FULL piece once, start to finish, no stopping', 'Time keeper times the run — tell the teacher the time', 'Where did it break? That spot gets the polish minutes', 'End together, hold the ending, bow together'],'FULL RUN S1','Rehearse: full piece, timed, no stopping',False)
add('SESSION 1','Polish the Break Spot',['Every group has ONE break spot from the rehearsal', 'Polish ONLY that spot: five slow tries, then two full-speed tries', 'Do not polish what already works — time is short', 'Break spot fixed? Run the full piece one last time'],'BREAK SPOT','Polish the break spot: 5 slow + 2 full',False)
add('SESSION 1','Viewer Test: The Tradition Check',['Watch your work like a NEW viewer', 'Can the viewer SEE your tradition? HEAR your tradition?', 'Point at three places where the tradition shows', 'Fewer than three? Use the last minutes there'],'TRADITION CHECK','Tradition must show in 3 places',True)
add('SESSION 1','Clean-Up Is Part of Production',['Tools counted and returned', 'Materials stored flat and dry for Session 2', 'Floor swept of scraps — the next class thanks you', 'A real production team leaves a clean stage'],'CLEAN STAGE','Clean-up is part of the work',False)
add('SESSION 1','Quick Fire: Finishing',['Fix-first means…? Close the Week 7 fixes first!', 'Finished means…? It works two times in a row!', 'A transition must never be…? Wandering and chatting!', 'The tradition must show in how many places? Three!'],'QUICK FIRE','Quick fire: fix-first · twice · transitions',False)
add('SESSION 1','Exit Check — Session 1',['1 · Name one thing your group FINISHED today', '2 · Name one thing that is still left to do', 'Say it to your teacher, or write it with your partner', 'Score 0–2 · practice only — not graded'],'EXIT CHECK S1','Exit S1: one finished + one left',False)
add('SESSION 2','Session 2: Build the Trailer',['Today: each group makes a TRAILER for its work', 'A trailer is LIVE — we perform it, no devices needed', 'First we learn what a trailer does', 'Then we plan it, rehearse it, and show it'],'TRAILER DAY','S2: learn · plan · rehearse · show the trailer',False)
add('SESSION 2','What Is a Trailer?',['A trailer is a SHORT PREVIEW of a work', 'It shows the BEST PARTS only', 'It makes people WANT to watch the full work', 'Our trailers are 60 seconds — one minute only'],'60-SECOND PREVIEW','Trailer = short preview of the best parts',True)
add('SESSION 2','The Three Trailer Rules',['RULE 1: Show the BEST parts — not all the parts', 'RULE 2: HOOK the audience in the first seconds', 'RULE 3: Do NOT tell the whole story — hide the ending!', 'A trailer that shows everything leaves nothing to watch'],'3 TRAILER RULES','Rules: best parts · hook · hide the ending',True)
add('SESSION 2','The Hook',['The hook is the exciting FIRST part of the trailer', "It grabs the audience's attention right away", 'A strong sound, a big movement, a surprising picture', 'If the first 15 seconds are boring, the audience is lost'],'THE HOOK','Hook = exciting first part, grabs attention',True)
add('SESSION 2','The Four Trailer Parts',['PART 1 (0–15 s): THE HOOK — grab attention', 'PART 2 (15–30 s): BEST MOMENT 1 — a star moment', 'PART 3 (30–45 s): BEST MOMENT 2 — the tradition moment', 'PART 4 (45–60 s): TITLE + INVITATION — say the title, invite them'],'4 PARTS × 15s','Trailer: hook · best 1 · best 2 · title+invite',False)
add('SESSION 2','Part 1: The Hook (0–15 Seconds)',['Start with your STRONGEST sound or movement', 'Everyone in position BEFORE the start signal', 'No slow walking-in, no fixing costumes first', "The hook shouts: 'Watch us!' — without words"],'HOOK FIRST','Part 1: strongest start, no slow walk-in',False)
add('SESSION 2','Part 2: Best Moment 1 (15–30 Seconds)',['Choose the moment your group does BEST', 'Short and clean — the best 15 seconds only', 'End the moment cleanly before Part 3 begins', 'If a moment is long, show only its best part'],'BEST MOMENT 1','Part 2: your best moment, best part only',False)
add('SESSION 2','Part 3: The Tradition Moment (30–45 Seconds)',['Show the moment where your CUSTOM or TRADITION shines', 'The sound, symbol, or story part of your work', 'This part tells the audience WHAT the work honours', 'Choose it with the four lenses: context lens leads here'],'TRADITION MOMENT','Part 3: the moment the tradition shines',True)
add('SESSION 2','Part 4: Title + Invitation (45–60 Seconds)',['STEP FORWARD together · say the TITLE loud and clear', "Then INVITE: 'Watch our show in Week 9!'", 'Smile, hold still for two counts, bow together', 'The title is the last thing the audience hears — make it strong'],'TITLE + INVITE','Part 4: title loud, invite, bow',False)
add('SESSION 2','What a Trailer Must NOT Do',['Do NOT show the ending of your work', 'Do NOT show every part — only the best parts', 'Do NOT explain everything — leave a question open', 'Do NOT run over 60 seconds — the timer rules'],'NEVER IN A TRAILER','Never: ending · everything · overtime',False)
add('SESSION 2',"Demo: The Teacher's Trailer",['Watch the teacher perform a live 60-second trailer', 'Class times it — hands up at 15, 30, 45, 60 seconds', 'After: name the four parts you saw, in order', 'Mistakes in the demo are free lessons — watch for them'],'WATCH THE DEMO','Demo trailer: time it, name the parts',False)
add('SESSION 2','The Trailer Plan Sheet',['One sheet per group — pictures lead, words follow', 'Four boxes: HOOK · BEST 1 · BEST 2/TRADITION · TITLE+INVITE', 'Plan ORALLY first: say each part aloud as a group', 'Then mark or write the plan with your partner or scribe'],'PLAN SHEET','Plan sheet: say it first, then mark it',True)
add('SESSION 2','Choose Your Best Moments',["List your work's moments aloud — all of them", 'Vote: which TWO moments are the strongest?', 'One of the two MUST be the tradition moment', 'The hook can be the start of your strongest moment'],'CHOOSE TOGETHER','Choose: 2 best moments, 1 = tradition',False)
add('SESSION 2','Roles That Need No Reading',['ANNOUNCER: says the title and the invitation', 'TIME KEEPER: watches the clock, calls the parts', 'STAR PERFORMERS: perform the hook and best moments', 'Every role matters. No role needs silent reading.'],'ORAL-FIRST ROLES','Roles: announcer · time keeper · performers',False)
add('SESSION 2','Rehearse the Trailer (Timer On!)',['Run 1: walk it slowly, part by part', 'Run 2: full speed with the timer — did you hit 60?', 'Too long? Cut the weakest moment — never the hook or title', 'Run 3: full speed again — finish inside 60 seconds'],'TIMER ON','Rehearse: slow · timed · cut · timed',False)
add('SESSION 2','Quick Showings',['Two volunteer groups show their trailers', 'Audience: watch quietly, applaud at the end', 'After each: friendly feedback (next slides)', 'Showing early is brave — thank the volunteers'],'QUICK SHOWINGS','Quick showings: watch, applaud, thank',False)
add('SESSION 2','Friendly Feedback: Strength + Wish',["ONE STRENGTH: 'Your hook was strong because…'", "ONE WISH: 'I wish the title was louder because…'", 'Kind, true, useful — the Week 7 feedback rules still rule', 'Feedback is about the TRAILER, not the whole work'],'STRENGTH + WISH','Feedback: one strength + one wish',True)
add('SESSION 2','Fix the Trailer Now',['Use the wish: one small fix, made right away', 'Louder title? Shorter moment 2? Stronger hook?', 'Re-run the fixed part once', 'A fixed trailer is a finished trailer'],'FIX IT NOW','One wish, one fix, one re-run',False)
add('SESSION 2','Quick Fire: Trailers',['A trailer shows…? The best parts only!', 'The hook is…? The exciting first part!', 'A trailer must never show…? The ending!', 'The title comes in which part? Part 4!'],'QUICK FIRE','Quick fire: best parts · hook · ending · title',False)
add('SESSION 2','Exit Check — Session 2',['1 · Say the four trailer parts in order', '2 · Say one thing a trailer must NEVER do', 'Say it, or write it with your partner', 'Score 0–2 · practice only — not graded'],'EXIT CHECK S2','Exit S2: 4 parts in order + never-do',False)
add('SESSION 3','Session 3: Full Run-Through',['Today: the WHOLE show runs once, start to finish', 'Every group performs its FULL work in showcase order', 'We practice transitions and audience behavior', 'End: final fix list + works stored display-ready'],'RUN-THROUGH DAY','S3: full show, in order, timed',False)
add('SESSION 3','What Is a Run-Through?',['A run-through is ONE full practice of the whole show', 'Every group performs — no group is skipped', 'It runs in SHOWCASE ORDER, like the real Week 9 show', 'We do not stop and restart — we keep going, like a real show'],'ONE FULL PRACTICE','Run-through = whole show once, no restarts',True)
add('SESSION 3','Showcase Order',['The order groups perform in Week 9 — posted on the picture card', "Find your group's number NOW", 'The group AFTER you is your neighbour — know who they are', 'Next group waits READY at the side, costumes on'],'SHOWCASE ORDER','Know your number and your neighbour',False)
add('SESSION 3','The Transition Routine',['STEP 1: performing group finishes, bows, exits in line', 'STEP 2: next group enters and sets up — fast and quiet', 'STEP 3: audience applauds, then SILENCE = start signal', 'Target: under one minute between groups'],'3-STEP TRANSITION','Transition: exit · enter/set · applaud-silence-start',True)
add('SESSION 3','Audience Behavior',['WATCH quietly — eyes on the performers', 'NO walking through the performance space', 'NO talking over the music or the announcer', "APPLAUSE at the end of every group's work — always"],'GOOD AUDIENCE','Audience: watch · no walking · applaud',False)
add('SESSION 3','Why Audience Behavior Matters',['Performers do their best when the audience helps', "Noise and walking STEAL the audience's attention", 'In Week 9, guests will watch how our class behaves', 'A good audience is part of a good show'],'AUDIENCE = PART OF SHOW','Good audience helps every performer',True)
add('SESSION 3','Timing the Run-Through',["Teacher times EVERY group's full work", 'Your time is written on the run-through sheet', "Too long? Week 9's fix is to cut, not to rush", 'Rushing breaks polish — cutting keeps it'],'TIMED RUNS','Every work timed; cut, never rush',False)
add('SESSION 3','Before the First Group',['Works and costumes checked — everything in place', 'Announcer ready · time keeper ready · order card posted', 'One deep breath together as a class', 'From here, we run it like the real show'],'READY?','Check: works · announcer · order · breath',False)
add('SESSION 3','During the Run-Through',['Performing group: give the work your best, start to finish', 'Waiting groups: watch as audience — learn from every group', 'Teacher notes breaks, timing, and transition problems', 'No coaching from the seats — let the group perform'],'RUN IT','During: perform · watch · no coaching',False)
add('SESSION 3','If Something Goes Wrong',['A prop falls? Keep going — pick it up in the next move', 'A step is forgotten? The group covers — keep the music going', 'NEVER stop the whole work and start again', 'Real shows keep going. So do we.'],'KEEP GOING','Mistakes: cover and keep going',False)
add('SESSION 3','Between Groups: The Minute',['Exiting group: bow, exit in line, clear the space fully', 'Entering group: enter on the applause, set up fast', 'Audience: applaud, then silence for the start', "Teacher calls the next group's title when the space is ready"],'THE MINUTE','Between groups: clear · set · silence',False)
add('SESSION 3','After the Run-Through',['Well done, class — the whole show ran once!', 'Every group now knows: its time, its break spots, its order', 'This is exactly what Week 9 will feel like', 'What remains: only SMALL fixes — next slides'],'SHOW RAN ONCE','Run done: time · breaks · order known',False)
add('SESSION 3','The Final Fix List',['Each group records its FINAL FIX LIST — three lines only', 'FIX 1 · FIX 2 · WHERE OUR WORK IS STORED', 'Fixes must be SMALL and FINISHABLE on Week 9 morning', 'No new big parts. The show is built. We only polish now.'],'FINAL FIX LIST','Final fixes: small, finishable, recorded',True)
add('SESSION 3','Good Fix vs Bad Fix (Week 9)',["GOOD: 'Say the title louder' · 'Tape the loose symbol edge'", "GOOD: 'Start the drum two counts earlier'", "BAD: 'Add a new dance part' · 'Change the whole ending'", 'A good Week 9 fix takes minutes, not a session'],'FIX IT CLEARLY','Good fix = minutes, not a session',False)
add('SESSION 3','Store It Display-Ready',['Works stored flat, dry, and labelled with the group name', 'Costumes folded · sound makers in the group box', 'Trailer plan sheet + final fix list ON TOP of the box', 'Week 9 starts fast when Week 8 ends tidy'],'DISPLAY-READY','Store: flat, dry, labelled, sheets on top',False)
add('SESSION 3',"Week 9 Preview: It's Showtime",["Week 9: the SHOWCASE — 'It's Showtime'", 'Guests watch · groups perform in showcase order', 'Trailers open the show — your 60 seconds of fame', 'Bring your best audience behavior AND your best performance'],'WEEK 9: SHOWCASE','W9: showcase — trailers open the show',False)
add('SESSION 3','Feldman Eyes on the Run-Through',['Use Feldman on the whole run-through, quickly:', 'Describe: what did the audience see and hear?', "Judge: what is our show's biggest strength — with evidence?", 'Say it to your partner in two sentences'],'FELDMAN ON THE SHOW','Feldman: describe the show, judge with evidence',False)
add('SESSION 3','Quick Fire: Run-Through',['A run-through is…? The whole show once, no restarts!', 'Silence after applause means…? Start!', 'A prop falls — what do we do? Keep going!', 'Week 9 fixes must be…? Small and finishable!'],'QUICK FIRE','Quick fire: run-through rules',False)
add('SESSION 3','Week 8 Synthesis',['We FINISHED our works — fixes closed, layers complete', 'We built live 60-second trailers with a hook and a title', 'We ran the WHOLE show once, in order, with transitions', 'That is Competency 5: produced, finished, show-ready'],'SYNTHESIS','Synthesis: finish · trailer · run-through',False)
add('SESSION 3','Exit Check — Session 3',["1 · Name your group's FINAL FIX for Week 9", "2 · Say WHERE your group's work is stored", 'Say it, or write it with your partner', 'Score 0–2 · practice only — not graded'],'EXIT CHECK S3','Exit S3: final fix + storage place',False)
add('SESSION 3','Salamat, Class!',['Thank you for finishing, performing, and helping each other', 'Keep your trailer plan sheet and final fix list safe', "See you in Week 9 — It's Showtime!", 'Padayon! Keep going!'],'SALAMAT','Salamat — see you at the showcase',True)
add('SESSION 1','Sound Check Drill',['Stand behind your work — eyes closed, just LISTEN', 'Can you hear the tradition with eyes closed?', 'If not, the sound layer is not finished', 'Open your eyes: fix the sound first'],'EYES-CLOSED TEST','Eyes closed: can you hear the tradition?',False)
add('SESSION 1','Freeze Polish Drill',['Teacher claps the beat — group freezes on the signal', 'Start together on count 1 · stop together on count 8', 'Try it twice: messy first, polished second', 'Feel the difference? That difference is polish'],'FREEZE DRILL','Drill: start together, freeze together',False)
add('SESSION 1','Materials Audit',['List what your work still needs — honestly', 'Can it be found, borrowed, or improvised locally?', 'Expensive is not better; fitting the tradition is better', 'Tell the teacher TODAY if something is impossible'],'MATERIALS AUDIT','Audit: need it · find it · improvise it',False)
add('SESSION 1','Rehearsal Manners',['When another group performs, we watch with respect', 'No talking over their music; no walking through their space', 'Applause at the end — always', 'We are one class of producers, not rivals'],'RESPECT THE FLOOR','Rehearsal manners: watch, respect, applaud',False)
add('SESSION 1','Session 1 Wrap',['Today we closed the Week 7 fixes and finished building', 'We rehearsed the full piece, timed', 'Keep the work safe and stored', 'Session 2: we sell the show — with a trailer'],'WRAP S1','Wrap S1: finished + rehearsed',False)
add('SESSION 2','Trailer or Whole Story?',["'We show the ending so they know it is good.' — TRAILER? NO!", "'We show our two best moments and hide the rest.' — YES!", "'We start with our strongest drum beat.' — YES, the hook!", "'We talk for 50 seconds about our plan.' — NO! Show, don't talk!"],'TRAILER? YES OR NO','Judge: best parts + hook = trailer',False)
add('SESSION 2','Sentence Starters for the Invitation',["'Our work is called…' (say the title)", "'It honours the tradition of…'", "'Watch us in Week 9 — you will see…' (name ONE best thing)", 'Keep it short, loud, and smiling'],'STARTERS','Starters: title · tradition · one best thing',True)
add('SESSION 2','Timing Game: 15-Second Parts',['Teacher claps every 15 seconds: clap — clap — clap — done', 'Groups mime their four parts to the claps', 'Too much in one part? Move it or cut it', 'The claps do not wait — the trailer must fit'],'15-SECOND GAME','Game: four parts, four claps',False)
add('SESSION 2','Hook Hunt',["Watch three groups' first 15 seconds only", 'Which hook grabbed you most? Why?', 'Was it the sound, the movement, or the picture?', 'Borrow the IDEA (not the moment) to strengthen your hook'],'HOOK HUNT','Hunt: which hook grabs, and why?',False)
add('SESSION 2','Session 2 Wrap',['Trailers planned on the sheet, rehearsed with the timer', 'Two trailers shown; feedback given kindly', 'Every trailer ends with the title + invitation', 'Session 3: the whole show runs — trailers ready'],'WRAP S2','Wrap S2: trailers built and shown',False)
add('SESSION 3','Transition Practice Pairs',['Pair up with your NEIGHBOUR group in the order', 'Practice: you exit, they enter — three times', 'Under one minute? Do it once more, smiling', 'Smooth neighbours = a smooth show'],'NEIGHBOUR PRACTICE','Practice transitions with your neighbour',False)
add('SESSION 3','Announcer Practice',["Announcer says: the group name + the work's title", 'Loud, slow, smiling — the audience must hear every word', 'Practice twice: once seated, once standing', 'No reading needed: titles are memorized, not read'],'ANNOUNCE IT','Announcer: loud, slow, smiling, memorized',True)
add('SESSION 3','Fix-First Rule (Week 9 Edition)',['Week 9 morning: final fix list ONLY', 'Fix 1, then Fix 2 — then STOP building', 'Costumes on, works ready, audience seats set', 'Then: relax and enjoy your own show'],'W9 FIX-FIRST','W9: fix list only, then stop',False)
add('SESSION 3','Celebrate the Finish',["Name one group's work that truly FINISHED this week", 'Applause for them — and for everyone who helped', 'Eight weeks: studied, planned, built, revised, finished', 'Next week, the audience sees it all'],'CELEBRATE','Celebrate: the works are finished',True)
add('SESSION 3','You Are Show-Ready',['You can finish a work to a plan and a deadline', 'You can sell your work with a 60-second trailer', 'You can run a whole show with transitions and respect', 'Bring your plan sheet, trailer sheet, and fix list to Week 9'],'SHOW-READY','I can finish, present, and run a show',False)
add('SESSION 3','Bring to Week 9',["Your group's work — stored display-ready", 'Trailer plan sheet + final fix list', 'Your costume and sound makers, in the group box', 'Your best audience behavior — and your loudest applause'],'BRING LIST','Bring: work · sheets · box · behaviour',False)

assert len(S) >= 75, len(S)

def textbox(sl, x, y, w, h, text, size, color=WHITE, bold=False, align=PP_ALIGN.LEFT):
    tb = sl.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame; tf.word_wrap = True
    p = tf.paragraphs[0]; p.text = text; p.alignment = align
    for r in p.runs: r.font.size = Pt(size); r.font.bold = bold; r.font.color.rgb = color; r.font.name = "Calibri"
    return tb

def notes_for(sess, title, bullets, wt, bridge):
    say = f"SAY: Teach the slide in simple words, slowly. Key line: {bullets[0]}"
    ask = "ASK: Ask one pair to answer aloud; accept Bisaya or Taglish answers, then bridge to the English term."
    point = f"POINT AT: Point at the visual panel ({title}) while you say the key line."
    n = f"{say}\n{ask}\n{point}\nWRITE THIS: {wt}\nNON-READER ROUTE: Teacher reads all instructions and choices aloud; learners may answer orally or through their standing pair partner (partner reads/scribes). No step on this slide requires silent reading."
    if bridge: n += "\nBISAYA BRIDGE: Pause here. Explain the hard idea in Bisaya in one or two short sentences, give a local example, then return to the English term on the slide."
    return n

for i, (sess, title, bullets, vis, wt, bridge) in enumerate(S):
    sl = prs.slides.add_slide(BLANK)
    bg = sl.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
    bg.fill.solid(); bg.fill.fore_color.rgb = BG; bg.line.fill.background(); bg.shadow.inherit = False
    textbox(sl, 0.5, 0.25, 9.5, 0.5, f"{sess} · MAPEH 7 · WEEK 8", 24, GOLD, True)
    textbox(sl, 11.0, 0.25, 1.8, 0.5, f"{i+1} / {len(S)}", 24, LIGHT, False, PP_ALIGN.RIGHT)
    textbox(sl, 0.5, 0.85, 12.3, 1.1, title, 40, WHITE, True)
    import math as _m
    full = (title == "Our Standards")
    y = 2.05
    for b in bullets:
        wch = 118 if full else 54
        lines = max(1, _m.ceil(len(b) / wch))
        textbox(sl, 0.7, y, 12.3 if full else 8.6, lines * 0.44 + 0.1, "• " + b, 24, LIGHT)
        y += lines * 0.44 + 0.24
    if full:
        panel = sl.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.5), Inches(6.1), Inches(12.33), Inches(0.14))
        panel.fill.solid(); panel.fill.fore_color.rgb = TEAL; panel.line.fill.background(); panel.shadow.inherit = False
        panel = sl.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(-5), Inches(-5), Inches(0.1), Inches(0.1))
    else:
        panel = sl.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(9.6), Inches(2.0), Inches(3.2), Inches(3.4))
    panel.fill.solid(); panel.fill.fore_color.rgb = TEAL; panel.line.fill.background(); panel.shadow.inherit = False
    tf = panel.text_frame; tf.word_wrap = True
    p = tf.paragraphs[0]; p.text = vis; p.alignment = PP_ALIGN.CENTER
    for r in p.runs: r.font.size = Pt(24); r.font.bold = True; r.font.color.rgb = WHITE; r.font.name = "Calibri"
    strip = sl.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.5), Inches(6.55), Inches(12.33), Inches(0.62))
    strip.fill.solid(); strip.fill.fore_color.rgb = GOLD; strip.line.fill.background(); strip.shadow.inherit = False
    tf = strip.text_frame; tf.word_wrap = True
    p = tf.paragraphs[0]; p.text = "WRITE THIS: " + wt; p.alignment = PP_ALIGN.LEFT
    for r in p.runs: r.font.size = Pt(24); r.font.bold = True; r.font.color.rgb = NAVY; r.font.name = "Calibri"
    sl.notes_slide.notes_text_frame.text = notes_for(sess, title, bullets, wt, bridge)

prs.save("lesson-ppt.pptx")
print("slides:", len(S))
