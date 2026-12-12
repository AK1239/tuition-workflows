---
name: topic-notes
description: Make Akil's study notes for a syllabus topic (CAIE AS/A level Physics, Chemistry and others) with clean diagrams, worked examples and real past-paper questions after each section, as two PDFs (with and without answers). Use whenever Akil asks for notes, "AS level notes", a chapter or topic booklet, or pastes syllabus learning objectives, even if they only say "make me something like last time". Not for answering a worksheet that needs no notes (worksheet-qa) or marking (worksheet-marking).
---

# topic-notes

Akil's words for what this is: notes that are clean, visual and easy to understand, and after each section its topical
questions from actual past papers, "so after doing a section we do its qns then move on". A supplied worksheet helps
with some questions; find more yourself. CLAUDE.md's standing rules apply (footer, font, drawings, no note boxes,
two outputs). Do not ask Akil to repeat any of this.

The worked example is `physics/forces_density_pressure/`: copy its level of detail and tone.

## Start
`python3 toolkit/topicnotes.py new <subject>/<topic_name>` copies the template (topic.py, notes.py, questions.py).
It builds as it stands, so build it once if anything seems off.

## 1. Scope (from the syllabus)
The learning objectives Akil pastes define the sections, not the worksheet's title (a "Dynamics" worksheet came with
a Topic 4 syllabus; its Topic 3 questions were left out, and the summary said so). One section per syllabus heading.
A heavy section gets two question sets (`sets=["c", "d"]` with `SET_TITLES`).

## 2. Questions: search locally first
Past papers with mark schemes are already on this PC: `~/Projects/Tuition/<Subject>/<AS|A2> Level/Past Papers/<year>/`
(9702 and 9701, 2023 onwards). No downloading needed. Look online only if the topic is thin there.

`PAPERS` may list several folders separated by commas, with PDFs in year subfolders or loose (newest papers often sit
in `~/Downloads`). Set `SUBJECT=9701` in front of the commands when a folder holds other subjects.

    python3 toolkit/pastpapers.py find  "<papers>" "moment|couple|torque|pivot"   # use several words per section
    python3 toolkit/pastpapers.py sheet "<papers>" <scratchpad>/s.png s24_22:8:9 w23_21:4:5
    python3 toolkit/pastpapers.py ms    "<papers>" s24_22 4

Per section aim for 9 to 13 multiple choice and 2 to 4 structured. Take the worksheet's questions first (check its
typed key against the official one), then fill from other series. Cover every learning objective with at least one
question, and skip near-duplicates. Keep only the parts of a structured question that belong to the topic, and only
parts that stand alone.

## 3. questions.py
- MCQ: `("s24_11:14", "A", "one-line working")`. The build checks each letter against the mark scheme and stops on a
  mismatch, so solve the question yourself for the reason and let that check catch slips.
- Structured: `(image name, "9702/22/M/J/24 Q4(c)", [(code, page or phrase, start-at, stop-before)], A(...))`.
  Answers are the mark scheme with (C1)/(A1). No mark scheme on file: answer it yourself and add `OWN`.
- Where the answer is a drawing (vector triangle, graph, forces on a sketch), draw it with `toolkit/ink.py` /
  `graphs.py`; use `label()` for words so they are not clipped.

## 4. notes.py
For each section, in the syllabus order: definition boxes `d()` in mark-scheme wording (students get the marks for
those words), equations `eq()` with symbols and units, a diagram for every idea that has a shape, a worked example
`ex()` for every equation (check the arithmetic), a short table where two ideas get confused. Then `SUMMARY`, the
one-page revision table. Wrap heading + definition + diagram in `keep()` so they stay together.
Notes diagrams are clean vector drawings (`diagrams.py`, primitives in `toolkit/svgkit.py`); the handwritten style is
for answers.

## 5. Build and look
    python3 toolkit/topicnotes.py <topic folder> --look 3,4,15
Akil may also want the notes on their own: add `--notes` (notes and revision sheet, one PDF).

The automatic checks pass even when a diagram is wrong, so look: open `build/answers_preview.png`, then use `--look`
on every page that has a diagram or drawing and read `build/look.png`. Faults found the first time: clipped labels at
the edge of a drawing, labels sitting on arrows or lines, a cable running off the top of its picture, `R_A` printed
literally instead of a subscript, tables cut at the right margin, scan strips at the top of a cropped question
(use `--recrop` after changing a crop). Also open the crop images of the structured questions on a sheet and check no
figure is cut and no "[Total]" line is half shown.

## 6. Report
Send both PDFs with SendUserFile. Say: the sections and question counts, where the questions came from, which answers
are your own, that notes and MCQ reasons are your writing and need a read, and what was left out and why. Short.
Add the topic's one-line entry to CLAUDE.md and a NOTES.md in its folder. Commit only when asked; output/, src/ and
build files stay out of git.
