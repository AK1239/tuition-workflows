#!/usr/bin/env python3
"""AS Organic Chemistry, complete notes (one PDF, clickable contents and bookmarks).
    python3 chemistry/organic_notes/make.py [--downloads]"""
import os, re, shutil, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
os.chdir(HERE)
sys.path[:0] = [HERE, os.path.join(ROOT, "toolkit")]
from build import CHROME, check, preview, sh             # noqa: E402  (toolkit/build.py)
from render import CSS                                    # noqa: E402
from topicnotes import STYLE                              # noqa: E402
import draw                                               # noqa: E402
import notes as N                                         # noqa: E402

TITLE = "AS Organic Chemistry"
OUT = os.path.join(ROOT, "output", "Chemistry", "Organic Chemistry", "AS Organic Chemistry - Complete Notes.pdf")
EXTRA = """
@page{@bottom-right{content:counter(page);font-family:'Gill Sans MT','Gill Sans',sans-serif;font-size:10pt;color:#1b2a6b}}
@page:first{@bottom-right{content:""}}
.keep{break-inside:auto}
.kp,.eq,.def,.ex,.fig{break-inside:avoid}
.eq{margin:2.5mm 10mm;padding:1.6mm 4mm}
.eq .f{font-size:13.5pt;line-height:1.5}
.eq .f+.f{margin-top:1.5mm}
.fig{margin:2mm 0}
.fig svg{overflow:visible}
.sm .fig svg{width:var(--w)}
body{line-height:1.33}
.ex p{margin:.6mm 0}.step{margin:.5mm 0 .5mm 3mm}.exh{padding:1mm 4mm}
p{margin:1.6mm 0;orphans:3;widows:3}
li{margin:.5mm 0;break-inside:avoid}
h3.sec{margin:5mm 0 2.4mm;break-after:avoid;break-inside:avoid}
table.t{margin:2mm auto 3mm;break-inside:avoid}
table.t tr{break-inside:avoid}
table.t td,table.t th{vertical-align:middle;padding:.9mm 2.4mm}
table.t tr:nth-child(odd) td{background:#f8fafd}
.isk{display:block;margin:0 auto}
table.key{table-layout:fixed}
table.key td{font-size:9.5pt;line-height:1.3}
table.key td.kn{padding:0;font-weight:bold;color:#c0392b;text-align:center;font-size:10.5pt}
table.key i{color:#666;font-size:8.5pt}
.topic h2{font-size:20pt;display:flex;justify-content:space-between;align-items:baseline}
.topic h2 .sy{white-space:nowrap;font-size:10.5pt;font-weight:normal;color:#cfdaf3}
.cover{padding-top:12mm}
.cover h1{font-size:34pt;color:#1b2a6b;margin-top:4mm}
.cover .kind{margin:1mm 0 3mm}
.toc{width:88%;font-size:12pt}
.toc td{padding:1.75mm 3mm;text-align:left}
.toc td.c{color:#1b2a6b;font-weight:bold}
.toc td.s{color:#777;font-size:10pt;width:26mm}
.toc a{color:inherit;text-decoration:none}
"""


def motif():
    """cover drawing: a row of the molecules in the book."""
    D = draw
    b = [D.skel(dict(n=3, dbl=[(0, 1)]), 20, 44, dx=30, dy=18), D.skel(dict(n=3, br={1: ["OH"]}), 128, 44, dx=30, dy=18, size=17),
         D.skel(dict(n=3, br={1: ["=O"]}), 236, 44, dx=30, dy=18, size=17), D.skel(dict(n=4, lab={3: "Br"}), 340, 44, dx=30, dy=18, size=17),
         D.skel(dict(n=5, lab={3: "O"}, br={2: ["=O"]}), 480, 44, dx=30, dy=18, size=17, up=True)]
    for x, t in ((50, "alkene"), (158, "alcohol"), (266, "ketone"), (388, "halogenoalkane"), (540, "ester")):
        b.append(D.T(x, 92, t, size=12.5, color=D.GREY))
    return D.svg(640, 100, "".join(b))


def html(pages):
    rows, body = [], []
    for i, (sy, title, content) in enumerate(N.CHAPTERS + [("", "Revision sheets", N.REV)], 1):
        rev = title == "Revision sheets"
        num = "" if rev else str(i)
        rows.append(f"<tr><td class='n'>{num}</td><td><a href='#ch{i}'>{title}</a></td><td class='s'>{sy}</td><td class='c'>{pages.get(i, '')}</td></tr>")
        body.append(f"<div class='topic' id='ch{i}'><h2><span>{num + '. ' if num else ''}{title}</span><span class='sy'>{'Syllabus ' + sy if sy else 'Learn these last'}</span></h2>{content}</div>")
    return (f"<!DOCTYPE html><html lang='en'><head><meta charset='utf-8'><title>{TITLE}: Complete Notes</title><style>{CSS}{STYLE}{EXTRA}</style></head><body>"
            f"<div class='cover'>{motif()}<h1>{TITLE}</h1><div class='kind'>Complete Notes</div>"
            f"<div style='font-size:12pt;color:#444;margin-bottom:6mm'>Cambridge International AS Level Chemistry 9701 · syllabus 2025–2027 · topics 13 to 22</div>"
            f"<table class='toc'>{''.join(rows)}</table></div>{''.join(body)}</body></html>")


def pdf(doc, out):
    open("_notes.html", "w").write(doc)
    if os.path.exists(out):
        os.remove(out)
    sh([CHROME, "--headless=new", "--disable-gpu", "--no-pdf-header-footer", "--generate-pdf-document-outline", "--virtual-time-budget=20000",
        f"--print-to-pdf={os.path.abspath(out)}", "file://" + os.path.abspath("_notes.html")])
    txt = sh(["pdftotext", "-layout", out, "-"]).stdout.split("\f")
    found = {}
    for i, (sy, title, _) in enumerate(N.CHAPTERS + [("", "Revision sheets", "")], 1):
        want = re.escape(f"{i}. {title}" if sy else title)
        found[i] = next(n for n, t in enumerate(txt, 1) if n > 1 and re.search(r"^\s*" + want, "\n".join(t.splitlines()[:4]), re.M))
    return found


def main():
    os.makedirs("build", exist_ok=True)
    out = "build/notes.pdf"
    pages = pdf(html({}), out)
    assert pdf(html(pages), out) == pages, "page numbers moved between passes"
    ok, msgs, n = check(out, None)
    raw = sh(["pdftotext", "-layout", out, "-"]).stdout
    for bad in ("^{", "_{", "\ue000", "undefined"):
        if bad in raw:
            ok = False
            msgs.append(f"raw markup {bad!r} printed in the text")
    print("OK" if ok else "FAIL", n, "pages;", "; ".join(msgs))
    print("preview:", preview(out, "build/preview.png"))
    if ok:
        os.makedirs(os.path.dirname(OUT), exist_ok=True)
        shutil.copy(out, OUT)
        if "--downloads" in sys.argv:
            shutil.copy(out, os.path.expanduser("~/Downloads"))
        print("->", OUT)
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
