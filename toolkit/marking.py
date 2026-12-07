"""Shared code for marking jobs. A job script holds only that job's marks and comments.

    import os, sys
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "toolkit"))
    from marking import *

    job = Job(__file__)
    img = job.annotate("p1.jpg", (90, 300, 960, 980), [("tick", 215, 320), ("text", 200, 600, "no answer (B)")], "mcq")
    q = job.crop_page("w-1.png", "q1", 190, 590)            # or job.crop_pdf(pdf, "q1", page, top, bottom)
    blocks = [block("Question 1", "9701/21/MJ/21 Q6", "3 / 4", qimg(q, "82%"), stu(img, "90%"),
                    [ok("..."), no("..."), tip("...")], correction=fix("CORRECTION", "..."))]
    page1 = cover("Alkenes Worksheet", [("Q1", "Carbocations", "3 / 4")], ["<b>Strong:</b> ..."])
    job.finish(page1, blocks, "Alkenes Worksheet", "Chemistry/Organic Chemistry/<Student> - <Worksheet> - Marked.pdf")

Drawings: sk, row etc. come from common (re-exported here).
"""
import os, shutil, subprocess, sys

from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

from common import *          # noqa: F401,F403  (sk, custom, ans, tab, cis_hept2ene, ...)
from render import CSS        # noqa: E402
import build as B             # noqa: E402

ROOT = B.ROOT
RED = (200, 28, 28)
FONT = "/System/Library/Fonts/Supplemental/Bradley Hand Bold.ttf"

MARK_CSS = """
.toc td.n{width:24mm;white-space:nowrap}.toc td.c{white-space:nowrap;width:22mm}
.cover .big{font-size:34pt;font-weight:bold;color:#c62828;margin:0 0 8mm;font-family:'Bradley Hand','Noteworthy',cursive}
.cover .big span{font-size:20pt}
.sumtxt{width:80%;margin:8mm auto 0;text-align:left;font-size:11.5pt}
.score{font-family:'Bradley Hand','Noteworthy',cursive;font-weight:bold;color:#c62828;font-size:17pt}
.qh{gap:6mm;break-after:avoid}.qh .src{flex:1;text-align:right}
.qi{max-height:92mm;width:auto;max-width:100%;display:block;margin:1mm auto}
.stu{break-inside:avoid;margin:2mm 0;border:1px solid #bbb;border-radius:2mm;padding:1.5mm;background:#fafafa;text-align:center}
.stu img{display:block;margin:0 auto;border-radius:1mm}
.lab{font-size:8pt;font-weight:bold;letter-spacing:.09em;color:#555;text-align:left;margin-bottom:1mm}
.mk{break-inside:avoid;margin:2mm 0 3mm;padding:1.5mm 3mm;border-left:4px solid #6b7280;background:#f3f4f6;font-size:10.5pt}
.mk .lab{color:#555}
.ok,.no,.tp{margin:.8mm 0;padding-left:6mm;text-indent:-6mm}
.ok span{color:#2e8b3d;font-weight:bold}.no span{color:#c62828;font-weight:bold}.tp span{color:#1b2a6b;font-weight:bold}
.fix{break-inside:avoid;background:#eaf6ea;border-left:4px solid #2e8b3d;padding:2mm 3.5mm 2.5mm;margin:2mm 0 5mm;font-size:10.5pt}
.fix .lab{color:#2e8b3d}
"""


# ---------- HTML pieces ----------
def url(path):
    return "file://" + os.path.abspath(path).replace(" ", "%20")


def qimg(path, w="100%"):
    return f"<img class='qi' style='max-width:{w}' src='{url(path)}'>"


def stu(img, w="100%", label="YOUR ANSWER — marked"):
    return f"<div class='stu'><div class='lab'>{label}</div><img src='{url(img)}' style='width:{w}'></div>"


def qh(label, src, score):
    return f"<div class='qh'><span class='qn'>{label}</span><span class='src'>{src}</span><span class='score'>{score}</span></div>"


def mk(*items):
    return "<div class='mk'><div class='lab'>MARKING</div>" + "".join(items) + "</div>"


def ok(t):
    return f"<div class='ok'><span>✓</span> {t}</div>"


def no(t):
    return f"<div class='no'><span>✗</span> {t}</div>"


def tip(t):
    return f"<div class='tp'><span>➜</span> {t}</div>"


def row(*drawings):
    return "<div class='molrow'>" + "".join(drawings) + "</div>"


def fix(title, body):
    return f"<div class='fix'><div class='lab'>{title}</div>{body}</div>"


def block(label, src, score, question, answer, comments, correction=""):
    """one question: heading, question image(s), marked photo(s), marking, optional correction."""
    return qh(label, src, score) + question + answer + mk(*comments) + correction


def total(rows):
    got, out_of = (sum(float(r[2].split("/")[i]) for r in rows) for i in (0, 1))
    return got, out_of


def cover(kind, rows, paragraphs):
    """rows = [(label, description, "3 / 4")]; the total and percentage are added up from them."""
    got, out_of = total(rows)
    return ("<div class='cover'><h1>Marked Submission</h1>"
            f"<div class='kind'>{kind}</div><div class='big'>{got:g} / {out_of:g} &nbsp; <span>({round(100 * got / out_of)}%)</span></div>"
            "<table class='toc'>" + "".join(f"<tr><td class='n'>{a}</td><td>{d}</td><td class='c'>{c}</td></tr>" for a, d, c in rows)
            + "</table><div class='sumtxt'>" + "".join(f"<p>{p}</p>" for p in paragraphs) + "</div></div>")


# ---------- images ----------
def flatten(im):
    """even out a phone shadow so faint pencil stays readable."""
    g = im.convert("L")
    bg = g.resize((g.width // 8, g.height // 8)).filter(ImageFilter.MaxFilter(5)) \
        .filter(ImageFilter.GaussianBlur(6)).resize(g.size)
    flat = ImageChops.subtract(ImageChops.invert(g), ImageChops.invert(bg))
    return ImageChops.invert(flat).point(lambda v: int(255 * (max(v - 40, 0) / 215) ** 1.5)).convert("RGB")


def squeeze(im):
    """trim the margins and shorten big blank bands."""
    bg = Image.new("RGB", im.size, (255, 255, 255))
    bb = ImageChops.difference(im, bg).convert("L").point(lambda p: 255 if p > 40 else 0).getbbox()
    im = im.crop((max(bb[0] - 8, 0), max(bb[1] - 8, 0), min(bb[2] + 8, im.width), min(bb[3] + 8, im.height)))
    px = im.convert("L").point(lambda p: 0 if p > 235 else 255).load()
    blank = [all(px[x, y] == 0 for x in range(0, im.width, 2)) for y in range(im.height)]
    bands, y = [], 0
    while y < im.height:
        j = y
        while j < im.height and blank[j] == blank[y]:
            j += 1
        bands.append((y, min(j, y + 14) if blank[y] and j - y > 28 else j))
        y = j
    new = Image.new("RGB", (im.width, sum(b - a for a, b in bands)), (255, 255, 255))
    yy = 0
    for a, b in bands:
        new.paste(im.crop((0, a, im.width, b)), (0, yy))
        yy += b - a
    return new


class Job:
    def __init__(self, script):
        self.dir = os.path.dirname(os.path.abspath(script))
        for d in ("marked", "q"):
            os.makedirs(os.path.join(self.dir, d), exist_ok=True)

    def path(self, *parts):
        return os.path.join(self.dir, *parts)

    def annotate(self, photo, box, marks, name, scale=1.0, flat=False, unit=None):
        """Red marks on a crop of photos/<photo>. box and mark positions are in photo pixels.

        marks: ("tick", x, y[, size]) ("cross", x, y[, size]) ("text", x, y, "words"[, size])
               ("ring", x, y, radius) ("white", x0, y0, x1, y1)
        Default sizes follow the photo's width (unit = width / 1000).
        """
        full = Image.open(self.path("photos", photo)).convert("RGB")
        u = unit or full.width / 1000
        im = full.crop(box)
        if flat:
            im = flatten(im)
        im = im.resize((int(im.width * scale), int(im.height * scale)), Image.LANCZOS)
        d = ImageDraw.Draw(im)
        at = lambda x, y: ((x - box[0]) * scale, (y - box[1]) * scale)
        width = int(5 * scale * u + 1)
        for m in marks:
            kind, x, y = m[0], m[1], m[2]
            px, py = at(x, y)
            if kind == "tick":
                s = (m[3] if len(m) > 3 else 34 * u) * scale
                d.line([(px, py), (px + .38 * s, py + .55 * s), (px + 1.15 * s, py - .7 * s)], fill=RED, width=width, joint="curve")
            elif kind == "cross":
                s = (m[3] if len(m) > 3 else 30 * u) * scale
                d.line([(px, py), (px + s, py + s)], fill=RED, width=width)
                d.line([(px + s, py), (px, py + s)], fill=RED, width=width)
            elif kind == "text":
                size = (m[4] if len(m) > 4 else 24 * u) * scale
                d.text((px, py), m[3], fill=RED, font=ImageFont.truetype(FONT, int(size)))
            elif kind == "ring":
                r = m[3] * scale
                d.ellipse([px - r, py - r, px + r, py + r], outline=RED, width=width)
            elif kind == "white":
                d.rectangle([at(x, y), at(m[3], m[4])], fill=(255, 255, 255))
            else:
                sys.exit(f"unknown mark kind: {kind}")
        out = self.path("marked", name + ".png")
        im.save(out)
        return out

    def crop_page(self, page_png, name, top=0, bottom=1100, height=1100):
        """question crop from a page image in the job folder; top/bottom on a page `height` units tall."""
        im = Image.open(self.path(page_png)).convert("RGB")
        im = im.crop((0, int(top / height * im.height), im.width, int(bottom / height * im.height)))
        out = self.path("q", name + ".png")
        squeeze(im).save(out)
        return out

    def crop_pdf(self, pdf, name, page, top, bottom):
        """question crop straight from a PDF page; top/bottom in pixels at 100 dpi."""
        base = self.path("q", f"page{page}")
        if not os.path.exists(base + ".png"):
            subprocess.run(["pdftoppm", "-r", "200", "-f", str(page), "-l", str(page), "-singlefile", "-png", pdf, base], check=True)
        im = Image.open(base + ".png").convert("RGB")
        out = self.path("q", name + ".png")
        squeeze(im.crop((0, top * 2, im.width, bottom * 2))).save(out)
        return out

    def finish(self, cover_html, blocks, title, output, extra_css=""):
        """write HTML -> PDF, check it, make the preview sheet, copy to output/<output>."""
        doc = ("<!DOCTYPE html><html><head><meta charset='utf-8'><style>" + CSS + MARK_CSS + extra_css
               + "</style></head><body>" + cover_html
               + f"<div class='topic'><h2>{title} — marked</h2><div class='sub'>Question, your answer (ticked), marking comments, "
               "and the correction where needed</div>" + "".join(blocks) + "</div></body></html>")
        html, pdf = self.path("_build.html"), self.path("_build.pdf")
        with open(html, "w") as f:
            f.write(doc)
        if os.path.exists(pdf):
            os.remove(pdf)
        B.to_pdf(html, pdf)
        good, msgs, pages = B.check(pdf, None)
        print("OK " if good else "FAIL", pages, "pages")
        for m in msgs:
            print("   -", m)
        print("   - preview:", B.preview(pdf, self.path("_preview.png")))
        if not good:
            sys.exit(1)
        final = os.path.join(ROOT, "output", output)
        os.makedirs(os.path.dirname(final), exist_ok=True)
        shutil.copy(pdf, final)
        print("   ->", final)
