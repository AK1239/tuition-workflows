---
name: worksheet-marking
description: Mark a student's handwritten worksheet (photos/scans) for Akil Chem Tuitions — red ticks/crosses and handwritten comments drawn on the student's own photo, per-question marking notes, corrections and model answers, a score per question, in a "Marked" PDF. Use when Akil sends photos or a PDF of a student's work and asks to mark, check, grade or correct it.
---

# worksheet-marking

Read CLAUDE.md first (footer, Gill Sans, own-answer flagging). Working examples to copy from:
`marking/organic-ws1/build_marking.py` (best template: annotate + qblock + summary cover),
`marking/equilibria/build_marking.py` and `marking/physics-kin/build_marking.py`.

## Procedure
1. **Set up** `marking/<name>/` with `photos/` (student photos, p1.jpg ...), `marked/` (output crops).
   Copy the closest existing `build_marking.py`.
2. **Know the right answers first**: official mark scheme if supplied, else find the real CAIE paper/MS
   online, else own knowledge. Work every MCQ out yourself. Flag own-knowledge answers to Akil.
3. **Read the student's photos** (look at each image, zoom crops). Decide per part: correct / wrong / missing.
4. **Annotate the photo** with `annotate(photo, box, marks, name)` — PIL on a crop of the photo:
   `("tick",x,y[,size])`, `("cross",x,y[,size])`, `("text",x,y,"words",size)`, `("ring",x,y,r)`.
   Colour red (200,28,28), font Bradley Hand Bold, coordinates in photo pixels. Open the result and adjust
   until ticks sit beside the right line and nothing covers the student's writing.
5. **Question block** with `qblock(label, source, score, question_html, annotated_img, comments, fix)`:
   - question (original image cropped, `im(...)`) -> "YOUR ANSWER — marked" photo -> MARKING list
     (`ok()` green tick lines, `no()` red cross lines, `tp()` tip lines) -> optional `fix` CORRECTION box
     with my own handwritten-style drawings (`sk`, `row` from toolkit) or the model answer for parts not attempted.
   - Score per question in red Bradley Hand ("4 / 4"); a total and short summary on the cover page.
6. **Build**: `python3 marking/<name>/build_marking.py` -> HTML -> Chrome headless PDF via `build.to_pdf`,
   run `build.check(pdf, None)`, copy to `output/<Subject>/<Topic>/<Student> - <Worksheet> - Marked.pdf`.
   Verify: footer on every page, Gill Sans, no split boxes, no big blank gaps.
7. Report: score, strengths, recurring mistakes, anything I answered from my own knowledge.

## Marking rules learnt (Akil's corrections)
- "Structural formula" = condensed line form (CH3CH=CHCH2CH3). A fully drawn bonds-and-H diagram is a
  *displayed* formula and earns 0 for a structural-formula question. Say so plainly in the marking.
- Name accuracy matters: propan-2-ol not "propa-2-ol"; check carbon count of each name.
- Count required isomers (e.g. hexane has 5) and say which are missing.
- Mark what was asked, not what is nearly right; Cambridge mark-scheme wording for accepted points.
- Be encouraging but exact: one `tp()` tip per question at most on method or presentation.
- Each MCQ gets its own block (question, the student's line for it, score, marking). Never combine several MCQs into one block.
