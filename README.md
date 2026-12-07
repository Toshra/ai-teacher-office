# AI Teacher Office

An open-source system of AI agents with defined roles that turns a single topic or link into a complete, DepEd-aligned teaching package.

## What it does

The office works like a small teaching team. Each agent has a defined role and its own playbook:

- **Planning** — a planning meeting runs before every build, with each specialist contributing their expertise
- **ILAW lesson design** — lesson plans in the ILAW format (Intentions, Learning Experience, Assessment, Ways Forward)
- **Slide decks** — one deck per week, minimum 75 slides, one idea per slide with speaker notes
- **Assessment / TOS construction** — quizzes, summative tests, and term exams built on a 60-30-10 Table of Specifications (60% LOTS, 30% MOTS, 10% HOTS)
- **Video lessons** — one chaptered video per week, narrated in natural-teacher Taglish
- **Quality gating** — an independent checker whose Pass/Revise verdict is binding before anything is delivered
- **Records / library** — every gate-passed package is cataloged and shelved in an office library
- **Lesson testers** — a teacher-simulation and a student-simulation agent run each built package before the final verdict, so timing, readability, and answerability problems surface early

A finished package contains an ILAW lesson plan, a 75+ slide deck, a chaptered lesson video, formative quizzes, and summative assessments with answer keys and a TOS.

## What's inside

- **`office/`** — the system itself: agent playbooks, agent duties, subject roadmaps (Grade 7 MAPEH, Grade 8 Science, Grade 12 CSS), the ILAW template, the assessment-frameworks reference (TIMSS, PISA, SEA-PLM, NAT), Philippine references, and the build/gate scripts.
- **`packages/`** — the documents of the teaching packages the office has produced: ILAW plans, decks, exams, answer keys, student notes, and package indexes, organized per subject and week.

**Note:** lesson videos and other media files are excluded from this repo for size. Each package folder's index describes the complete package, including its video.

## About

Built by **Rhain Laurence P. Congayo**, a DepEd Teacher I in Bislig City, Surigao del Sur, Philippines, in his spare time outside teaching hours. The project is solo, self-funded, and non-commercial. Its outputs are made for real classroom use, and the workflows are shared so other Filipino teachers can adapt them to their own subjects and learners.
