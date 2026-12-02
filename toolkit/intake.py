#!/usr/bin/env python3
"""Intake: turn a worksheet (PDF / DOCX / ZIP of them) into images + a topic-file scaffold.

    python3 toolkit/intake.py <input> <subject-dir> [--topic "Hydrocarbons"] [--key hy]

Creates inside <subject-dir>:
  src/<name>/doc-<page>_<n>.png   images pulled out of each PDF page (pdftohtml -xml -zoom 1.5)
  src/<name>/page-<NN>.png        full-page renders (use to read the questions / crop)
  dx/<name>/media/imageN.png      images inside DOCX files
  t_<key>.py                      scaffold topic file (only if it does not exist)
  intake_report.txt               what was found (pages, images, text per page) — read this first
Then: read the report/pages, fill the scaffold (kind mcq/struct, answers), add the topic to config.py, run build.py.
"""
import os, re, shutil, subprocess, sys, zipfile


def sh(cmd, **kw):
    return subprocess.run(cmd, capture_output=True, text=True, **kw)


def slug(s):
    return re.sub(r"[^A-Za-z0-9]+", "_", s).strip("_")


def do_pdf(pdf, sub, report):
    name = slug(os.path.splitext(os.path.basename(pdf))[0])
    d = os.path.join(sub, "src", name)
    os.makedirs(d, exist_ok=True)
    sh(["pdftohtml", "-xml", "-zoom", "1.5", "-nodrm", "-q", pdf, os.path.join(d, "doc")])
    sh(["pdftoppm", "-r", "80", "-png", pdf, os.path.join(d, "page")])
    pages = int(re.search(r"Pages:\s+(\d+)", sh(["pdfinfo", pdf]).stdout).group(1))
    txt = sh(["pdftotext", "-layout", pdf, "-"]).stdout.split("\f")
    imgs = sorted(f for f in os.listdir(d) if f.startswith("doc-") and f.endswith((".png", ".jpg")))
    report.append(f"\n=== PDF {os.path.basename(pdf)} -> src/{name}  ({pages} pages, {len(imgs)} images)")
    for i in range(pages):
        pg = [f for f in imgs if f.startswith(f"doc-{i+1}_")]
        t = " ".join((txt[i] if i < len(txt) else "").split())
        report.append(f"  p{i+1}: images={pg}  text: {t[:160] or '(none — scanned/image-only)'}")
    return name, "pdf"


def do_docx(path, sub, report):
    name = slug(os.path.splitext(os.path.basename(path))[0])
    d = os.path.join(sub, "dx", name)
    os.makedirs(d, exist_ok=True)
    with zipfile.ZipFile(path) as z:
        z.extractall(d)
        media = sorted((n for n in z.namelist() if n.startswith("word/media/")),
                       key=lambda n: int(re.sub(r"\D", "", n) or 0))
        doc = z.read("word/document.xml").decode("utf8", "ignore")
    # media/ lives under word/ in a docx; expose it as dx/<name>/media for the common.py helpers
    shutil.copytree(os.path.join(d, "word", "media"), os.path.join(d, "media"), dirs_exist_ok=True)
    order = re.findall(r'r:embed="(rId\d+)"', doc)
    text = " ".join(re.sub(r"<[^>]+>", " ", doc).split())
    report.append(f"\n=== DOCX {os.path.basename(path)} -> dx/{name}  ({len(media)} media files, in-document image order {order[:30]})")
    report.append("  text: " + (text[:400] or "(none — images only)"))
    return name, "docx"


def scaffold(sub, key, topic, found):
    p = os.path.join(sub, f"t_{key}.py")
    if os.path.exists(p):
        return None
    body = [f'from common import *\n\nTITLE = "{topic}"\nSUB = "one-line description of the topic"\n\nITEMS = []\n']
    body.append("# Image helpers: pdfimg/im(path[,crop=(top,bottom)]) for PDF pages, dxim('key', n) for docx media.\n"
                "# Add the docx folders to DXD and pdf folders to D in toolkit/common.py (or build paths with im('src/<dir>/doc-P_N.png')).\n")
    for name, kind in found:
        for n in (1, 2):
            body.append(f"# from {kind}:{name}")
            break
    body.append('''
# ITEMS.append(item("mcq", "Set A", im("src/<dir>/doc-1_1.png"),
#     ans(mcq_key([("Q1", "B", "reason"), ])), "source / paper code"))
# ITEMS.append(item("struct", "Q1", im("src/<dir>/doc-2_1.png"),
#     ans("<b>(a)</b> ... " + row(sk("name", 3, labels={2: "OH"}, caption="propan-1-ol"))), "9701/21/MJ/24 Q3"))
''')
    open(p, "w").write("\n".join(body))
    return p


def main():
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    if len(a) < 2:
        sys.exit(__doc__)
    src, sub = a[0], os.path.abspath(a[1])
    flags = dict(zip(sys.argv[1::1], sys.argv[2::1]))
    topic, key = flags.get("--topic"), flags.get("--key")
    os.makedirs(sub, exist_ok=True)
    report, found = [], []
    files = []
    if src.lower().endswith(".zip"):
        tmp = os.path.join(sub, "_unzipped", slug(os.path.basename(src)))
        os.makedirs(tmp, exist_ok=True)
        with zipfile.ZipFile(src) as z:
            z.extractall(tmp)
        for r, _, fs in os.walk(tmp):
            files += [os.path.join(r, f) for f in sorted(fs) if not f.startswith(("._", ".")) and "__MACOSX" not in r]
    else:
        files = [src]
    for f in files:
        ext = f.lower().rsplit(".", 1)[-1]
        if ext == "pdf":
            found.append(do_pdf(f, sub, report))
        elif ext == "docx":
            found.append(do_docx(f, sub, report))
    open(os.path.join(sub, "intake_report.txt"), "w").write("\n".join(report))
    print("\n".join(report))
    if topic and key:
        p = scaffold(sub, key, topic, found)
        print("\nscaffold:", p or "t_%s.py already exists (left untouched)" % key)
    print("\nNext: read intake_report.txt + page-*.png, write the topic file, add it to config.py TOPICS, run toolkit/build.py.")


if __name__ == "__main__":
    main()
