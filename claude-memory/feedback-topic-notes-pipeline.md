---
name: feedback-topic-notes-pipeline
description: "Akil values \"topic notes with past-paper questions after each section\" highly; use the topic-notes skill for any notes request"
metadata:
  node_type: memory
  type: feedback
  originSessionId: f50dac46-bf36-4e9a-96f5-f2d7a4b04297
  modified: 2026-12-12T07:19:42.589Z
---

On 2026-12-12, after the first Forces, Density and Pressure notes, Akil said they will use this a lot and that this pipeline (notes with questions) is one of the best things to do, and asked for it to be made reusable so the next one is faster.

**Why:** it is a recurring product for their tuition students.

**How to apply:** for any notes request, follow `.claude/skills/topic-notes/SKILL.md` (scaffold with `toolkit/topicnotes.py new`), matching `physics/forces_density_pressure/`. Past papers with mark schemes are local under `~/Projects/Tuition/<Subject>/<Level>/Past Papers/`. Improve the shared scripts and the skill when a new topic exposes a gap.
