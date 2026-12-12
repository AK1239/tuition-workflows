#!/usr/bin/env python3
"""Work with a folder of Cambridge past papers  <papers>/<year>/<subject>_<s24>_<qp|ms>_<11>.pdf

    python3 toolkit/pastpapers.py find  "<papers>" "moment|couple|pivot"      # which questions mention it
    python3 toolkit/pastpapers.py sheet "<papers>" out.png s24_22:8:9 ...     # look at question pages
    python3 toolkit/pastpapers.py ms    "<papers>" s24_22 4                   # mark scheme (MCQ: the letter)

A paper is named by a code such as s24_22 (series m/s/w, year, paper+variant).
Also imported by topicnotes.py for cropping and for checking MCQ keys.
"""
import glob, html, os, re, subprocess, sys, tempfile
from PIL import Image, ImageDraw

DPI, X0, X1 = 170, 44, 556            # render resolution; content width in pt (drops the margin strips)
_cache = {}


SUBJECT = "*"                         # set to e.g. "9701" when a folder holds several subjects


def folders(papers):
    """papers = one folder, a list, or "a,b": each may hold year subfolders or the PDFs themselves."""
    if isinstance(papers, str):
        papers = papers.split(",")
    return [os.path.expanduser(p) for p in papers]


def path(papers, code, kind="qp"):
    name = f"{SUBJECT}_{code[:3]}_{kind}_{code[4:]}.pdf"
    for f in folders(papers):
        found = glob.glob(f"{f}/20{code[1:3]}/{name}") + glob.glob(f"{f}/{name}")
        if found:
            return found[0]
    return None


def text(pdf):
    return subprocess.run(["pdftotext", "-layout", pdf, "-"], capture_output=True, text=True).stdout


def lines(pdf):
    """per page: list of (x0, y0, x1, y1, text) lines, in pt."""
    if pdf not in _cache:
        x = subprocess.run(["pdftotext", "-bbox-layout", pdf, "-"], capture_output=True, text=True).stdout
        _cache[pdf] = []
        for pg in x.split("<page ")[1:]:
            L = []
            for m in re.finditer(r'<line xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</line>', pg, re.S):
                t = " ".join(html.unescape(w) for w in re.findall(r">([^<]*)</word>", m.group(5)))
                L.append((*map(float, m.groups()[:4]), t))
            _cache[pdf].append(L)
    return _cache[pdf]


def render(pdf, page, dpi):
    with tempfile.TemporaryDirectory() as d:
        out = os.path.join(d, "p")
        subprocess.run(["pdftoppm", "-r", str(dpi), "-f", str(page), "-l", str(page), "-singlefile", "-png", pdf, out], check=True)
        return Image.open(out + ".png").convert("RGB")


def contact_sheet(pages, out, cols=4):
    """pages = [(pdf, page_no, caption, dpi)] -> one image, to look at many pages at once."""
    ims = []
    for pdf, n, cap, dpi in pages:
        im = render(pdf, n, dpi)
        ImageDraw.Draw(im).text((5, 3), cap, fill=(220, 0, 0))
        ims.append(im)
    w, h = max(i.width for i in ims), max(i.height for i in ims)
    cols = min(cols, len(ims))
    sheet = Image.new("RGB", (cols * (w + 10), ((len(ims) + cols - 1) // cols) * (h + 10)), (90, 90, 90))
    for i, im in enumerate(ims):
        sheet.paste(im, ((i % cols) * (w + 10), (i // cols) * (h + 10)))
    sheet.save(out)


# ---------------------------------------------------------------- cropping
def _tidy(im, maxgap):
    """trim white border rows and shrink long blank runs to maxgap px."""
    w, h = im.size
    data = im.tobytes()
    keep, gap, started = [], 0, False
    for y in range(h):
        if min(data[y * w:(y + 1) * w]) < 235:
            if started and gap:
                keep += range(y - min(gap, maxgap), y)
            keep.append(y)
            gap, started = 0, True
        else:
            gap += 1
    out = Image.new("L", (w, len(keep) + 16), 255)
    for i, y in enumerate(keep):
        out.paste(im.crop((0, y, w, y + 1)), (0, i + 8))
    return out


def _cut(pdf, page, top, bot, out, maxgap):
    k = DPI / 72
    im = render(pdf, page, DPI).convert("L")
    im = im.crop((int(X0 * k), int(top * k), int(X1 * k), int(bot * k)))
    im = im.point(lambda v: 255 if v >= 236 else v)          # faint download-site watermarks
    _tidy(im, maxgap).save(out, optimize=True)


def _footer_top(L):
    ys = [l[1] for l in L if "UCLES" in l[4] or "© Cambridge" in l[4] or "Turn over" in l[4]]
    return min(ys) - 4 if ys else 790


def crop_mcq(papers, code, q, out):
    pdf = path(papers, code)
    if not pdf:
        raise SystemExit(f"no question paper for {code} in {papers}")
    for i, L in enumerate(lines(pdf)):
        hit = [l for l in L if l[0] < 75 and re.match(rf"{q}( |$)", l[4])]
        if i >= 2 and hit:
            top = hit[0][1] - 4
            nxt = [l[1] for l in L if l[0] < 75 and re.match(rf"{q+1}( |$)", l[4]) and l[1] > top + 10]
            _cut(pdf, i + 1, top, min(nxt) - 5 if nxt else _footer_top(L), out, 40)
            return
    raise SystemExit(f"question {q} not found in {code}")


def crop_part(papers, code, page, first, stop, out):
    """one page (or part of it) of a structured question.
    page: number, or a phrase that appears on the page. first/stop: phrase of the line to start at / stop before."""
    pdf = path(papers, code)
    if not pdf:
        raise SystemExit(f"no question paper for {code} in {papers}")
    pages = lines(pdf)
    if isinstance(page, str):
        page = next(i + 1 for i, L in enumerate(pages) if any(page in l[4] for l in L))
    L = pages[page - 1]

    def find(s):
        for l in L:
            if s in l[4]:
                return l[1]
        raise SystemExit(f"'{s}' not found on page {page} of {code}")

    top = find(first) - 1.5 if first else min(l[1] for l in L if l[1] > 58 and X0 < l[0] < X1 and l[2] < X1) - 1.5
    bot = find(stop) - 6 if stop else _footer_top(L)
    _cut(pdf, page, top, bot, out, 110)


# ---------------------------------------------------------------- mark schemes
def mcq_key(papers, code):
    """{question number: letter} from the mark scheme, or None if there is no mark scheme."""
    pdf = path(papers, code, "ms")
    if not pdf:
        return None
    return {int(a): b for a, b in re.findall(r"^\s*(\d{1,2})\s+([A-D])\s+1\s*$", text(pdf), re.M)}


def mark_scheme(papers, code, q):
    pdf = path(papers, code, "ms")
    if not pdf:
        return "NO MARK SCHEME on file"
    if code[4] == "1":
        return f"{q}: {mcq_key(papers, code).get(q)}"
    out, on = [], False
    for line in text(pdf).split("\n"):
        if re.match(rf"^\s*{q}\(", line):
            on = True
        elif re.match(rf"^\s*{q + 1}\(", line):
            on = False
        if on and line.strip() and not re.search("UCLES|PUBLISHED|Cambridge International", line):
            out.append(line)
    return "\n".join(out)


# ---------------------------------------------------------------- search
def find(papers, regex):
    pat = re.compile(regex, re.I)
    pdfs = [p for f in folders(papers) for p in glob.glob(f"{f}/*/{SUBJECT}_*_qp_*.pdf") + glob.glob(f"{f}/{SUBJECT}_*_qp_*.pdf")]
    for pdf in sorted({os.path.basename(p): p for p in pdfs}.values(), key=os.path.basename):
        code = "_".join(os.path.basename(pdf)[:-4].split("_")[1::2])
        if code[4] == "1":                                   # multiple choice: report question numbers
            qs, n = [], 1                                    # a number in the left margin starts a question
            for page in lines(pdf)[1:]:
                for x0, _, _, _, t in sorted(page, key=lambda l: (round(l[1] / 3), l[0])):
                    if x0 < 75 and re.match(rf"{n}( |$)", t):
                        qs.append([n, t])
                        n += 1
                    elif qs:
                        qs[-1][1] += " " + t
            for q, t in qs:
                if pat.search(t):
                    print(f"{code}:{q:<3} {' '.join(t.split())[:110]}")
        else:                                                # structured: report pages
            for pno, pg in enumerate(text(pdf).split("\f"), 1):
                if pno > 2 and pat.search(pg):
                    print(f"{code} page {pno:<3} {' '.join(pg.split())[:110]}")


if __name__ == "__main__":
    SUBJECT = os.environ.get("SUBJECT", "*")
    a = sys.argv[1:]
    if len(a) >= 3 and a[0] == "find":
        find(a[1], a[2])
    elif len(a) >= 4 and a[0] == "sheet":
        pages = []
        for spec in a[3:]:
            code, *rng = spec.split(":")
            for n in range(int(rng[0]), int(rng[-1]) + 1):
                pages.append((path(a[1], code), n, f"{code} p{n}", 55))
        contact_sheet(pages, a[2])
        print(a[2])
    elif len(a) == 4 and a[0] == "ms":
        print(mark_scheme(a[1], a[2], int(a[3])))
    else:
        sys.exit(__doc__)
