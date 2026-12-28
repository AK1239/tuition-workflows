"""Question images: clean crops of the DOCX screenshots, all printed at one text size."""
import os
from PIL import Image, ImageChops, ImageDraw
from common import *

SRC = "dx/Stereoisomerism_and_alkanes_Worksheet/media/image%d.png"


def q(n, name=None, crop=(0.0, 1.0), blank=(), cut=None):
    """crop = (top, bottom) fractions; blank = [(x0,y0,x1,y1)] pixel boxes to white out (old question numbers)."""
    im_ = Image.open(SRC % n).convert("RGBA")
    page = Image.new("RGB", im_.size, "white")
    page.paste(im_, (0, 0), im_)
    d = ImageDraw.Draw(page)
    for box in blank:
        d.rectangle(box, fill="white")
    if cut:                                   # drop an empty horizontal band (y0, y1)
        top, bot = page.crop((0, 0, page.width, cut[0])), page.crop((0, cut[1], page.width, page.height))
        page = Image.new("RGB", (page.width, top.height + bot.height), "white")
        page.paste(top, (0, 0))
        page.paste(bot, (0, top.height))
    w, h = page.size
    page = page.crop((0, int(h * crop[0]), w, int(h * crop[1])))
    ink = ImageChops.difference(page, Image.new("RGB", page.size, "white")).convert("L").point(lambda v: 255 if v > 40 else 0)
    x0, y0, x1, y1 = ink.getbbox()
    page = page.crop((max(x0 - 8, 0), max(y0 - 8, 0), min(x1 + 8, page.width), min(y1 + 8, page.height)))
    os.makedirs("q", exist_ok=True)
    out = f"q/{name or n}.png"
    page.save(out)
    return f'<img class="qi" src="{out}" style="width:{page.width * 0.12:.0f}mm;margin-left:0">'


def mcq(n, qhtml, letter, reason, src="", extra=""):
    return item("mcq", str(n), qhtml, ans(f"<b>{letter}</b> — {reason}" + extra), src)
