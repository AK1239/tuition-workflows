#!/usr/bin/env python3
"""Short practice worksheet from past papers: compact header, numbered questions, no paper codes, page limit.

    python3 toolkit/worksheet.py new  <folder>                          # copy the template
    python3 toolkit/worksheet.py mcqs "<papers>" out.png s23_11:30 ...  # candidate MCQs with their official keys
    python3 toolkit/worksheet.py <folder> [--recrop] [--look] [--downloads]

<folder>/worksheet.py holds the settings and SECTIONS (see the skill practice-worksheet).
--look also writes build/look_*.png, readable pages three at a time.
"""
import functools, glob, os, re, shutil, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
# the folder's settings file is also called worksheet.py, so it is loaded by path (load), never by import
sys.path.insert(0, HERE)
import pastpapers as pp
from build import check, preview, to_pdf
from render import CSS
from PIL import Image, ImageDraw, ImageFont

W = None                                        # settings module of the worksheet being built
PAPERS = []
UNCHECKED = []                                  # MCQs with no official key on file
K = pp.DPI / 72
BOLD = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Bold.ttf", int(10.5 * K))


def words(pdf, page):
    x = subprocess.run(["pdftotext", "-bbox", "-f", str(page), "-l", str(page), pdf, "-"], capture_output=True, text=True).stdout
    return [(*map(float, m[:4]), m[4]) for m in re.findall(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</word>', x)]


def mcq(code, q):
    if q is None: return code                   # an image file supplied with the worksheet
    out = f"src/{code}_{q}.png"
    if os.path.exists(out) and "--recrop" not in sys.argv: return out
    pp.X0 = 64                                  # leaves out the original question number
    pp.crop_mcq(PAPERS, code, q, out)
    pp.X0 = 44
    return out


@functools.cache
def part(name, code, page, first, stop, labels=(), blank=(), low=0):
    """crop part of a page; labels = new text for each (a)/(i) label in order ("" = remove, None = keep);
    blank = boxes in pt (x0, dy0, x1, dy1), dy measured from the top of the crop, to white out."""
    pdf = pp.path(PAPERS, code); L = pp.lines(pdf)[page - 1]
    def find(s):
        hit = [l[1] for l in L if s in l[4]]
        if not hit: sys.exit(f"'{s}' not found: {code} p{page}: " + " | ".join(l[4][:40] for l in L))
        return hit[0]
    top = find(first) - 1.5
    bot = find(stop) - 5 if stop else pp._footer_top(L) + low
    im = pp.render(pdf, page, pp.DPI).convert("L"); d = ImageDraw.Draw(im)
    labs = sorted([w for w in words(pdf, page) if top - 2 < w[1] < bot and w[0] < 112 and re.fullmatch(r"\((?:[a-h]|i{1,3}|iv|v|vi)\)", w[4])], key=lambda w: (round(w[1] / 4), w[0]))
    if labels and len(labels) != len(labs): sys.exit(f"{name}: labels on page: {[w[4] for w in labs]}")
    for new, w in zip(labels, labs):
        if new is None: continue
        d.rectangle([w[0] * K - 3, w[1] * K - 3, w[2] * K + 3, w[3] * K + 3], fill=255)
        if new: d.text((w[0] * K, w[1] * K), new, font=BOLD, fill=0)
    for w in words(pdf, page):                  # original question number
        if top - 2 < w[1] < bot and w[0] < 58 and re.fullmatch(r"\d", w[4]):
            d.rectangle([w[0] * K - 3, w[1] * K - 3, w[2] * K + 3, w[3] * K + 3], fill=255)
    for x0, y0, x1, y1 in blank:
        d.rectangle([x0 * K, (top + y0) * K, x1 * K, (top + y1) * K], fill=255)
    im = im.crop((int(44 * K), int(top * K), int(556 * K), int(bot * K))).point(lambda v: 255 if v >= 236 else v)
    out = f"src/{name}.png"
    pp._tidy(im, 110).save(out, optimize=True)
    return out


@functools.cache
def parts(name, code, segs):
    """all crops of one question, with the shared empty left margin removed; returns [(file, width %)]."""
    fs = [part(f"{name}{i}", code, *s) for i, s in enumerate(segs)]
    ims = [Image.open(f).convert("L") for f in fs]
    left = max(0, min(i.point(lambda v: 255 if v < 200 else 0).getbbox()[0] for i in ims) - 6)
    for f, i in zip(fs, ims): i.crop((left, 0, i.width, i.height)).save(f, optimize=True)
    return [(f, 93 * (i.width - left) / i.width) for f, i in zip(fs, ims)]


STYLE = CSS + """
.head{background:#1b2a6b;color:#fff;padding:4mm 5mm 3mm;border-radius:2px;margin-bottom:2mm}
.head h1{font-size:21pt;margin:0;line-height:1.1}.head div{font-size:11.5pt;opacity:.92}
.who{display:flex;gap:8mm;font-size:11pt;margin:3mm 1mm 1mm}.who span{flex:1;border-bottom:1px solid #777;padding-bottom:.6mm}.who span.s{flex:.45}
h2.p{font-size:15pt;color:#1b2a6b;border-bottom:2px solid #1b2a6b;margin:4mm 0 2mm;padding-bottom:.5mm;break-after:avoid}
h3.k{font-size:11.5pt;color:#1b2a6b;margin:2mm 0 2mm;break-after:avoid}
.q{display:grid;grid-template-columns:15mm 1fr;break-inside:avoid;margin:0 0 4.5mm}
.q .n b{font-size:13pt;color:#1b2a6b;display:block;line-height:1.1}.q .n{font-size:7pt;line-height:1.25;color:#666}
.q img{display:block;max-width:100%}.q p{font-family:Arial,sans-serif;font-size:10pt;margin:0 0 1.5mm 1.5mm}
.q .ans{margin:1.5mm 0 0;font-size:10.5pt}.q .ans p{font-family:inherit;margin:.6mm 0;font-size:10.5pt}
.q.long{break-inside:auto}
"""


def render(with_answers):
    kind = "Questions and Answers" if with_answers else "Questions"
    o = [f"<!DOCTYPE html><html><head><meta charset='utf-8'><title>{W.TITLE}</title><style>{STYLE}</style></head><body>",
         f"<div class='head'><h1>{W.TITLE}</h1><div>{W.SUBTITLE} &nbsp;|&nbsp; {kind}</div></div>"]
    if not with_answers:
        o.append("<div class='who'><span>Name:</span><span class='s'>Date:</span><span class='s'>Score: &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;/ @@</span></div>")
    n = tot = 0
    for title, mcqs, structs in W.SECTIONS:
        o.append(f"<h2 class='p'>{title}</h2>")
        if mcqs: o.append("<h3 class='k'>Multiple choice (1 mark each)</h3>")
        for code, q, letter, why, w in mcqs:
            n += 1; tot += 1
            key = (pp.mcq_key(PAPERS, code) or {}).get(q) if q else None
            if key is None:
                if not with_answers: UNCHECKED.append(f"question {n} ({code})")
            elif key != letter: sys.exit(f"{code} Q{q}: official key {key}, typed {letter}")
            a = f"<div class='ans'><p><b>{letter}</b> &nbsp; {why}</p></div>" if with_answers else ""
            o.append(f"<div class='q'><div class='n'><b>{n}</b></div><div><img src='{mcq(code, q)}' style='width:{w}%'>{a}</div></div>")
        if structs: o.append("<h3 class='k'>Structured questions</h3>")
        for name, code, q, marks, intro, segs, ans in structs:
            n += 1; tot += marks
            ims = "".join(f"<img src='{f}' style='width:{w:.1f}%'>" for f, w in parts(name, code, tuple(segs)))
            a = f"<div class='ans'>{ans}</div>" if with_answers else ""
            o.append(f"<div class='q{' long' if with_answers else ''}'><div class='n'><b>{n}</b>[{marks} marks]</div><div>{f'<p>{intro}</p>' if intro else ''}{ims}{a}</div></div>")
    return "".join(o).replace("@@", str(tot)) + "</body></html>", n, tot


def look(pdf, tag):
    """readable pages, three to an image, for checking by eye."""
    for old in glob.glob(f"build/look_{tag}_*.png"): os.remove(old)
    subprocess.run(["pdftoppm", "-r", "80", "-png", pdf, f"build/pg_{tag}"], check=True)
    fs = sorted(glob.glob(f"build/pg_{tag}-*.png")); ims = [Image.open(f).convert("RGB") for f in fs]
    for k in range(0, len(ims), 3):
        w, h = ims[0].size; s = Image.new("RGB", (3 * w + 16, h), "grey")
        for j, im in enumerate(ims[k:k + 3]): s.paste(im, (j * (w + 8), 0))
        s.save(f"build/look_{tag}_{k // 3 + 1}.png")
    for f in fs: os.remove(f)
    return f"build/look_{tag}_1..{(len(ims) + 2) // 3}.png"


def mcqs(papers, out, codes):
    """contact sheet of candidate questions, each labelled with its code, official key and height in mm at full width."""
    import tempfile
    cols = [[], [], []]
    with tempfile.TemporaryDirectory() as d:
        for c in codes:
            code, q = c.split(":"); f = f"{d}/{code}_{q}.png"
            pp.crop_mcq(papers, code, int(q), f)
            im = Image.open(f).convert("RGB"); im = im.resize((620, im.height * 620 // im.width))
            box = Image.new("RGB", (620, im.height + 26), "white"); box.paste(im, (0, 14))
            key = (pp.mcq_key(papers, code) or {}).get(int(q), "?")
            ImageDraw.Draw(box).text((4, 1), f"{c}   key {key}   {im.height * 167 // 620} mm", fill=(220, 0, 0))
            min(cols, key=lambda k: sum(i.height for i in k)).append(box)
    s = Image.new("RGB", (1890, max(sum(i.height for i in c) for c in cols)), "grey")
    for j, c in enumerate(cols):
        y = 0
        for i in c: s.paste(i, (j * 630, y)); y += i.height
    s.save(out); print(out)


def new(folder):
    tpl = os.path.join(ROOT, ".claude", "skills", "practice-worksheet", "template")
    if os.path.exists(os.path.join(folder, "worksheet.py")): sys.exit(f"{folder} already has a worksheet.py")
    os.makedirs(folder, exist_ok=True)
    for name in os.listdir(tpl):
        if not name.startswith("__"): shutil.copy(os.path.join(tpl, name), os.path.join(folder, ".gitignore" if name == "gitignore" else name))
    print(f"new worksheet in {folder}: edit worksheet.py")


def load():
    """the folder's worksheet.py, under another module name because this file is called worksheet too."""
    from importlib.util import module_from_spec, spec_from_file_location
    spec = spec_from_file_location("worksheet_settings", "worksheet.py")
    m = module_from_spec(spec); spec.loader.exec_module(m)
    return m


def build(folder):
    global W, PAPERS
    os.chdir(folder); sys.path.insert(1, os.getcwd())
    W = load(); PAPERS = pp.folders(W.PAPERS); pp.SUBJECT = W.SUBJECT
    limit = getattr(W, "MAX_PAGES", None)
    os.makedirs("src", exist_ok=True); os.makedirs("build", exist_ok=True)
    outdir = os.path.join(ROOT, "output", W.OUTPUT); os.makedirs(outdir, exist_ok=True)
    jobs = []
    for wa, suf in ((False, "Questions"), (True, "Questions and Answers")):
        doc, n, tot = render(wa); f = "_" + suf.replace(" ", "_"); pdf = f"build/{f[1:]}.pdf"
        missing = [m for m in re.findall(r"src='([^']+)'", doc) if not os.path.exists(m)]
        if missing: sys.exit(f"missing images: {missing[:8]}")
        open(f + ".html", "w").write(doc); jobs.append((wa, suf, f + ".html", pdf))
    for _, _, h, pdf in jobs: to_pdf(h, pdf)

    def report(j):
        wa, suf, _, pdf = j
        ok, msgs, pages = check(pdf, wa)
        if not wa and limit and pages > limit: ok = False; msgs.append(f"OVER the {limit}-page limit")
        o = [f"{'OK  ' if ok else 'FAIL'} {suf}: {pages} pages, {n} questions, {tot} marks"] + [f"   - {m}" for m in msgs]
        o.append(f"   - preview: {os.path.abspath(preview(pdf, pdf[:-4] + '_preview.png'))}")
        if "--look" in sys.argv: o.append("   - " + look(pdf, "answers" if wa else "questions"))
        if ok:
            final = f"{outdir}/{W.TITLE} - {suf}.pdf"; shutil.copy(pdf, final); o.append(f"   -> {final}")
            if "--downloads" in sys.argv: shutil.copy(final, os.path.expanduser("~/Downloads"))
        return ok, "\n".join(o)
    with ThreadPoolExecutor(2) as ex: res = list(ex.map(report, jobs))
    print("\n".join(r[1] for r in res))
    if UNCHECKED: print("NO official key (own answer, tell Akil):", ", ".join(UNCHECKED))
    sys.exit(0 if all(r[0] for r in res) else 1)


if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    if len(a) == 2 and a[0] == "new": new(a[1])
    elif len(a) >= 4 and a[0] == "mcqs":
        pp.SUBJECT = os.environ.get("SUBJECT", "*"); mcqs(a[1], a[2], a[3:])
    elif len(a) == 1: build(a[0])
    else: sys.exit(__doc__)
