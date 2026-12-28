#!/usr/bin/env python3
"""Topic notes with past-paper questions after each section -> two PDFs (with and without answers).

    python3 toolkit/topicnotes.py new physics/<name>          # start a topic from the template
    python3 toolkit/topicnotes.py physics/<name>              # build + check, PDFs go to output/
        --recrop        cut the question images again (after changing a crop)
        --downloads     also copy the PDFs to ~/Downloads
        --notes         one PDF with the notes and revision sheet only (no questions)
        --look 3,15,16  also save those pages of the answers PDF as one image (build/look.png)

A topic folder holds topic.py (title, sections), notes.py, questions.py and (optional) diagrams.py.
MCQ letters are checked against the official mark scheme; a mismatch fails the build.
"""
import importlib, os, shutil, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from render import CSS                       # noqa: E402
from build import to_pdf, check, preview     # noqa: E402
import pastpapers as P                       # noqa: E402

SERIES = {"s": "M/J", "w": "O/N", "m": "F/M"}


# ================================================================ helpers for notes.py
def h(title):
    return f'<h3 class="sec">{title}</h3>'


def keep(*parts):
    """blocks that must stay on one page (heading + its definition + diagram)."""
    return '<div class="keep">' + "".join(parts) + "</div>"


def d(term, meaning):
    return f'<div class="def"><b>{term}</b> — {meaning}</div>'


def eq(formula, where=""):
    w = f'<div class="where">{where}</div>' if where else ""
    return f'<div class="eq"><div class="f">{formula}</div>{w}</div>'


def ex(title, question, steps):
    return (f'<div class="ex"><div class="exh">Worked example — {title}</div><p>{question}</p>'
            + "".join(f"<div class='step'>{s}</div>" for s in steps) + "</div>")


def table(head, rows):
    return ('<table class="t"><tr>' + "".join(f"<th>{c}</th>" for c in head) + "</tr>"
            + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows) + "</table>")


def frac(a, b):
    return f'<span class="fr"><span>{a}</span><span>{b}</span></span>'


# ================================================================ helpers for questions.py
def A(*lines):
    """mark-scheme answer, one line per argument."""
    return "".join(f"<div>{l}</div>" for l in lines)


OWN = '<div class="own">Own answer: no official mark scheme on file for this paper.</div>'


def label(s, x, y, t, size=17, anchor="start", **kw):
    """ink.S text with the drawing's bounds widened, so start/end-anchored words are not clipped."""
    s.text(x, y, t, size, anchor=anchor, **kw)
    w = len(t) * size * .56
    x0 = x if anchor == "start" else x - w
    s._bb(x0, y - size)
    s._bb(x0 + w, y + 6)


# ================================================================ page
STYLE = """
.topic h2{font-size:20pt}
.def{background:#fff8e1;border-left:4px solid #d99a00;padding:2.2mm 4mm;margin:2.5mm 0;break-inside:avoid}
.eq{border:1.6px solid #1b2a6b;border-radius:2mm;text-align:center;padding:2mm 4mm;margin:3mm 12mm;break-inside:avoid}
.eq .f{font-size:17pt;font-weight:bold;color:#1b2a6b}
.eq .where{font-size:9.5pt;color:#444;margin-top:.8mm}
.ex{border:1px solid #b9c4dd;border-radius:2mm;padding:0 4mm 2.5mm;margin:3mm 0;break-inside:avoid}
.exh{margin:0 -4mm 1.5mm;background:#e8eef7;padding:1.4mm 4mm;font-weight:bold;color:#1b2a6b}
.ex p{margin:1mm 0}
.step{margin:.8mm 0 .8mm 3mm}
.keep{break-inside:avoid}
.fig{text-align:center;margin:2.5mm 0;break-inside:avoid}
.fig svg{max-width:100%;height:auto}
.cap2{font-size:9.5pt;color:#555}
.fr{display:inline-block;vertical-align:middle;text-align:center;margin:0 1mm;line-height:1.15}
.fr span{display:block;padding:0 1.5mm}
.fr span+span{border-top:1.5px solid #1b2a6b}
table.t{width:99%}
.can{background:#e8eef7;padding:2.5mm 5mm;margin:0 0 4mm;break-inside:avoid}
.can ul{margin:1mm 0}
ol{margin:1mm 0;padding-left:8mm}
.qpage{break-before:page}
.qpage h2{font-size:16pt;margin:0 0 2mm;color:#1b2a6b;border-bottom:3px solid #1b2a6b;padding-bottom:1.5mm}
.qb{break-inside:avoid}
.qb img.qi{width:100%}
.qb.st{margin:0;padding:0}
.st img.qi{width:96%;max-height:232mm;object-fit:contain}
"""


def source(subject, code, q):
    if code == "ws":                            # a question taken from Akil's own worksheet (image in src/ws_q<n>.png)
        return "Worksheet question"
    return f"{subject}/{code[4:]}/{SERIES[code[0]]}/{code[1:3]} Q{q}"


def mcq_image(spec):
    return "src/%s_q%s.png" % tuple(spec.split(":"))


def part_images(key, parts):
    return [f"src/{key}_{n}.png" for n in range(1, len(parts) + 1)]


def crop(T, Q, again):
    os.makedirs("src", exist_ok=True)
    for items in Q.MCQ.values():
        for spec, _, _ in items:
            out = mcq_image(spec)
            if spec.startswith("ws:"):
                continue
            if again or not os.path.exists(out):
                code, q = spec.split(":")
                P.crop_mcq(T.PAPERS, code, int(q), out)
    for items in Q.ST.values():
        for key, _, parts, _ in items:
            for out, (code, page, first, stop) in zip(part_images(key, parts), parts):
                if again or not os.path.exists(out):
                    P.crop_part(T.PAPERS, code, page, first, stop, out)


def verify_keys(T, Q):
    keys, wrong, unchecked, seen = {}, [], [], set()
    for items in Q.MCQ.values():
        for spec, letter, _ in items:
            code, q = spec.split(":")
            if spec in seen:
                wrong.append(f"{spec} is used twice")
            seen.add(spec)
            if code == "ws":                    # worksheet image: no official mark scheme on file
                unchecked.append(spec)
                continue
            if code not in keys:
                keys[code] = P.mcq_key(T.PAPERS, code)
            official = (keys[code] or {}).get(int(q))
            if official is None:
                unchecked.append(spec)
            elif official != letter:
                wrong.append(f"{spec}: you have {letter}, mark scheme says {official}")
    return wrong, unchecked, len(seen)


def question(num, src, body_images, answer, with_answers, structured=False):
    head = f'<div class="qh"><span class="qn">Question {num}</span><span class="src">{src}</span></div>'
    a = f'<div class="ans">{answer}</div>' if with_answers else ""
    if structured:                              # each page image is its own block
        return head + "".join(f'<div class="qb st"><img class="qi" src="{i}"></div>' for i in body_images) + a
    body = "".join(f'<img class="qi" src="{i}">' for i in body_images)
    return f'<div class="qb">{head}{body}{a}</div>'


def questions_block(T, Q, section, with_answers):
    out, num = [], 1
    for s in section["sets"]:
        sub = getattr(T, "SET_TITLES", {}).get(s)
        out.append(f'<div class="qpage"><h2>{section["tag"]} Exam questions{" — " + sub if sub else ""}</h2>')
        if Q.MCQ.get(s):
            out.append('<h3 class="sec">Multiple choice</h3>')
        for spec, letter, why in Q.MCQ.get(s, []):
            code, q = spec.split(":")
            out.append(question(num, source(T.SUBJECT, code, q), [mcq_image(spec)], f"<b>{letter}</b> &nbsp;— {why}", with_answers))
            num += 1
        if Q.ST.get(s):
            out.append('<h3 class="sec">Structured</h3>')
        for key, label_, parts, answer in Q.ST.get(s, []):
            out.append(question(num, label_, part_images(key, parts), answer, with_answers, structured=True))
            num += 1
        out.append("</div>")
    return "".join(out)


def count(Q, section):
    return sum(len(Q.MCQ.get(s, [])) + len(Q.ST.get(s, [])) for s in section["sets"])


def document(T, Q, with_answers, notes_only=False):
    kind = "Notes" if notes_only else "Notes, Questions and Answers" if with_answers else "Notes and Questions"
    o = [f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>{CSS}{STYLE}</style></head><body>",
         f"<div class='cover'><h1>{T.TITLE}</h1><div class='kind'>{kind}</div>"
         f"<div style='font-size:12pt;color:#444;margin-bottom:9mm'>{T.COURSE}<br>"
         + ("" if notes_only else "Learn each section, then try its past-paper questions") + "</div><table class='toc'>"]
    for s in T.SECTIONS:
        o.append(f"<tr><td class='n'>{s['tag']}</td><td>{s['title']}</td><td class='c'>{'' if notes_only else f'notes + {count(Q, s)} questions'}</td></tr>")
    o.append("<tr><td class='n'></td><td>Revision sheet</td><td class='c'>definitions and equations</td></tr></table></div>")
    for s in T.SECTIONS:
        o.append(f"<div class='topic'><h2>{s['tag']} &nbsp;{s['title']}</h2><div class='can'><b>You should be able to:</b><ul>"
                 + "".join(f"<li>{c}</li>" for c in s["can"]) + "</ul></div>" + s["notes"] + "</div>")
        if not notes_only:
            o.append(questions_block(T, Q, s, with_answers))
    o.append(f"<div class='topic'><h2>Revision sheet</h2><div class='sub'>Definitions and equations</div>{T.SUMMARY}</div></body></html>")
    return "".join(o)


def new(folder):
    tpl = os.path.join(ROOT, ".claude", "skills", "topic-notes", "template")
    if os.path.exists(os.path.join(folder, "topic.py")):
        sys.exit(f"{folder} already has a topic.py")
    os.makedirs(folder, exist_ok=True)
    for name in os.listdir(tpl):
        shutil.copy(os.path.join(tpl, name), os.path.join(folder, ".gitignore" if name == "gitignore" else name))
    print(f"new topic in {folder}: edit topic.py, notes.py, questions.py")


def build(folder, argv):
    os.chdir(folder)
    sys.path.insert(0, os.getcwd())
    T = importlib.import_module("topic")
    Q = importlib.import_module("questions")
    P.SUBJECT = T.SUBJECT
    wrong, unchecked, n_mcq = verify_keys(T, Q)
    if wrong:
        sys.exit("FAIL multiple-choice keys:\n  " + "\n  ".join(wrong))
    print(f"MCQ keys: {n_mcq - len(unchecked)} of {n_mcq} match the official mark scheme"
          + (f"; NO mark scheme for {unchecked}" if unchecked else ""))
    crop(T, Q, "--recrop" in argv)
    outdir = os.path.join(ROOT, "output", T.OUTPUT)
    os.makedirs(outdir, exist_ok=True)
    os.makedirs("build", exist_ok=True)
    name = os.path.basename(T.OUTPUT)
    all_ok = True
    notes_only = "--notes" in argv
    variants = [(False, "Notes")] if notes_only else [(False, "Notes and Questions"), (True, "Notes, Questions and Answers")]
    for with_answers, suffix in variants:
        slug = "notes" if notes_only else "answers" if with_answers else "questions"
        html, pdf = f"_{slug}.html", f"build/{slug}.pdf"
        open(html, "w").write(document(T, Q, with_answers, notes_only))
        to_pdf(html, pdf)
        ok, msgs, pages = check(pdf, with_answers)
        all_ok &= ok
        print(f"\n{'OK ' if ok else 'FAIL'} {suffix}: {pages} pages")
        for m in msgs:
            print("   -", m)
        print("   - preview:", preview(pdf, pdf[:-4] + "_preview.png"))
        if ok:
            final = os.path.join(outdir, f"{name} - {suffix}.pdf")
            shutil.copy(pdf, final)
            if "--downloads" in argv:
                shutil.copy(final, os.path.expanduser("~/Downloads"))
            print("   ->", final)
    if "--look" in argv:
        pages = [int(x) for x in argv[argv.index("--look") + 1].split(",")]
        P.contact_sheet([("build/notes.pdf" if notes_only else "build/answers.pdf", n, f"p{n}", 70) for n in pages], "build/look.png")
        print("look:", os.path.abspath("build/look.png"))
    sys.exit(0 if all_ok else 1)


def main():
    a = sys.argv[1:]
    if len(a) == 2 and a[0] == "new":
        new(a[1])
    elif a and os.path.isdir(a[0]):
        sys.modules.setdefault("topicnotes", sys.modules[__name__])
        build(a[0], a[1:])
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
