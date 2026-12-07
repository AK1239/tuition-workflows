---
name: worksheet-marking
description: Mark a student's handwritten worksheet (photos/scans) for Akil Chem Tuitions — red ticks/crosses and handwritten comments drawn on the student's own photo, per-question marking notes, corrections and model answers, a score per question, in a "Marked" PDF. Use when Akil sends photos or a PDF of a student's work and asks to mark, check, grade or correct it.
---

# worksheet-marking

Read CLAUDE.md first (footer, Gill Sans, own-answer flagging).
All shared code is in `toolkit/marking.py` (its docstring shows a complete job). Never copy helpers into a job
script: fix or extend the module. Working example: `marking/alkenes/build_marking.py`.
(Other jobs under marking/ predate the module: read them for marking style only, do not copy their code.)

## Procedure
1. **Set up** `marking/<name>/build_marking.py` and `photos/` (student photos, p1.jpg ...). `job = Job(__file__)`.
2. **Know the right answers first**: official mark scheme if supplied, else find the real CAIE paper/MS
   online, else own knowledge. Work every MCQ out yourself. Flag own-knowledge answers to Akil.
3. **Read the student's photos** (look at each image, zoom crops). Decide per part: correct / wrong / missing.
4. **Annotate** with `job.annotate(photo, box, marks, name)` (coordinates in photo pixels; sizes follow the photo
   width; `flat=True` evens out phone shadows). Open the result and adjust until ticks sit beside the right line
   and nothing covers the student's writing.
5. **Question images**: `job.crop_page(...)` or `job.crop_pdf(...)`.
6. **Blocks**: `block(label, source, score, qimg(...), stu(img), [ok(..), no(..), tip(..)], correction=fix(..))`;
   `sk`/`row` drawings for corrections and model answers.
7. **Build**: `cover(title, rows, paragraphs)` (adds up the total), then `job.finish(cover_html, blocks, title,
   "<Subject>/<Topic>/<Student> - <Worksheet> - Marked.pdf")`. It checks footer and font, makes
   `_preview.png` and copies the PDF to output/. **Open `_preview.png`** to catch split boxes, blank gaps, clipping.
8. Report: score, strengths, recurring mistakes, anything I answered from my own knowledge.

## Marking rules learnt (Akil's corrections)
- "Structural formula" = condensed line form (CH3CH=CHCH2CH3). A fully drawn bonds-and-H diagram is a
  *displayed* formula and earns 0 for a structural-formula question. Say so plainly in the marking.
- Name accuracy matters: propan-2-ol not "propa-2-ol"; check carbon count of each name.
- Count required isomers (e.g. hexane has 5) and say which are missing.
- Mark what was asked, not what is nearly right; Cambridge mark-scheme wording for accepted points.
- Be encouraging but exact: one `tp()` tip per question at most on method or presentation.
- Each MCQ gets its own block (question, the student's line for it, score, marking). Never combine several MCQs into one block.
