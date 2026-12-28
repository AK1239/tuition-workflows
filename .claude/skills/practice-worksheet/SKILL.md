---
name: practice-worksheet
description: Make a short practice worksheet for Akil's students from real CAIE past-paper questions, limited to what he has taught so far, as two PDFs (questions, and questions with answers). Use when Akil asks to make, finish or extend a worksheet, "find me more questions on X", "a worksheet up to X", or sends a half-finished worksheet with too few questions. Not for answering a worksheet that is already complete (worksheet-qa) or for notes (topic-notes).
---

# practice-worksheet

Akil approved this style on 2026-12-28 ("you should be making worksheets like this"). Copy it, do not redesign it.
Worked example: `chemistry/alcohols_ws4/` (33 questions, 62 marks, 10 pages). CLAUDE.md's standing rules apply,
except where this file differs (no cover or contents page, no paper codes).

## What it looks like
- Page 1 starts with a navy title band, then Name / Date / Score. No cover, no contents page.
- Parts by topic: the main topic first and by far the biggest, then short parts of key earlier topics.
  Inside each part: multiple choice, then structured. One continuous numbering, 1 to the end.
- **No paper codes on the page.** Structured questions show their total marks under the number.
- Original question images, with the old question numbers removed and the parts relabelled (a), (b), (c).
- Answers version: a green box under each question, with a one-line reason for each multiple choice.
- Page limit: what he says, else 10 (questions version; the answers version may run longer).

## 1. Scope comes first
List what he has taught and what is excluded, from his message. Then test every question, *including the ones he
supplied*: can a student answer it with only the taught content? A later topic may appear in a wrong option or a name,
not in the reasoning needed.
- One of his own questions is out of scope: leave it out and tell him which and why.
- A scheme with one out-of-scope step: white out that step and leave out its part, and tell him.
- Anything students need from an earlier topic (his alcohols questions needed alkenes): name it in the report.

## 2. Find questions (local, no downloading)
    export SUBJECT=9701; P="$HOME/Projects/Tuition/Chemistry/AS Level/Past Papers,$HOME/Downloads"
    python3 toolkit/pastpapers.py find "$P" "alcohol|-ol\b|dehydrat"
    python3 toolkit/worksheet.py mcqs "$P" <scratchpad>/a.png s23_11:30 s23_13:28 ...   # look at 12 to 20 at once, with keys
    python3 toolkit/pastpapers.py sheet "$P" <scratchpad>/b.png w25_24:8:9 ...           # structured pages
    python3 toolkit/pastpapers.py ms "$P" w25_24 3
Find his supplied questions among the papers too: the clean original and its official key beat a screenshot.
Balance: about two thirds of questions on the main topic, every taught reaction covered, at least one mechanism and one
calculation where the topic has them. Skip near-duplicates; prefer what Cambridge repeats.
A 10-page sheet holds about 24 multiple choice and 9 structured.

## 3. Build
    python3 toolkit/worksheet.py new chemistry/<name>        # then edit its worksheet.py; the format is explained there
    python3 toolkit/worksheet.py chemistry/<name> --look
Use a new OUTPUT folder each time so an older worksheet is not overwritten. The build stops if a letter differs from the
official key, fails over the page limit, and lists any question with no official key (own answer: tell Akil).
- Over the limit: lower image widths a little (tall tables look fine at 72 to 80%), then drop the weakest question.
- Split a long structured question into several crops so the answers version can break between them.
- A part that relied on earlier parts: type the missing fact as its intro line, and say so in the report.
- Change a multiple-choice crop: add `--recrop`.

## 4. Look, then report
Read every `build/look_*.png` in both versions. Faults seen before: slivers of the barcode above a crop, a cut-off [3]
or letter tail, specks left beside a whited-out step, a drawing clipped on the right, a nearly empty page.
Send both PDFs with SendUserFile. Report: pages, questions and marks per part; questions left out or trimmed; earlier
topics needed; which wording, reasons and drawings are my own. Write a short NOTES.md in the folder.
