# Office Live Status — how the 3D office board stays TRUE

Written 2026-12-03, after the teacher caught the office floor showing agents
"playing pickleball" while real builds were running. Root cause: the space
renders from its own saved data (agent statuses + task board), and nobody was
writing the real work state into it. The board is now driven from chat.

**Rule: the board is a mirror, not a simulation.** desciple updates it at every
dispatch, handoff, gate verdict, and completion — in the same turn the real
event happens. Recreation (pickleball, coffee breaks) may only ever show for an
agent whose saved status is `idle` AND who has no queued/working task.

## Where the state lives

- Artifact: **ai-office-with-omniroute** ("AI Teacher Office")
- Read everything: action `getoffice` (goal, agents, tasks, brain folders,
  approvals, lessons, handoffs, checks)
- Local mirror of the last write: `office-status.json` in this folder
  (convenience copy only — the artifact is the source of truth)

Agent ids (stable): desciple 5 · Ilaw 6 · Tanghal 7 · Tanong 8 · Sukat 9 ·
Siyasat 10 · Tala 11 · Lente 12 · Bata 13 · Guro 14

Roster is 10 since 2026-12-03 (teacher's decision): Guro (Teacher Tester)
and Bata (Student Tester) — the lesson testers — were added via the
`addagent` action. They simulate-test built packages before Siyasat's
final verdict and file simulation reports to desciple + Siyasat; their
red flags must be fixed by the maker or explicitly accepted by the
teacher, never silently passed. Playbooks:
`playbooks/guro-playbook.md`, `playbooks/bata-playbook.md`; duties study
§§8–9. Seeded first tasks: Week 9 package backtests (tasks 24/25) and
standing Week 10 + Week 11 gate duty (tasks 26/23), all working at
progress 20 (planned).

## The update procedure (artifact.invoke_action on the slug above)

### On dispatch of real work
1. `addtask` — title = the work item, `agent_id` = the maker, `scope` =
   "Package" for a multi-output package, "Single" otherwise; `detail` = what
   "done" means for this item.
2. `updatetask` — set the new task's `status` to "working" (tasks are created
   as "queued").
3. `updateagent` — set the maker's `status` to "working".
4. For a package: also `addtask` the package itself (assignee desciple,
   scope "Package") and set it "working"; desciple stays "working" while any
   package he coordinates is open.

### On handoff (maker → Siyasat, Siyasat → desciple, etc.)
- `updatetask` — set the task's `agent_id` to the receiver and add a
  `handoff_note` saying what was handed over and its state.

### On a Siyasat gate verdict
- PASS → the maker's task goes `updatetask` status "done" (note the verdict
  in `handoff_note`).
- REVISE → task stays "working", `handoff_note` records the corrections owed;
  the maker stays "working".

### Handoffs are recorded events (added 2026-12-03, teacher's order)

Every real pass of work from one agent to another is ALSO written as a
handoff record — the `updatetask` reassign above stays, and this is the
visible trail on top of it. The Agent Communication feed renders each record
dated as "Giver → Receiver: item", and the floor header's "Last handoff"
strip always shows the newest record. No handoff is complete until the
board shows it.

- `addhandoff` — fields: `from_agent_id`, `to_agent_id`, `item` (what was
  passed, e.g. "Week 2 ILAW plan handed off"), `note` (optional state/detail),
  `occurred_at` (ISO timestamp of the real pass; pass it explicitly when
  backfilling, otherwise it defaults to the write time).
- Write one at every pass: desciple → maker (assignment), maker → maker
  (plan → deck → video chain), maker → Siyasat (submission for the gate),
  Siyasat → desciple (verdict handed back).
- `deletehandoff` exists for cleanup of test records only.

### Checks are recorded events (added 2026-12-03, teacher's order)

Siyasat's gate work and desciple's independent verifications are named,
visible records — never just a status flip. The Quality Checks panel lists
recent checks with a stage/verdict badge and the verdict's substance; the
feed carries the verdict entry with its detail. While a check is in stage
"running", the checker's floor bubble and sidebar line read
"Checking: <name>" ("Verifying: <name>" for desciple) and their ring/bar
shows the check's stored progress instead of the task value.

- `addcheck` — fields: `checker_agent_id` (Siyasat 10, or desciple 5 when
  he independently verifies), `name` (e.g. "Week 2 video gate (scripted)"),
  `target` (what is being checked), `verdict_detail` (running status note),
  `progress`, `occurred_at`. Stage starts "listed" (progress 20); a
  progress >20 starts it at "running".
- Check progress convention: listed 20 · running 50 · verdict 100.
- `updatecheck` — when the check starts: stage "running", progress 50.
  When the verdict lands: `verdict` ("pass" | "revise") + `verdict_detail`
  WITH substance — what was checked, the counts (items recounted, frames
  analyzed, fails), and for REVISE the specific failed items. Recording a
  verdict moves the stage to "verdict" and progress to 100. A bare "done"
  is not a verdict.
- Write the check at the moment it starts and the verdict at the moment it
  lands — same standing rule as dispatches: no check is complete until the
  board shows it.
- `deletecheck` exists for cleanup of test records only.

Seeded 2026-12-03 (~13:40 PST) from the build records: 11 Week 2 handoffs
(planning assignment → Ilaw's plan → Tanghal/Tanong/Sukat → Lente → each
maker's submission to Siyasat → Siyasat's verdict back to desciple) and 6
checks — Siyasat's Week 2 ILAW format audit, deck audit, quiz + summative
recount, and scripted video gate (all PASS with substance, from
`science8-term3-week2/package-index.md` + the gate JSON), desciple's
Week 1 episode gate re-run (PASS, zero fails, 69,768 frames, 2026-12-02),
and one genuinely running check: Siyasat's "Week 8 package gate"
(progress 50 — scripted video gate already PASS, 55,916 frames; document
audits + package verdict not yet recorded, no Week 8 package index yet).

### On completion of a package / program step
1. Package task → "done".
2. Any agent with no remaining queued/working task → `updateagent` status
   "idle". Only then may the floor show them on a break.
3. `setgoal` — refresh the goal `detail` with the new progress count
   (e.g. "2 of 11 weeks complete") whenever a week lands.

### Per-agent progress bars (added 2026-12-03, teacher's order)

Each agent's floor nameplate and sidebar row show a progress bar for their
current working task. The bar reads a real `progress` value (0–100) stored on
the task itself — set via `updatetask` at the same moments as every other
board write. It is NEVER simulated, animated upward, or estimated by the
space: if nobody wrote it, it shows the last written value.

Stage → % convention (per task, set by desciple at each write):

| Stage | % | Meaning |
|---|---|---|
| queued / not started | 0 | On the board, no work begun |
| planned | 20 | Scope split + Siyasat's quality criteria set in the planning meeting |
| drafted | 40 | Components / first full draft exist (e.g. narration + scenes; audit framework assembled) |
| built | 60 | Deliverable complete, maker self-checks pass |
| checked | 80 | Cross-checks complete; awaiting the Siyasat gate |
| gate-passed | 100 | Siyasat PASS recorded → task marked done at the same write |

Per-agent seeding basis (Week 2, from the package index + folder state at
2026-12-03 ~09:47 PST; values written to the board via `updatetask` and
verified by a `getoffice` re-read): Ilaw 80 (ILAW built, format-verified,
cross-checked) · Tanghal 80 (78-slide deck built, font/notes audits pass,
cross-checked) · Tanong 80 (quiz built, 6/3/1 recounted, keys verified) ·
Sukat 80 (summative built, 15/7/3 recounted, TOS matched) · Lente 60 (all 45
segments synthesized, Whisper-verified and rendered — `segs/`, `captions.srt`,
segment map on disk; final episode assembly + scripted gate outstanding) ·
Siyasat 40 (criteria set, document audits assembled; scripted video gate +
verdict wait on the final render) · desciple 60 (package: all documents
built, video + gate outstanding) · Tala 20 (Week 1 shelved; Week 2 shelving
waits on the gate). Week 1 package task = 100 (done); Weeks 3–11 queued
task = 0.

Implementation note: tasks carry a nullable `progress` column (0–100, added
2026-12-03) settable via `updatetask`; each agent's bar (floor Agent Activity
list, agent detail panel, §01 agent cards) shows the stored value of their
most recently updated working task, falling back to status (queued 0 /
working 50 / done 100) only when no value has been written yet.

### Counters (derived by the space from the data — never hand-set)
- ACTIVE AGENTS = agents with status "working" (x/10)
- RUNNING TASKS = tasks "working" · COMPLETED = tasks "done"
- PROGRESS % follows the goal/tasks

## Current seeded state (2026-12-03, ~09:15 PST)

Goal: "Finish 11 weekly lesson plan for grade 8 science term 3" — detail
records 1 of 11 weeks complete, Weeks 2–11 program running.

| Task id | Item | Assignee | Status |
|---|---|---|---|
| 4 | Week 1 package: Typhoons | desciple | done |
| 7 | Week 2 package: Typhoons (part 2) | desciple | working |
| 2 | Week 2 — ILAW lesson plan | Ilaw | working |
| 5 | Week 2 — PPT deck (75+ slides) | Tanghal | working |
| 6 | Week 2 — formative quiz | Tanong | working |
| 3 | Week 2 — summative test + TOS | Sukat | working |
| 1 | Week 2 — video lesson episode | Lente | working |
| 10 | Week 2 — Siyasat quality gate | Siyasat | working |
| 9 | Office Library — shelve Term 3 packages | Tala | working |
| 8 | Weeks 3–11 packages (queued) | desciple | queued |

All 8 agents: status "working".

## Honest limits

- Updates happen at the moments desciple writes them (dispatch, handoff,
  verdict, completion) — it is a truthful board at every write, not a
  second-by-second live stream of the build internals.
- If a build is running in chat but nobody wrote the dispatch to the board,
  the floor cannot know. The dispatch write is part of dispatching, not an
  afterthought: no dispatch is complete until the board shows it.
