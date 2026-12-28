"""What it covers, and what it must leave out.
Build: python3 toolkit/worksheet.py <this folder>"""
from ink import scene

TITLE = "Topic Worksheet"
SUBTITLE = "AS Chemistry 9701 &nbsp;|&nbsp; one line on what is in it"
SUBJECT = "9701"
PAPERS = "~/Projects/Tuition/Chemistry/AS Level/Past Papers,~/Downloads"
OUTPUT = "Chemistry/Topic Worksheet"
MAX_PAGES = 10

P = lambda *a: "".join(f"<p>{x}</p>" for x in a)

# (part title, [multiple choice], [structured])
SECTIONS = [
 ("Part 1: Main topic", [
  # (paper, question, key letter, one-line reason, image width in %)   the letter is checked against the mark scheme
  # a question that only exists as a picture: ("src/his_q3.png", None, "B", "reason", 88)   reported as unchecked
  ("s23_11", 30, "C", "Losing water from propan-1-ol gives propene.", 88),
 ], [
  # (image name, paper, original question, marks, typed intro or "", [crops], answer)
  # crop = (page, "text of the first line", "text of the line to stop before" or None for the page end,
  #         new labels in order ("" removes, None keeps), white-out boxes in pt (x0, dy0, x1, dy1), extra pt at the bottom)
  ("q1", "s25_22", "4(c)", 3, "", [(11, "belong to the alcohol", "shows the results of two tests", ("", "(a)", "(b)", "(c)"))],
   P("<b>(a)</b> sp<sup>3</sup> <b>(1)</b>", "<b>(b)</b> hydrogen, H<sub>2</sub> <b>(1)</b>",
     "<b>(c)</b> Reducing agent: sodium donates electrons to the alcohol <b>(1)</b>")),
 ]),
]
