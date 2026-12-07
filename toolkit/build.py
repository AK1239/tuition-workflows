#!/usr/bin/env python3
"""One-command build.

    python3 toolkit/build.py chemistry/organic

Reads <dir>/config.py (TITLE, BLURB, FILENAME, TOPICS), renders the
questions-only and questions+answers documents, prints them to PDF with
headless Chrome, runs the quality checks and copies the PDFs to output/.
Add --downloads to also copy them to ~/Downloads.
"""
import importlib, os, re, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from render import render, FOOTER, THEME  # noqa: E402

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"


def sh(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)


def to_pdf(html, pdf):
    r = sh([CHROME, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
            "--virtual-time-budget=20000", f"--print-to-pdf={pdf}", "file://" + os.path.abspath(html)])
    if not os.path.exists(pdf):
        sys.exit("Chrome failed:\n" + r.stderr[-800:])


def check(pdf, with_answers):
    """returns (ok, [messages], pages). with_answers: True / False, or None for marked work (no answer checks)."""
    msgs, ok = [], True
    info = sh(["pdfinfo", pdf]).stdout
    pages = int(re.search(r"Pages:\s+(\d+)", info).group(1))
    txt = sh(["pdftotext", "-layout", pdf, "-"]).stdout.split("\f")[:pages]
    with_footer = sum(1 for p in txt if FOOTER in p)
    if with_footer != pages:
        ok = False
        bad = [i + 1 for i, p in enumerate(txt) if FOOTER not in p]
        msgs.append(f"FOOTER missing on {pages - with_footer} page(s): {bad[:15]}")
    else:
        msgs.append(f"footer on all {pages} pages")
    fonts = sh(["pdffonts", pdf]).stdout
    if "Gill" not in fonts:
        ok = False
        msgs.append("Gill Sans NOT embedded (font fallback!)")
    else:
        msgs.append("Gill Sans embedded")
    n_ans = sum(p.count("ANSWER") for p in txt)
    if with_answers and n_ans == 0:
        ok = False
        msgs.append("no ANSWER boxes found")
    if with_answers is False and n_ans:
        ok = False
        msgs.append(f"{n_ans} ANSWER label(s) leaked into questions-only file")
    if with_answers:
        msgs.append(f"{n_ans} answer boxes")
    # near-empty pages (no images and almost no text besides the footer)
    imgs = sh(["pdfimages", "-list", pdf]).stdout.splitlines()[2:]
    img_pages = {int(l.split()[0]) for l in imgs if l.split()}
    empty = [i + 1 for i, p in enumerate(txt)
             if (i + 1) not in img_pages and len(p.replace(FOOTER, "").split()) < 8 and "<svg" not in p]
    # pages that are only vector drawings have almost no text too: report as a hint, not a failure
    if empty:
        msgs.append(f"hint: near-empty pages (check for blank gaps): {empty[:15]}")
    for ph in ("None", "TODO", "undefined"):
        if re.search(rf"\b{ph}\b", "".join(txt)):
            msgs.append(f"hint: the word '{ph}' appears in the text — check")
    return ok, msgs, pages


def preview(pdf, out):
    """one image with every page as a numbered thumbnail, to spot blank gaps and clipped figures."""
    from PIL import Image, ImageDraw
    with tempfile.TemporaryDirectory() as d:
        sh(["pdftoppm", "-r", "30", "-png", pdf, os.path.join(d, "p")])
        pages = [Image.open(os.path.join(d, f)).convert("RGB") for f in sorted(os.listdir(d))]
    w, h = max(p.width for p in pages), max(p.height for p in pages)
    cols, pad = 8, 14
    rows = (len(pages) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * (w + pad) + pad, rows * (h + pad) + pad), (110, 110, 110))
    draw = ImageDraw.Draw(sheet)
    for i, page in enumerate(pages):
        x, y = pad + (i % cols) * (w + pad), pad + (i // cols) * (h + pad)
        sheet.paste(page, (x, y))
        draw.rectangle([x, y, x + 26, y + 14], fill=(200, 28, 28))
        draw.text((x + 4, y + 1), str(i + 1), fill=(255, 255, 255))
    sheet.save(out)
    return os.path.abspath(out)


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        sys.exit(__doc__)
    sub = os.path.abspath(args[0])
    os.chdir(sub)
    sys.path.insert(0, sub)
    cfg = importlib.import_module("config")
    outdir = os.path.join(ROOT, "output", getattr(cfg, "SUBFOLDER", ""))   # e.g. "Chemistry/Organic Chemistry"
    os.makedirs(outdir, exist_ok=True)
    if getattr(cfg, "HTML", None):          # single ready-made Q&A document (restyle mode)
        doc = open(cfg.HTML).read().replace("</style>", "</style><style>" + THEME + "</style>", 1)
        missing = sorted({m for m in re.findall(r'src="([^"]+)"', doc) if not os.path.exists(m)})
        if missing:
            sys.exit(f"missing image files: {missing[:8]}")
        open("_build.html", "w").write(doc)
        to_pdf("_build.html", "_build.pdf")
        ok, msgs, pages = check("_build.pdf", True)
        print(f"\n{'OK ' if ok else 'FAIL'} {cfg.FILENAME}: {pages} pages")
        for m in msgs:
            print("   -", m)
        print("   - preview:", preview("_build.pdf", "_preview.png"))
        if ok:
            final = os.path.join(outdir, f"{cfg.FILENAME}.pdf")
            shutil.copy("_build.pdf", final)
            if "--downloads" in sys.argv:
                shutil.copy("_build.pdf", os.path.expanduser("~/Downloads"))
            print("   ->", final)
        sys.exit(0 if ok else 1)
    mods = [importlib.import_module(t) for t in cfg.TOPICS]
    os.makedirs("build", exist_ok=True)
    all_ok = True
    for with_answers, suffix in ((False, "Questions"), (True, "Questions and Answers")):
        html = f"_{suffix.replace(' ', '_')}.html"   # beside src/ so image paths resolve
        pdf = f"build/{suffix.replace(' ', '_')}.pdf"
        doc = render(mods, cfg.TITLE, with_answers, cfg.BLURB)
        missing = sorted({m for m in re.findall(r'src="([^"]+)"', doc) if not os.path.exists(m)})
        if missing:
            sys.exit(f"missing image files ({len(missing)}): {missing[:8]}")
        open(html, "w").write(doc)
        to_pdf(html, pdf)
        ok, msgs, pages = check(pdf, with_answers)
        all_ok &= ok
        print(f"\n{'OK ' if ok else 'FAIL'} {suffix}: {pages} pages")
        for m in msgs:
            print("   -", m)
        print("   - preview:", preview(pdf, pdf[:-4] + "_preview.png"))
        if ok:
            final = os.path.join(outdir, f"{cfg.FILENAME} - {suffix}.pdf")
            shutil.copy(pdf, final)
            if "--downloads" in sys.argv:
                shutil.copy(pdf, os.path.expanduser("~/Downloads"))
            print("   ->", final)
    sys.exit(0 if all_ok else 1)


if __name__ == "__main__":
    main()
