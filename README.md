# Akil Chem Tuitions — worksheet workflow

Turns worksheets / past papers into Q&A study PDFs, and marks students' handwritten work.
Everything Claude needs to repeat this on a new PC is in this repo.

## Restore on a new PC (macOS)
1. Install: Google Chrome, Python 3 + Pillow (`pip3 install pillow`), poppler (`brew install poppler`).
   Fonts Gill Sans and Bradley Hand ship with macOS (`/System/Library/Fonts/Supplemental/`).
2. `git clone <this repo> "~/Projects/Tuition Workflows"` and open that folder in Claude Code.
3. Run `bash setup.sh` — installs the Claude memory notes (`claude-memory/`) so Claude remembers the rules.
4. Tell Claude e.g. "mark this worksheet" or "make Q&A from this zip". It loads `CLAUDE.md` and the skills
   automatically: `.claude/skills/worksheet-qa` (Q&A PDFs), `.claude/skills/topic-notes` (notes + past-paper questions) and `.claude/skills/worksheet-marking` (marking).

## What is where
- `CLAUDE.md` — standing rules (footer, font, structure, answer sourcing, drawings, checks).
- `.claude/skills/` — step-by-step procedures + gotchas.
- `toolkit/` — ink.py (handwritten drawings), mech.py (mechanisms), graphs.py, intake.py, build.py, render.py,
  topicnotes.py + pastpapers.py + svgkit.py (topic notes),
  marking.py (shared marking code), check_setup.py (is this PC ready? `setup.sh` runs it).
- `chemistry/`, `physics/` — topic files, source images and notes (NOTES.md = decided answers, own-answer lists).
- `marking/` — marking scripts and student photos per worksheet (private: student work).
- `output/` — finished PDFs (local only, not in git; rebuild with `toolkit/build.py`).
- `claude-memory/` — copy of Claude's memory notes on this workflow.

Keep this repository **private**: it contains students' work.
