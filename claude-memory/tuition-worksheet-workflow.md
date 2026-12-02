---
name: tuition-worksheet-workflow
description: Akil Chem Tuitions worksheet-to-Q&A-PDF workflow lives in /Users/akil/Projects/Tuition Workflows (toolkit, skill, CLAUDE.md)
metadata:
  type: project
---

Worksheet/past-paper -> "questions only" + "questions with answers directly below" PDFs (Gill Sans, footer "© Akil Chem Tuitions | +255 783 845 395" every page, handwritten-style blue-ink drawings, MCQ then structured per topic).

Everything is in /Users/akil/Projects/Tuition Workflows: CLAUDE.md (rules), toolkit/ (intake.py, build.py, ink.py, mech.py, render.py), chemistry/organic/ (topic files), skill at .claude/skills/worksheet-qa/SKILL.md. Build: `python3 toolkit/build.py chemistry/organic`.

**Why:** Akil will reuse this a lot; chats lose the pipeline otherwise.
**How to apply:** for any new worksheet, open that folder and follow the skill; flag own-knowledge answers.
