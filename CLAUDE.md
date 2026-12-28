# Akil Chem Tuitions — worksheet workflow (folder: ~/Projects/Tuition Workflows; not the separate "Tuition " folder)

Owner: Akil (Tanzania). Turns worksheets/past-paper PDFs into clean study documents.

## Standing rules (always apply)
- Two outputs per job: (1) questions only, (2) questions with the answer directly below each question.
- Structure: group by topic; inside each topic, MCQ first, then structured questions. Cover page + contents table; topic heading pages (practice worksheets: no cover, contents or heading pages).
- Font: Gill Sans (MT). Footer on EVERY page, bottom centre: "© Akil Chem Tuitions | +255 783 845 395".
- No "Please note" boxes or similar notes.
- Questions: use the original page images, cropped cleanly (no clipped figures, no dark scan bars).
- Answers: official mark scheme when supplied; otherwise find the real CAIE paper/MS online; if not found, answer from own knowledge. Keep Cambridge mark-scheme style.
- Drawings (structures, mechanisms, orbitals, graphs): draw them myself, handwritten look (blue ink #1b2a6b, jittered lines, Bradley Hand font, red curly arrows) when the mark scheme has none.
- Skip duplicate questions across worksheets (keep once, mention it in the summary).
- After building: verify footer count = page count, fonts, no answer text in questions-only file, no split answer boxes / blank gaps.
- Always flag answers that are my own (no mark scheme) so Akil can review them.
- Never add Co-Authored-By lines to commits.
- Never commit output documents (output/, build files, annotated marking images): push the process only, to save storage.
- "Structural formula" = condensed line form (CH3CH=CHCH2CH3); a drawn bonds-and-H diagram is a *displayed* formula and does not earn a structural-formula mark.
- Marking a student's handwritten work: use .claude/skills/worksheet-marking/SKILL.md (marking/ has worked examples).
- Fonts (Gill Sans, Bradley Hand) are macOS system fonts; PDFs are rendered with Chrome headless. See README.md to set up a new PC.

## Layout
- toolkit/       ink.py (drawing), mech.py (mechanisms), graphs.py (axes, Boltzmann curves, reaction profiles, dipole arrows), common.py (helpers), build_all.py (CSS + render)
- chemistry/organic/   t_*.py topic modules (TITLE, SUB, ITEMS), src/ + dx/ extracted images, NOTES.md
- output/<Subject>/<Topic>/   finished PDFs (set SUBFOLDER = "Subject/Topic" in config.py)

## Commands
- Intake: `python3 toolkit/intake.py <file|zip> <subject-dir> --topic "<Topic>" --key <short>`
- Build (both PDFs + checks -> output/): `python3 toolkit/build.py chemistry/organic [--downloads]`
- Procedure lives in the skill: .claude/skills/worksheet-qa/SKILL.md (use it for any new worksheet).
- Short practice worksheet from past papers, limited to what has been taught: use .claude/skills/practice-worksheet/SKILL.md (`python3 toolkit/worksheet.py new <dir>`, then `python3 toolkit/worksheet.py <dir>`). Akil's preferred worksheet style: title band instead of a cover, no paper codes printed, 10 pages at most unless he says otherwise. Example: chemistry/alcohols_ws4/.
- Topic notes with past-paper questions after each section: use .claude/skills/topic-notes/SKILL.md (`python3 toolkit/topicnotes.py new <dir>`, then `python3 toolkit/topicnotes.py <dir>`).
- A new subject = new dir with config.py (TITLE, BLURB, FILENAME, TOPICS) + t_*.py topic files.

- Restyle an existing finished Q&A HTML: put it in physics/<name>/doc.html with a config.py containing HTML = "doc.html"; build.py applies the house theme + footer.
- Kinematics and Physical Quantities are done (physics/ folder, restyled).
- Topic 4 notes + past-paper questions (Forces, Density and Pressure) is done: physics/forces_density_pressure/ (the worked example for topic-notes).
- Alcohols (9701 16.1) notes + past-paper questions is done: chemistry/alcohols_notes/.
- Carbonyl compounds (9701 17.1) notes + past-paper questions with step-by-step answers is done: chemistry/carbonyl_notes/ (own answers: the 7 worksheet MCQs).
- AS Organic Chemistry complete notes (9701 topics 13 to 22, one compiled PDF) is done: chemistry/organic_notes/ (build with its make.py; pulls in the alcohols and carbonyl notes).
- Physical Chemistry (Ideal Gases, Bonding, Equilibria, Rate of Reactions) is done: chemistry/physical/ (own-answer list in its NOTES.md).

## To do next
- Answers bank for reusable answers/drawings.
