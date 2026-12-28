---
name: worksheet-qa
description: Turn worksheets / past-paper PDFs / DOCX / ZIPs into Akil Chem Tuitions study documents — a questions-only PDF and a questions-with-answers PDF (answer directly under each question, handwritten-style drawings, Gill Sans, footer on every page). Use when Akil gives a worksheet, zip of worksheets, or past paper and asks for Q&A, a question bank, answers, or "same as before".
---

# worksheet-qa

Making a new worksheet, or adding questions to a half-finished one, is a different job: use `../practice-worksheet/SKILL.md`.

Read CLAUDE.md (repo root) first: it holds the standing rules (footer, font, structure, drawing style, answer sourcing). Do not ask Akil to repeat them.

## Steps
1. **Intake** — `python3 toolkit/intake.py <file|zip> <subject-dir> --topic "<Topic>" --key <short>`
   (subject-dir e.g. `chemistry/organic`, `physics/kinematics`; new subject = new dir with its own `config.py`
   copied from chemistry/organic/config.py). Read `intake_report.txt` and look at the `page-NN.png` renders
   to see what each question is.
2. **Group & order** — sort every question into a topic; inside a topic: MCQ first, then structured.
   Skip duplicates (say so in the summary). Crop images with `im(path, crop=(top,bottom))` so no figure is
   clipped and no dark scan bar/watermark clutter is left in.
3. **Answers**, in this order of preference: mark scheme supplied by Akil → real CAIE paper + MS found online
   (search the paper code, e.g. 9701/21/MJ/24) → own knowledge. Keep Cambridge mark-scheme style and
   working. Verify every MCQ by working it out, and against Akil's typed key if he gave one.
   Record own-knowledge answers in the topic's NOTES so they can be listed as "unchecked".
4. **Drawings** — build with `toolkit/ink.py` (`sk`, `build`, `row`, `custom`, `scene`) and `toolkit/mech.py`
   (`elec_add`, `nuc_add`). Blue ink, handwritten look. Draw them yourself whenever the mark scheme only
   has a picture or none.
5. **Topic file** `t_<key>.py` with TITLE, SUB, ITEMS (`item(kind, label, q_html, ans(...), src)`), then
   add `'t_<key>'` to TOPICS in `config.py`.
6. **Build** — `python3 toolkit/build.py <subject-dir> [--downloads]`. It renders both PDFs, checks footer on
   every page, Gill Sans embedded, no ANSWER leak in the questions-only file, missing images, near-empty
   pages; PDFs land in `output/<SUBFOLDER from config.py>/`, e.g. output/Chemistry/Organic Chemistry/. Fix anything it reports and rebuild. Then open the `*_preview.png` sheet it prints (every page
   as a thumbnail), zoom into suspect pages, and eyeball: split answer boxes, big blank gaps, clipped figures.
7. **Report** to Akil: file names + page counts, structure, which answers came from a mark scheme vs
   from own knowledge (list the unchecked ones explicitly), duplicates skipped, watermarks inherent in
   source images. Keep it short. Do not commit anything unless asked; never add Co-Authored-By.

## Gotchas learnt
- Name clash: `ink.py` has float `DX`; docx media dict in common.py is `DXD`.
- No numpy: use PIL pixel loops. Don't `rm` with globs (blocked) — use new dirs.
- `.ans` and `.scene` have `break-inside:avoid` — keep, otherwise answers split across pages.
- HTML must sit beside `src/` (build.py handles it) or image paths break.
- Alcohols Set A Q40, 11/MJ/23 Q24 and several CR MCQ reasons are own-derived.
