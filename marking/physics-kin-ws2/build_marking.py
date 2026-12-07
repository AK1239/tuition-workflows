#!/usr/bin/env python3
"""Marked submission - Kinematics Worksheet 2. Run: python3 marking/physics-kin-ws2/build_marking.py"""
import os, sys, shutil, random, re
HERE = os.path.dirname(os.path.abspath(__file__))
os.makedirs(os.path.join(HERE, "marked"), exist_ok=True)
ROOT = os.path.dirname(os.path.dirname(HERE))
ORG = os.path.join(ROOT, "chemistry", "organic")
sys.path.insert(0, os.path.join(ROOT, "toolkit"))
os.chdir(ORG)
from render import CSS, FOOTER            # noqa
import build as B                         # noqa
from PIL import Image, ImageDraw, ImageFont, ImageChops, ImageEnhance

RED = (200, 28, 28)
INK = (27, 42, 107)
FONT = "/System/Library/Fonts/Supplemental/Bradley Hand Bold.ttf"
M = lambda f: "file://" + f


def annotate(photo, box, marks, name, S=1.0):
    """photo: scan page png; box + mark coords in 820-wide view space."""
    im = Image.open(os.path.join(HERE, "photos", photo)).convert("RGB")
    k = im.width / 820.0
    im = im.crop(tuple(int(v * k) for v in box))
    if photo == "p4.jpg":  # very faint scan: darken the pencil/pen strokes
        im = ImageEnhance.Contrast(im.point(lambda p: int(255 * (p / 255) ** 2.6))).enhance(1.15)
    w, h = im.size
    im = im.resize((int(w * S), int(h * S)), Image.LANCZOS)
    d = ImageDraw.Draw(im)
    f = k * S
    P = lambda x, y: ((x - box[0]) * f, (y - box[1]) * f)
    for m in marks:
        kind, x, y = m[0], m[1], m[2]
        px, py = P(x, y)
        if kind == "tick":
            s = (m[3] if len(m) > 3 else 24) * f
            d.line([(px, py), (px + .38 * s, py + .55 * s), (px + 1.15 * s, py - .7 * s)], fill=RED, width=int(4 * f + 1), joint="curve")
        elif kind == "cross":
            s = (m[3] if len(m) > 3 else 22) * f
            d.line([(px, py), (px + s, py + s)], fill=RED, width=int(4 * f + 1))
            d.line([(px + s, py), (px, py + s)], fill=RED, width=int(4 * f + 1))
        elif kind == "text":
            fo = ImageFont.truetype(FONT, int((m[4] if len(m) > 4 else 17) * f))
            d.text((px, py), m[3], fill=RED, font=fo)
    out = os.path.join(HERE, "marked", name + ".png")
    im.save(out)
    return out


def qcrop(page, name, y0=None, y1=None, hi=False):
    """crop printed question from worksheet page; y in 850x1100 space; trims whitespace; drops footer."""
    f = os.path.join(HERE, "q", ("hi-%02d.png" if hi else "w-%02d.png") % page)
    im = Image.open(f).convert("RGB")
    W, H = im.size
    ys0 = int((y0 or 0) / 1100 * H)
    ys1 = int((y1 or 1000) / 1100 * H)
    im = im.crop((0, ys0, W, ys1))
    bg = Image.new("RGB", im.size, (255, 255, 255))
    bbox = ImageChops.difference(im, bg).convert("L").point(lambda p: 255 if p > 40 else 0).getbbox()
    pad = 8
    im = im.crop((max(bbox[0] - pad, 0), max(bbox[1] - pad, 0), min(bbox[2] + pad, W), min(bbox[3] + pad, im.height)))
    # collapse long blank runs (answer lines left empty) to keep the crop compact
    g = im.convert("L").point(lambda p: 0 if p > 235 else 255)
    px = g.load()
    blank = [all(px[x, y] == 0 for x in range(0, im.width, 2)) for y in range(im.height)]
    rows, y = [], 0
    while y < im.height:
        if blank[y]:
            j = y
            while j < im.height and blank[j]:
                j += 1
            rows.append((y, min(j, y + 14) if j - y > 28 else j))
            y = j
        else:
            j = y
            while j < im.height and not blank[j]:
                j += 1
            rows.append((y, j))
            y = j
    new = Image.new("RGB", (im.width, sum(b - a for a, b in rows)), (255, 255, 255))
    yy = 0
    for a, b in rows:
        new.paste(im.crop((0, a, im.width, b)), (0, yy)); yy += b - a
    out = os.path.join(HERE, "q", name + ".png")
    new.save(out)
    return out


def qimg(path, w="100%"):
    return f"<img class='qi' style='max-width:{w}' src='{M(path)}'>"


def qblock(label, src, score, qhtml, img, comments, fix=None, imgw="100%"):
    h = [f"<div class='qh'><span class='qn'>{label}</span><span class='src'>{src}</span><span class='score'>{score}</span></div>"]
    h.append(f"<div class='qb'>{qhtml}</div>")
    if img:
        h.append(f"<div class='stu'><div class='lab'>YOUR ANSWER — marked</div><img src='{M(img)}' style='width:{imgw}'></div>")
    h.append("<div class='mk'><div class='lab'>MARKING</div>" + "".join(comments) + "</div>")
    if fix:
        h.append(f"<div class='fix'>{fix}</div>")
    return "".join(h)


ok = lambda t: f"<div class='ok'><span>✓</span> {t}</div>"
no = lambda t: f"<div class='no'><span>✗</span> {t}</div>"
tp = lambda t: f"<div class='tp'><span>➜</span> {t}</div>"
ms = lambda t: f"<div class='lab' style='margin-top:1.5mm'>MARK SCHEME — {t}</div>"


# ---------- annotated scan crops (coords in 820-wide view of each scan) ----------
a1 = annotate("p1.jpg", (60, 340, 700, 690), [("tick", 420, 660)], "m1", 0.6)
a2 = annotate("p1.jpg", (50, 695, 700, 985), [("cross", 400, 945), ("text", 440, 940, "C", 30)], "m2", 0.6)
a3 = annotate("p2.jpg", (30, 100, 520, 150), [("tick", 140, 125)], "m3", 0.6)
a5 = annotate("p2.jpg", (30, 170, 520, 420), [("tick", 300, 398), ("tick", 330, 325, 20)], "m5", 0.6)
a6 = annotate("p2.jpg", (30, 435, 560, 650), [("tick", 305, 625)], "m6", 0.6)
a9 = annotate("p2.jpg", (30, 705, 520, 752), [("tick", 320, 728)], "m9", 0.6)
a10 = annotate("p2.jpg", (30, 772, 520, 822), [("tick", 300, 796)], "m10", 0.6)
a11 = annotate("p2.jpg", (30, 835, 730, 1085), [("tick", 600, 1025)], "m11", 0.6)
a14 = annotate("p3.jpg", (0, 45, 640, 295), [("tick", 330, 100, 20), ("cross", 240, 240), ("text", 280, 215, "not finished:", 20),
                                             ("text", 280, 245, "s = 9.19² / (2 × 9.81) = 4.3 m, C", 20)], "m14", 0.6)
st1 = annotate("p3.jpg", (0, 485, 820, 885), [("cross", 620, 590, 20), ("text", 650, 590, "1.80 m,", 20), ("text", 650, 616, "not 18 m", 20),
                                              ("cross", 772, 712, 18), ("text", 600, 850, "t = 0.37 s", 22)], "st1", 0.9)
st2 = annotate("p3.jpg", (0, 930, 820, 1193), [("tick", 540, 1090, 22), ("tick", 780, 1135, 22), ("text", 90, 1160, "ecf from (i): true value 3.6 m/s", 20)], "st2", 0.9)
th1 = annotate("p4.jpg", (60, 110, 700, 580), [("tick", 460, 555), ("tick", 410, 450, 20), ("text", 270, 390, "this is s, not a", 18)], "th1", 0.75)
th2 = annotate("p4.jpg", (60, 580, 700, 800), [("cross", 450, 640), ("text", 480, 650, "straight line,", 20), ("text", 480, 678, "starting above 0", 20)], "th2", 0.75)
car = annotate("p4.jpg", (30, 910, 560, 1050), [("cross", 150, 1005), ("text", 200, 1005, "36 / 338 = 0.11 s", 22)], "car", 0.75)
cy1 = annotate("p5.jpg", (0, 20, 760, 175), [("tick", 640, 80, 22), ("cross", 240, 135), ("text", 280, 135, "cm/s², so 0.040 m/s²", 22)], "cy1", 0.9)
cy2 = annotate("p5.jpg", (0, 190, 760, 450), [("tick", 600, 255, 22), ("text", 595, 305, "these are cm", 18), ("cross", 650, 420),
                                              ("text", 330, 370, "0.32 − 0.20 = 0.12 m", 22)], "cy2", 0.9)
bk1 = annotate("p5.jpg", (0, 465, 760, 710), [("tick", 570, 500), ("tick", 570, 590), ("tick", 600, 668)], "bk1", 0.9)
bk2 = annotate("p5.jpg", (0, 730, 760, 995), [("tick", 380, 790, 22), ("cross", 450, 840), ("text", 485, 840, "15 N is the weight", 20),
                                              ("cross", 400, 945), ("text", 460, 950, "15 × 5.1 = 77 J", 22)], "bk2", 0.9)
bk3 = annotate("p5.jpg", (0, 1010, 760, 1160), [("cross", 715, 1065), ("text", 150, 1118, "points not on the line: a = 6.8 / 2.0 = 3.4 m/s²", 20)], "bk3", 0.9)
g1 = annotate("p6.jpg", (20, 55, 810, 540), [("tick", 330, 80, 22), ("cross", 255, 425, 18), ("text", 560, 330, "Y must end at", 19), ("text", 560, 355, "(0.98 s, −4.8)", 19),
                                             ("tick", 450, 95, 22), ("cross", 750, 135, 20), ("text", 560, 155, "stop X at 0.98 s", 19),
                                             ("tick", 560, 495, 22)], "g1", 0.9)
g2 = annotate("p6.jpg", (40, 600, 640, 735), [("tick", 400, 690), ("tick", 500, 695)], "g2", 0.9)

# ---------- corrections drawn on the printed axes (850-wide page space) ----------
def onpage(page, box, lines, texts, name):
    im = Image.open(os.path.join(HERE, "q", "w-%02d.png" % page)).convert("RGB")
    k = im.width / 850.0
    d = ImageDraw.Draw(im)
    rnd = random.Random(name)
    for (x0, y0, x1, y1) in lines:
        pts = [((x0 + (x1 - x0) * i / 14) * k + rnd.uniform(-1.3, 1.3), (y0 + (y1 - y0) * i / 14) * k + rnd.uniform(-1.3, 1.3)) for i in range(15)]
        d.line(pts, fill=INK, width=6, joint="curve")
    for x, y, s in texts:
        d.text((x * k, y * k), s, fill=INK, font=ImageFont.truetype(FONT, int(13 * k)))
    out = os.path.join(HERE, "marked", name + ".png")
    im.crop(tuple(int(v * k) for v in box)).save(out)
    return out

fx_speed = onpage(5, (320, 618, 510, 775), [(378, 690, 483, 640)], [(361, 681, "u"), (415, 636, "8.7")], "fx_speed")
X = lambda t: 298 + 327 * t
Y = lambda v: 711 - (711 - 548) * v / 5.0
fx_golf = onpage(10, (190, 535, 660, 885), [(X(0), Y(4.8), X(.98), Y(-4.8)), (X(0), Y(3.6), X(.98), Y(3.6))],
                 [(X(.8), Y(3.6) - 20, "X"), (X(.8), Y(-2.4), "Y")], "fx_golf")
img = lambda p, w: f"<img src='{M(p)}' style='width:{w};display:block;margin:auto'>"

# ---------- printed question crops ----------
def Q(page, name, y0, y1, w="100%", mh="92mm"):
    return f"<img class='qi' style='max-width:{w};max-height:{mh}!important' src='{M(qcrop(page, name, y0, y1))}'>"

SRC = "Kinematics Worksheet 2"
def block(*a, **k):
    return "<div class='one'>" + qblock(*a, **k) + "</div>"
def stu(label, p, w):
    return f"<div class='stu'><div class='lab'>{label}</div><img src='{M(p)}' style='width:{w}'></div>"
def mk(*c):
    return "<div class='mk'><div class='lab'>MARKING</div>" + "".join(c) + "</div>"
def head(label, src, score):
    return f"<div class='qh'><span class='qn'>{label}</span><span class='src'>{src}</span><span class='score'>{score}</span></div>"
PB = "<div style='break-before:page'></div>"
def pair(*h):
    b.append("<div class='one'>" + "".join(h) + "</div>")

b = ["<h3 class='sec'>Section A — Multiple choice</h3>"]
mcq = [
 ("Q1", "your 1", "1 / 1", Q(1, "m1", 150, 228, "82%"), a1, "48%", [ok("<b>B</b>. u = v − at, rearranged clearly from a = (v − u) / t.")]),
 ("Q2", "your 2", "0 / 1", Q(1, "m2", 260, 490, "62%"), a2, "46%", [no("You chose D. Correct answer: <b>C</b>. With no air resistance there is no horizontal force, so horizontal velocity is <b>constant</b>; the only force is weight, so the vertical acceleration is <b>constant, g downwards</b>, all the way up and down."),
                                                                tp("It is the vertical <u>velocity</u> that decreases then increases, not the acceleration.")]),
 ("Q3", "your 3", "1 / 1", Q(1, "m3", 528, 620, "72%"), a3, "36%", [ok("<b>D</b>. Velocity is the rate of change of <u>displacement</u>, not distance.")]),
 ("Q5", "your 4", "1 / 1", Q(1, "m5", 650, 950, "60%"), a5, "36%", [ok("<b>B (45 m)</b>. Rectangle 24 m + triangle 21 m. Neat area method.")]),
 ("Q6", "your 5", "1 / 1", Q(2, "m6", 108, 325, "68%"), a6, "40%", [ok("<b>D</b>. u sin θ is only the <u>initial</u> vertical component; it changes because of g.")]),
 ("Q9", "your 6", "1 / 1", Q(2, "m9", 340, 615, "56%"), a9, "34%", [ok("<b>C</b>. At rest at R (v = 0); zero acceleration at Q (gradient = 0).")]),
 ("Q10", "your 7", "1 / 1", Q(3, "m10", 112, 590, "58%"), a10, "34%", [ok("<b>A</b>. Acceleration is never negative, so velocity keeps increasing, steepest where a is largest.")]),
 ("Q11", "your 8", "1 / 1", Q(3, "m11", 608, 675, "82%"), a11, "46%", [ok("<b>B (2.8 m/s)</b>. v² = 0 + 2 × 9.81 × 0.40."),
                                                                  tp("Square-root the <u>whole</u> right side: v = √(2 × 9.8 × 0.4). Do not write √v² = 0 + √… line by line.")]),
 ("Q14", "your 9", "0 / 1", Q(3, "m14", 695, 878, "70%"), a14, "46%", [ok("Vertical component 12 sin 50° = 9.19 m/s is correct."),
                                                                   no("No answer chosen. At the top v = 0: 0 = 9.19² − 2 × 9.81 × s gives s = 4.3 m, <b>C</b>."),
                                                                   tp("Never leave an MCQ blank. You had done the hard part.")]),
]
for lab, yn, sc, q, a, w, c in mcq:
    q = re.sub(r"max-width:(\d+)%", lambda m: f"max-width:{int(int(m[1]) * .9)}%", q)
    b.append(block(f"MCQ {lab}", f"{SRC} · {yn} on your pages", sc, q, a, c, imgw=w))

b.append("<h3 class='sec'>Section B — Structured questions</h3>")
b.append(head("Question 11", "Steel ball off a table · your 10(a)", "2 / 3") + Q(4, "s11", 120, 905, "66%", "112mm"))
pair(stu("(a)(i) your answer — marked", st1, "68%"), mk(no("<b>(i) 0 / 1.</b> t = d / v is the right method, but 180 cm = <b>1.80 m</b>, not 18 m. t = 1.80 / 4.9 = <b>0.37 s</b>."),
            tp("Horizontal motion has constant velocity, so only t = d / v is needed. Your first crossed-out lines mixed horizontal distance with g.")))
pair(stu("(a)(ii) your answer — marked", st2, "72%"), mk(ok("<b>(ii) 2 / 2.</b> v = u + at with u = 0 vertically. Your 36 m/s follows correctly from your time, so the marks are carried forward (ecf)."),
            tp("Correct value: 9.81 × 0.367 = <b>3.6 m/s</b>. A steel ball falling off a table cannot reach 36 m/s: check that answers are sensible.")))

b.append(head("Question 13", "Ball thrown downwards · your 11", "2 / 3") + Q(5, "s13", 112, 790, "66%", "108mm"))
pair(stu("(a) your answer — marked", th1, "52%"), mk(ok("<b>(a) 2 / 2.</b> u = √(8.7² − 2 × 9.81 × 1.5) = <b>6.8 m/s</b>."), tp("In your list, 1.5 is the distance s, not a.")))
pair(stu("(d) your sketch (labelled b) — marked", th2, "52%"), mk(no("<b>(d) 0 / 1.</b> The ball is <u>thrown</u>, so the speed at t = 0 is u, not zero. Acceleration is constant (g), so the graph is a <b>straight line with positive gradient</b> up to 8.7 m/s at T. It does not fall back to zero: the graph stops as the ball hits the ground.")))
b.append("<div class='fix'><div class='lab'>CORRECTION — (d)</div>" + img(fx_speed, "38%") + "</div>")

b.append(head("Question 16", "Toy car and its horn · your (c)", "0 / 2") + Q(6, "s16", 110, 625, "68%", "100mm"))
pair(stu("(c) your answer — marked", car, "52%"), mk(no("<b>(c) 0 / 2.</b> Not answered. v = fλ is not needed: this is only distance ÷ speed of sound.")))
b.append("<div class='fix'><div class='lab'>CORRECTION — (c)</div>Distance of car from child at 4.0 s = area under graph = ½ × 2.0 × 12 + 2.0 × 12 = <b>36 m</b><br>Time for sound = 36 / 338 = <b>0.11 s</b></div>")

b.append(head("Question 22(b)", "Cylinder moved through water · your 12", "2 / 4") + Q(7, "s22", 112, 875, "66%", "108mm"))
pair(stu("(i) your answer — marked", cy1, "68%"), mk(ok("Gradient method correct (1 mark)."),
            no("<b>(i) 1 / 2.</b> The axis is in <b>cm s⁻¹</b>, so the gradient is 4.0 cm s⁻² = <b>0.040 m s⁻²</b>.")))
pair(stu("(ii) your answer — marked", cy2, "68%"), mk(ok("Area under the graph = 20 (1 mark)."),
            no("<b>(ii) 1 / 2.</b> The area is 20 <b>cm</b> = 0.20 m. The cylinder moves <u>upwards</u>, so its depth gets smaller: 0.32 − 0.20 = <b>0.12 m</b>."),
            tp("Check the units on both axes before any gradient or area.")))

b.append(head("Question 28(b)", "Block carried by an aircraft · your 13", "4 / 7") + Q(8, "s28a", 110, 900, "72%", "150mm"))
b.append(Q(9, "s28b", 105, 755, "70%", "92mm"))
pair(stu("(i) 1. your answer — marked", bk1, "66%"), mk(ok("<b>(i) 1. 3 / 3.</b> 6.8 m down, then 1.7 m up, so <b>5.1 m downwards</b>. Excellent: you subtracted the areas and gave the direction.")))
pair(stu("(i) 2. your answer — marked", bk2, "66%"), mk(ok("ΔE = mgh is the right equation (1 mark)."),
            no("<b>(i) 2. 1 / 2.</b> 15 N is already the <u>weight</u> (mg), so do not multiply by 9.81 again: ΔE = 15 × 5.1 = <b>77 J</b> (a decrease)."),
            tp("Newtons = weight; kilograms = mass.")))
pair(stu("(ii) your answer (labelled iii) — marked", bk3, "66%"), mk(no("<b>(ii) 0 / 2.</b> Acceleration = gradient, but (0, 2) and (3.2, 3) are not points on this line. The line is straight, so use two clear points, e.g. (0, −6.8) and (2.0, 0): a = 6.8 / 2.0 = <b>3.4 m s⁻²</b>.")))

b.append(head("Question 31", "Golf ball · your 31", "4 / 6") + Q(10, "s31", 112, 925, "78%", "170mm") + Q(11, "s31c", 112, 735, "70%"))
pair(stu("(b) your graph — marked", g1, "74%"), mk(ok("<b>(b)(i) 1 / 2.</b> Y is a straight line starting at 4.8 m/s with negative gradient, zero labelled 0.49 s."),
            no("It must continue only to <b>(0.98 s, −4.8 m/s)</b>. Yours crosses the axis near the 0.1 mark on your own scale and runs past −5."),
            ok("<b>(b)(ii) 1 / 2.</b> v<sub>x</sub> = √(6.0² − 4.8²) = 3.6 m/s, drawn as a horizontal line."),
            no("X must stop when the ball lands, at <b>t = 0.98 s</b>."),
            tp("Use the printed grid (or graph paper) with an even time scale. Your values above zero are also written with minus signs.")))
b.append("<div class='fix'><div class='lab'>CORRECTION — (b)</div>" + img(fx_golf, "72%") + "</div>")
pair(stu("(c) your answer (labelled ii) — marked", g2, "60%"), mk(ok("<b>(c) 2 / 2.</b> s = 4.8 × 0.49 − ½ × 9.81 × 0.49² = <b>1.17 m</b> (1.2 m).")))

rows = [("MCQ", "Q1–Q14 (nine questions)", "7 / 9"), ("Q11", "Steel ball off a table", "2 / 3"),
        ("Q13", "Ball thrown downwards", "2 / 3"), ("Q16", "Toy car and its horn", "0 / 2"),
        ("Q22(b)", "Cylinder moved through water", "2 / 4"), ("Q28(b)", "Block carried by an aircraft", "4 / 7"),
        ("Q31", "Golf ball", "4 / 6")]
summary = ("<div class='cover'><h1>Marked Submission</h1><div class='kind'>Kinematics — Worksheet 2</div>"
           "<div class='big'>21 / 34 &nbsp; <span>(62%)</span></div>"
           "<table class='toc'>" + "".join(f"<tr><td class='n'>{x}</td><td>{y}</td><td class='c'>{z}</td></tr>" for x, y, z in rows) + "</table>"
           "<div class='sumtxt'><p><b>Strong:</b> MCQs (7 of 9), areas under velocity–time graphs including the part below the axis, v² = u² + 2as, and resolving velocities.</p>"
           "<p><b>To work on:</b> (1) <b>units:</b> cm to m, and cm s⁻¹ on a graph axis; N is weight, not mass; "
           "(2) <b>reading and sketching graphs:</b> use points that lie on the line, start and stop sketches at the correct values; "
           "(3) <b>check the answer is sensible</b> (36 m/s off a table, 4 m s⁻² for a cylinder in water); "
           "(4) never leave a question blank.</p></div></div>")
EXTRA = """
.toc td.n{width:24mm;white-space:nowrap}
.cover .big{font-size:34pt;font-weight:bold;color:#c62828;margin:0 0 4mm;font-family:'Bradley Hand','Noteworthy',cursive}
.cover .big span{font-size:20pt}
.sumtxt{width:86%;margin:5mm auto 0;text-align:left;font-size:10pt;line-height:1.3}.qh{break-after:avoid}.qi{max-height:120mm;width:auto;max-width:100%}
.score{font-family:'Bradley Hand','Noteworthy',cursive;font-weight:bold;color:#c62828;font-size:17pt}
.qh{gap:6mm}.qh .src{flex:1;text-align:right;font-size:9.5pt}
.qb{margin:1mm 0 2mm}
.qi{display:block;margin:1mm auto}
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

EXTRA += ".one{break-inside:avoid}.qi{max-height:92mm!important;width:auto}.stu{padding:1mm}.mk{margin:1.5mm 0 2mm}.qh{margin-top:2mm}"
doc = ("<!DOCTYPE html><html><head><meta charset='utf-8'><style>" + CSS + EXTRA + "</style></head><body>" + summary
       + "<div class='topic'><h2>Kinematics Worksheet 2 — marked</h2><div class='sub'>Question, your answer (ticked), marking comments, and the correction where needed</div>"
       + "".join(b) + "</div></body></html>")
html = os.path.join(HERE, "_build.html")
pdf = os.path.join(HERE, "_build.pdf")
open(html, "w").write(doc)
B.to_pdf(html, pdf)
okk, msgs, pages = B.check(pdf, None)
print("pages", pages, okk, msgs)
outdir = os.path.join(ROOT, "output", "Physics", "Kinematics")
os.makedirs(outdir, exist_ok=True)
final = os.path.join(outdir, "Kinematics Worksheet 2 - Marked.pdf")
os.makedirs(os.path.dirname(final), exist_ok=True)
shutil.copy(pdf, final)
print(final)
