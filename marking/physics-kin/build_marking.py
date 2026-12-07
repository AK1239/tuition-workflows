#!/usr/bin/env python3
"""Marked submission - Kinematics worksheet (physics). Run: python3 marking/physics-kin/build_marking.py"""
import os, sys, shutil
HERE = os.path.dirname(os.path.abspath(__file__))
os.makedirs(os.path.join(HERE, "marked"), exist_ok=True)
ROOT = os.path.dirname(os.path.dirname(HERE))
ORG = os.path.join(ROOT, "chemistry", "organic")
sys.path.insert(0, os.path.join(ROOT, "toolkit"))
os.chdir(ORG)
from render import CSS, FOOTER            # noqa
import build as B                         # noqa
from PIL import Image, ImageDraw, ImageFont, ImageChops

RED = (200, 28, 28)
INK = (27, 42, 107)
FONT = "/System/Library/Fonts/Supplemental/Bradley Hand Bold.ttf"
M = lambda f: "file://" + f


def annotate(photo, box, marks, name, S=1.0):
    """photo: scan page png; box + mark coords in 820-wide view space."""
    im = Image.open(os.path.join(HERE, "photos", photo)).convert("RGB")
    k = im.width / 820.0
    im = im.crop(tuple(int(v * k) for v in box))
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

# ---------- drawings (handwritten look, inline SVG) ----------
def svg(w, h, body):
    return (f"<svg xmlns='http://www.w3.org/2000/svg' width='{w}' height='{h}' viewBox='0 0 {w} {h}' style='display:block;margin:2mm auto;max-width:70%'>"
            f"<g fill='none' stroke='#1b2a6b' stroke-width='2.2' stroke-linecap='round' stroke-linejoin='round' font-family=\"Bradley Hand, Noteworthy, cursive\">{body}</g></svg>")

T = lambda x, y, s, size=15: f"<text x='{x}' y='{y}' fill='#1b2a6b' stroke='none' font-size='{size}' font-weight='bold'>{s}</text>"
aircraft_path = svg(330, 150,
    "<line x1='20' y1='130' x2='310' y2='130' stroke-width='1.6'/>"
    "<circle cx='40' cy='20' r='4' fill='#1b2a6b'/>"
    "<path d='M40 20 C120 20 200 50 260 130'/>"
    "<path d='M40 20 L40 130' stroke-dasharray='4 4' stroke-width='1'/>"
    + T(52, 12, "release, 42 m/s horizontal", 12) + T(262, 120, "ground", 12))
block_graph = svg(300, 150,
    "<line x1='50' y1='20' x2='50' y2='120'/><line x1='50' y1='120' x2='270' y2='120'/>"
    "<path d='M46 28 L50 20 L54 28'/><line x1='50' y1='55' x2='250' y2='55'/><line x1='250' y1='20' x2='250' y2='120' stroke-dasharray='4 4' stroke-width='1'/>"
    + T(4, 55, "v", 15) + T(36, 136, "tX", 12) + T(244, 136, "tY", 12) + T(120, 44, "constant, non-zero", 12) + T(140, 140, "time", 12))
parcel_arrow = svg(330, 150,
    "<path d='M30 20 C140 25 230 60 290 130'/><circle cx='30' cy='20' r='4' fill='#1b2a6b'/>"
    "<circle cx='160' cy='42' r='3' fill='#1b2a6b'/><line x1='160' y1='46' x2='160' y2='100' stroke='#c81c1c' stroke-width='2.6'/><path d='M154 92 L160 102 L166 92' stroke='#c81c1c' stroke-width='2.6'/>"
    + T(168, 40, "X", 14) + T(20, 140, "acceleration = g, vertically downwards", 12))

# ---------- annotated scan crops ----------
a_q1a = annotate("s-1.png", (50, 50, 780, 210), [("tick", 700, 190)], "q1a", 0.9)
a_q1b = annotate("s-1.png", (50, 215, 780, 760), [("cross", 330, 612, 22), ("text", 370, 590, "t = √(10 / 4.9) = 1.43 s", 18),
                                                   ("cross", 345, 728, 22), ("text", 385, 700, "h = 5.7 m", 20),
                                                   ("text", 300, 295, "B: u = 3.0 m/s upward, never used", 16)], "q1b", 0.9)
a_q1c1 = annotate("s-1.png", (50, 770, 780, 1100), [("tick", 330, 845, 22), ("cross", 590, 1062, 22),
                                                     ("text", 420, 1085, "= same time (see (c)(i))", 16)], "q1c1", 0.9)
a_q1c2 = annotate("s-2.png", (30, 40, 780, 215), [("cross", 650, 72, 22), ("text", 440, 105, "SAME time", 18),
                                                   ("cross", 600, 158, 22), ("text", 580, 195, "GREATER speed", 18)], "q1c2", 0.9)
a_mcq5 = annotate("s-2.png", (30, 205, 780, 400), [("cross", 360, 362, 22), ("text", 440, 335, "24 − 3 = 21 m, so B", 18)], "mcq5", 0.9)
a_mcq6 = annotate("s-2.png", (30, 410, 780, 630), [("cross", 215, 590, 22), ("text", 320, 535, "s = ½gt² = 1.2 m, so A", 18)], "mcq6", 0.9)
a_mcq7 = annotate("s-2.png", (30, 640, 780, 890), [("cross", 215, 855, 22), ("text", 400, 765, "t = √(2h/g) = 1.6 s, so C", 18)], "mcq7", 0.9)
a_ac1 = annotate("s-3.png", (30, 55, 780, 410), [("cross", 700, 85, 22), ("text", 330, 130, "rate of change of VELOCITY", 17),
                                                   ("cross", 300, 235, 22), ("text", 340, 240, "curved (parabolic) path", 17)], "ac1", 0.9)
a_ac2 = annotate("s-3.png", (30, 410, 780, 1090), [("tick", 400, 612), ("text", 150, 700, "(iii) left blank", 16),
                                                   ("cross", 430, 968, 22), ("text", 120, 1010, "35 m/s answers (iii): credited", 17),
                                                   ("text", 120, 1045, "(iv) needs √(35² + 42²) = 55 m/s", 17)], "ac2", 0.9)
a_sky = annotate("s-4.png", (30, 55, 780, 270), [("cross", 440, 180, 22), ("text", 260, 215, "tangent at t = 9 s gives 0.9 to 1.1 m/s²", 16)], "sky", 0.9)
a_car = annotate("s-4.png", (30, 240, 780, 585), [("cross", 330, 520, 22), ("text", 70, 555, "240 m: area under v–t graph, v = p / m", 16)], "car", 0.9)
a_rock = annotate("s-4.png", (30, 585, 780, 830), [("cross", 470, 603, 22), ("tick", 340, 690, 22), ("cross", 320, 757, 22),
                                                    ("text", 120, 800, "5.0 − 1.8 = 3.2 m", 17)], "rock", 0.9)
a_tr1 = annotate("s-4.png", (30, 825, 780, 905), [("cross", 420, 845, 22), ("text", 470, 850, "decelerates", 17)], "tr1", 0.9)
a_tr2 = annotate("s-4.png", (30, 905, 780, 1005), [("cross", 440, 925, 22), ("text", 400, 955, "gradient = 0.24 m/s", 16)], "tr2", 0.9)
a_man = annotate("s-5.png", (30, 55, 780, 520), [("tick", 455, 196), ("tick", 385, 268), ("tick", 555, 500)], "man", 0.9)

# ---------- question crops ----------
q_q1ab = qcrop(1, "q_q1ab")
q_q1c = qcrop(2, "q_q1c", 100, 670)
q5 = qcrop(3, "q_mcq5", 115, 420)
q6 = qcrop(3, "q_mcq6", 432, 560)
q7 = qcrop(3, "q_mcq7", 590, 700)
q_ac_a = qcrop(4, "q_ac_a")
q_ac_b = qcrop(5, "q_ac_b")
q_wall1 = qcrop(6, "q_wall1")
q_wall2 = qcrop(7, "q_wall2", 100, 450)
q_sky = qcrop(8, "q_sky", 100, 760)
q_car = qcrop(9, "q_car", 100, 740)
q_block = qcrop(10, "q_block", 100, 820)
q_rock = qcrop(11, "q_rock", 100, 900)
q_man = qcrop(12, "q_man", 100, 940)
q_parcel = qcrop(13, "q_parcel", 100, 900)
q_kick = qcrop(14, "q_kick", 100, 730)
q_train = qcrop(15, "q_train", 100, 740)

# skydiver correction: tangent drawn on the printed graph (calibrated on the 250-dpi render)
def tangent_fix():
    im = Image.open(os.path.join(HERE, "q", "hi-08.png")).convert("RGB")
    k = im.width / 850.0
    x0, x30 = 246 * k, 643 * k
    y0, y45 = 462 * k, 165 * k
    X = lambda t: x0 + (x30 - x0) * t / 30.0
    Y = lambda v: y0 - (y0 - y45) * v / 45.0
    d = ImageDraw.Draw(im)
    d.line([(X(0), Y(26)), (X(18), Y(44))], fill=RED, width=5)
    d.line([(X(9), Y(35) - 22), (X(9), Y(35) + 22)], fill=INK, width=3)
    fo = ImageFont.truetype(FONT, 46)
    d.text((X(10.5), Y(27)), "tangent at t = 9.0 s", fill=RED, font=fo)
    d.text((X(10.5), Y(23)), "gradient = 18 / 18 = 1.0 m/s²", fill=RED, font=fo)
    im = im.crop((int(130 * k), int(150 * k), int(700 * k), int(520 * k)))
    out = os.path.join(HERE, "marked", "sky_fix.png")
    im.save(out)
    return out
sky_fix = tangent_fix()

blocks = []
PB = ""
blocks.append("<h3 class='sec'>Section A — Multiple choice</h3>")
blocks.append(qblock("MCQ 1", "Displacement at t = 20 s", "0 / 1", qimg(q5, "78%"), a_mcq5, [
    no("You chose <b>D (27 m)</b>. The area 0–16 s is +24 m, but from 16 s to 20 s the velocity is <u>negative</u>, so that area (½ × 4 × 1.5 = 3) is <b>subtracted</b>, not added."),
    ok("Correct answer: <b>B (21 m)</b>: 24 − 3 = 21 m. (Mark scheme 9702/13/MJ/25, Q5: B.)"),
    tp("Displacement is a signed quantity: area above the time axis is positive, area below is negative. Distance would add them."),
], imgw="68%"))
blocks.append(qblock("MCQ 2", "Time of fall in a vacuum tube", "0 / 1", qimg(q6, "78%"), a_mcq6, [
    no("You chose <b>B (2.5 m)</b>. You used s = ½(u + v)t with v = 9.81 m/s, but 9.81 is the <u>acceleration</u>, not the speed after 0.5 s."),
    ok("Correct answer: <b>A (1.2 m)</b>: s = ½gt² = ½ × 9.81 × 0.5² = 1.2 m. (Mark scheme 9702/13/MJ/25, Q6: A.)"),
    tp("From rest, use s = ½gt² directly. Only use ½(u + v)t if you have first found v = gt."),
], imgw="68%"))
blocks.append(PB); blocks.append(qblock("MCQ 3", "Ball released from a 12 m window", "0 / 1", qimg(q7, "78%"), a_mcq7, [
    no("You chose <b>D (2.4 s)</b>: the same slip. 9.81 was used as the final speed, but it is g."),
    ok("Correct answer: <b>C (1.6 s)</b>: t = √(2s/g) = √(2 × 12 / 9.81) = 1.56 s."),
    tp("<b>Note for Akil:</b> I could not find this question in the 9702 Paper 1 papers 2016–2025 that I checked, so this answer is my own working, not from a mark scheme."),
], imgw="68%"))

blocks.append("<h3 class='sec'>Section B — Structured questions</h3>")
blocks.append(qblock("Question 1", "Two objects released from a building · 9702/23/MJ/25 Q1 · (a) 1/1 · (b) 0/3", "1 / 8", qimg(q_q1ab, "88%"), a_q1a, [
    ok("<b>(a) Velocity:</b> “rate of change of displacement” ✓ (B1)."),
], imgw="68%"))
blocks.append("<div class='stu'><div class='lab'>(b) Calculate h — your answer</div><img src='" + M(a_q1b) + "' style='width:68%'></div>")
blocks.append("<div class='mk'><div class='lab'>MARKING</div>"
    + no("<b>(b) 0 / 3.</b> Setting up s = ut + ½at² for A with u = 0 is right, but 10 = 4.9t² gives t = √(10 / 4.9) = <b>1.4 s</b>, not √(10 − 4.9). The first C1 needs t = 1.4 s, so it is lost.")
    + no("You listed B’s u = 3.0 m/s but never used it. Object B needs its own equation (C1) with the same t: h = −(3.0 × 1.4) + ½ × 9.81 × 1.4² = <b>5.7 m</b> (A1). Your 18.2 m is more than the 10 m height A falls, which should have warned you.")
    + tp("Mark scheme: C1 t = √(2 × 10 / 9.81) = 1.4 s; C1 B: s = ut + ½at²; A1 h = 5.7 m. Alternative: h = −(3 × 1.4) + 10 = 5.7 m.") + "</div>")
blocks.append("<div class='fix'><div class='lab'>CORRECTION — (b)</div>A: 10 = ½ × 9.81 × t² → t = 1.4 s<br>B (up taken as negative displacement): h = −(3.0 × 1.4) + ½ × 9.81 × 1.4² = <b>5.7 m</b></div>")
blocks.append("<div style='break-inside:avoid'><div class='lab'>Question 1 — part (c)</div>" + qimg(q_q1c, "88%") + "</div>")
blocks.append("<div class='stu'><div class='lab'>(c)(i) your working</div><img src='" + M(a_q1c1) + "' style='width:62%'></div>")
blocks.append("<div class='stu'><div class='lab'>(c)(i) and (ii) your answers</div><img src='" + M(a_q1c2) + "' style='width:68%'></div>")
blocks.append("<div class='mk'><div class='lab'>MARKING</div>"
    + ok("You found the vertical component correctly: 6.0 cos 60° = <b>3.0 m/s</b>. That is exactly the key idea.")
    + no("<b>(c)(i) 0 / 2.</b> That 3.0 m/s is the <u>same</u> as B’s initial vertical velocity in (b), so the time to reach the ground is the <b>same</b> (B1), because the initial vertical component of velocity is the same (B1). You said “longer”.")
    + no("<b>(c)(ii) 0 / 2.</b> B starts with more total energy (the horizontal motion adds kinetic energy), the change in gravitational potential energy is the same, so the speed at the ground is <b>greater</b>. You said less, using mgh; the height is the same as in (b).")
    + tp("Mark scheme (9702/23/MJ/25): time the same; initial vertical velocity the same; initial energy greater; ΔGPE the same, so speed greater.")
    + "</div>")

blocks.append(PB); blocks.append(qblock("Question 2", "Aircraft and parcel · 9702/23/ON/24 Q1 (a), (b)(i)–(iv)", "3 / 7", qimg(q_ac_a, "86%"), a_ac1, [
    no("<b>(a) 0 / 1.</b> Acceleration is the rate of change of <b>velocity</b>, not of speed. (Speed is a scalar, acceleration is a vector.)"),
    no("<b>(b)(i) 0 / 1.</b> The parcel keeps the aircraft’s 42 m/s horizontal velocity, so the path is a <b>curve</b>: horizontal at release, then steeper (increasing negative gradient) towards the ground. A straight vertical line is wrong."),
], None))
blocks.append("<div class='fix'><div class='lab'>CORRECTION — (b)(i)</div>" + aircraft_path + "</div>")
blocks.append(PB + qimg(q_ac_b, "86%"))
blocks.append("<div class='stu'><div class='lab'>(b)(ii)–(iv) your answers</div><img src='" + M(a_ac2) + "' style='width:68%'></div>")
blocks.append("<div class='mk'><div class='lab'>MARKING</div>"
    + ok("<b>(b)(ii) 2 / 2.</b> 63 = ½ × 9.81 × t² gives t = 3.6 s (3.585 s ✓).") + "</div>")
blocks.append("<div class='mk' style='margin-top:0'>"
    + ok("<b>(b)(iii) 1 / 1.</b> You worked out the vertical component, v = √(2 × 9.81 × 63) = 35 m/s, but labelled it (iv). I have credited it here, as the working is clearly for (iii).")
    + no("<b>(b)(iv) 0 / 2.</b> The speed is the <u>resultant</u> of the vertical (35 m/s) and horizontal (42 m/s) components: speed² = 35² + 42° → <b>55 m/s</b> (C1, A1). 35 m/s alone ignores the horizontal motion.".replace("42°","42²"))
    + tp("Mark scheme (9702/23/ON/24): (a) rate of change of velocity; (i) curved path; (ii) 3.6 s; (iii) 35 m/s; (iv) 55 m/s.") + "</div>")

blocks.append(PB); blocks.append(qblock("Question 3", "Skydiver · 9702/22/MJ/24 Q2(a)(ii)", "0 / 2", qimg(q_sky, "80%"), a_sky, [
    no("You used two points, (25, 9) and (30, 25), which do not match the graph, and there is no tangent drawn. The acceleration at t = 9.0 s is the <b>gradient of the tangent</b> at that point (C1 tangent drawn, A1 gradient)."),
    ok("Mark scheme: a = gradient of tangent = Δv / Δt, e.g. (44 − 26) / (18 − 0) → accepted range <b>0.9 to 1.1 m/s²</b>."),
    tp("Draw a ruler line touching the curve at exactly t = 9.0 s, extend it across several grid squares, then read two points far apart on that line."),
], "<div class='lab'>CORRECTION — tangent at t = 9.0 s</div><img src='" + M(sky_fix) + "' style='width:75%;display:block;margin:auto'>", imgw="68%"))

blocks.append(PB); blocks.append(qblock("Question 4", "Car momentum graph · 9702/21/ON/24 Q2(b)(iv)", "0 / 2", qimg(q_car, "82%"), a_car, [
    ok("You took the area of two triangles under the graph (½ × 4 × 7.2 and ½ × 8 × 7.2), which is the right idea."),
    no("But the graph is <b>momentum</b> p against t, so its area is not distance. Convert to speed first: v = p / m, with the maximum p = 7.2 × 10⁴ N s, so v = 7.2 × 10⁴ / 1800 = 40 m/s. Then distance = area under the <u>velocity–time</u> graph = ½ × 40 × (8 + 4) = <b>240 m</b> (C1, A1)."),
    tp("Always check the axis label and units before you take an area: 43.2 m for a car in 12 s (3.6 m/s) is clearly too small to be the answer. The mark scheme also allows ½ × 72 000 × (8 + 4) / 1800 = 240 m."),
], imgw="68%"))

blocks.append(PB); blocks.append(qblock("Question 5", "Rock on a planet · 9702/21/MJ/22 Q1(b)(i)", "2 / 3", qimg(q_rock, "82%"), a_rock, [
    ok("<b>Area under the v–t graph</b> used for displacement (C1) and v = 2.4 m/s read at t = 4.0 s (C1)."),
    ok("½ × 2.5 × 4.0 = 5.0 m is the rise ✓."),
    no("½ × 1.5 × 2.4 = <b>1.8 m</b> (you wrote 3.33), and since the velocity is negative after 2.5 s the rock is <u>falling</u>, so this area is <b>subtracted</b>: 5.0 − 1.8 = <b>3.2 m</b> (A1). You added the two areas (8.33 m)."),
    tp("Mark scheme: C1 area under graph; C1 v = (−)2.4 at t = 4.0 s; A1 height = ½ × 2.5 × 4.0 − ½ × 1.5 × 2.4 = 3.2 m. Same rule as MCQ 1: area below the axis counts negative."),
    tp("Part (a) “Define velocity” was not answered; see the last section."),
], imgw="68%"))

blocks.append(qblock("Question 6", "Ball thrown from a wall · 9702/22/MJ/22 Q3(a), (b)", "4 / 4", qimg(q_man, "80%"), a_man, [
    ok("<b>(a) 2 / 2.</b> v² = u² + 2as gives s = 5.6² / (2 × 9.81) = 1.6 m, and 3.1 + 1.6 = <b>4.7 m</b> ✓ (C1, A1)."),
    ok("<b>(b) 2 / 2.</b> From the top, 4.7 = ½ × 9.81 × t², so t = <b>0.98 s</b> ✓ (C1, A1)."),
    tp("Well done: correct equation chosen, correct substitution, and a clean answer."),
], imgw="68%"))

blocks.append(PB); blocks.append(qblock("Question 7", "Toy train · 9702/22/ON/20 Q1(b)", "0 / 3", qimg(q_train, "80%"), a_tr1, [
    no("<b>(i) 0 / 1.</b> Between 0 and 1.0 s the d–t graph gets <u>less steep</u>, so the gradient (speed) is falling: the train <b>decelerates</b> (speed decreases). “Increasing speed” is the opposite."),
], None))
blocks.append("<div class='stu'><div class='lab'>(ii) your answer</div><img src='" + M(a_tr2) + "' style='width:68%'></div>")
blocks.append("<div class='mk'><div class='lab'>MARKING</div>"
    + no("<b>(ii) 0 / 2.</b> You used v = d / t = 0.31 / 2 = 0.155 m/s. That is the <u>average</u> speed over the first 2 s, not the speed <u>at</u> t = 2.0 s. On a distance–time graph, speed at an instant = <b>gradient</b> (C1): e.g. (0.56 − 0.20) / 1.5 = <b>0.24 m/s</b> (A1).")
    + tp("Mark scheme (9702/22/ON/20): (i) decelerates / speed decreases; (ii) gradient, 0.24 m/s.") + "</div>")

# ---------- not attempted ----------
blocks.append(PB + "<h3 class='sec'>Section C — Not attempted: model answers (mark-scheme verified)</h3>")
blocks.append("<div class='mk'><div class='lab'>NOT IN THE SUBMISSION — NOT COUNTED IN THE SCORE</div>"
    + "<b>These parts were left blank. Try them, then compare with the mark scheme answers below.</b></div>")
blocks.append("<div class='qh'><span class='qn'>Ball over a wall</span><span class='src'>9702/21/MJ/24 Q2(a), (b)(i), (b)(iii) · 6 marks</span><span class='score'>—</span></div>"
    + qimg(q_wall1, "86%") + qimg(q_wall2, "86%")
    + "<div class='fix'><div class='lab'>MARK SCHEME ANSWER</div>"
      "<b>(a)</b> change in displacement / time (B1)<br>"
      "<b>(i)</b> horizontal velocity = 22 cos 40° (C1); time = 36 / (22 cos 40°) = <b>2.1 s</b> (A1)<br>"
      "<b>(iii)</b> u (vertical) = 22 sin 40° = 14 m/s; s = ut + ½at² = (14 × 2.1) + (½ × −9.81 × 2.1²) = 7.8 m (C1, C1); "
      "height of wall = 7.8 + 1.2 = <b>9.0 m</b> (A1)</div>")
blocks.append(PB + "<div class='qh'><span class='qn'>Block in flight</span><span class='src'>9702/22/MJ/23 Q2(c)(iii), (iv) · 2 marks</span><span class='score'>—</span></div>"
    + qimg(q_block, "80%")
    + "<div class='fix'><div class='lab'>MARK SCHEME ANSWER</div>"
      "<b>(iii)</b> no variation: the acceleration is always vertically downwards (B1)<br>"
      "<b>(iv)</b> horizontal straight line at a non-zero value of velocity (B1)" + block_graph + "</div>")
blocks.append("<div class='qh'><span class='qn'>Rock — part (a)</span><span class='src'>9702/21/MJ/22 Q1(a) · 1 mark</span><span class='score'>—</span></div>"
    "<div class='fix'><div class='lab'>MARK SCHEME ANSWER</div>Velocity = change in displacement / time (taken) (B1)</div>")
blocks.append(PB + "<div class='qh'><span class='qn'>Parcel from a remote-controlled aircraft</span><span class='src'>9702/21/MJ/20 Q2(b) · 4 marks</span><span class='score'>—</span></div>"
    + qimg(q_parcel, "80%")
    + "<div class='fix'><div class='lab'>MARK SCHEME ANSWER</div>"
      "<b>(i)</b> arrow drawn vertically downwards from X (B1)" + parcel_arrow +
      "<b>(ii)</b> s = ut + ½at² (C1); h = ½ × 9.81 × 0.81² = <b>3.2 m</b> (A1)<br>"
      "<b>(iii)</b> d = 5.4 × 0.81 = <b>4.4 m</b> (A1)</div>")
blocks.append(PB + "<div class='qh'><span class='qn'>Ball kicked at 60°</span><span class='src'>9702/22/MJ/20 Q2(b)(i), (ii) · 4 marks</span><span class='score'>—</span></div>"
    + qimg(q_kick, "80%")
    + "<div class='fix'><div class='lab'>MARK SCHEME ANSWER</div>"
      "<b>(i)</b> u = 15 sin 60° (= 13 m/s) (C1); t = 15 sin 60° / 9.81 (C1) = <b>1.3 s</b> (A1)<br>"
      "<b>(ii)</b> the force in the horizontal direction is zero (B1), so no horizontal acceleration</div>")

rows = [("MCQ 1–3", "Displacement from v–t graph; free fall (×2)", "0 / 3"),
        ("Q1", "Two objects released from a building", "1 / 8"),
        ("Q2", "Aircraft and parcel", "3 / 7"),
        ("Q3", "Skydiver: acceleration at t = 9.0 s", "0 / 2"),
        ("Q4", "Car: distance from a momentum graph", "0 / 2"),
        ("Q5", "Rock on a planet: height at t = 4.0 s", "2 / 3"),
        ("Q6", "Ball thrown from a wall", "4 / 4"),
        ("Q7", "Toy train: d–t graph", "0 / 3")]
summary = ("<div class='cover'><h1>Marked Submission</h1><div class='kind'>Kinematics Worksheet</div>"
           "<div class='big'>10 / 32 &nbsp; <span>(31%)</span></div>"
           "<table class='toc'>" + "".join(f"<tr><td class='n'>{a}</td><td>{b_}</td><td class='c'>{c}</td></tr>" for a, b_, c in rows) + "</table>"
           "<div class='sumtxt'><p><b>Strong:</b> vertical free-fall with a clear method (Q6 full marks), the velocity definition, the vertical component of a velocity (6.0 cos 60° = 3.0 m/s) and the fall time for the parcel.</p>"
           "<p><b>To work on:</b> (1) <b>read graphs correctly:</b> area under a v–t graph is displacement (subtract area below the axis), gradient of a d–t graph is speed, and convert a momentum graph to velocity before you take an area; "
           "(2) <b>horizontal and vertical motion are independent:</b> time depends only on the vertical motion, and speed at the ground combines both components; "
           "(3) <b>definitions:</b> acceleration is rate of change of <u>velocity</u>; "
           "(4) in free fall from rest, use s = ½gt²; 9.81 is the acceleration, never the speed.</p>"
           "<p><b>Not attempted (17 marks, not counted):</b> ball over a wall, the block in flight, the parcel from the remote-controlled aircraft, the ball kicked at 60°, and “define velocity” for the rock. Model answers are at the end.</p>"
           "<p style='font-size:9.5pt;color:#555'>All answers checked against the Cambridge mark schemes: 9702/23/MJ/25, 9702/23/ON/24, 9702/21/ON/24, 9702/22/MJ/24, 9702/21/MJ/24, 9702/22/MJ/23, 9702/21/MJ/22, 9702/22/MJ/22, 9702/21/MJ/20, 9702/22/MJ/20, 9702/22/ON/20 and 9702/13/MJ/25 (MCQ). "
           "<b>Own answer, no mark scheme found:</b> MCQ 3 (12 m window). Q2(b)(iii) is credited although it was written under (iv); change it if you prefer.</p></div></div>")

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
doc = ("<!DOCTYPE html><html><head><meta charset='utf-8'><style>" + CSS + EXTRA + "</style></head><body>" + summary
       + "<div class='topic'><h2>Kinematics Worksheet — marked</h2><div class='sub'>Question, your answer (ticked), marking comments, and the correction where needed</div>"
       + "".join(blocks) + "</div></body></html>")
html = os.path.join(HERE, "_build.html")
pdf = os.path.join(HERE, "_build.pdf")
open(html, "w").write(doc)
B.to_pdf(html, pdf)
okk, msgs, pages = B.check(pdf, None)
print("pages", pages, okk)
for m in msgs:
    print(" -", m)
outdir = os.path.join(ROOT, "output", "Physics", "Kinematics")
os.makedirs(outdir, exist_ok=True)
final = os.path.join(outdir, "Kinematics Worksheet - Marked.pdf")
os.makedirs(os.path.dirname(final), exist_ok=True)
shutil.copy(pdf, final)
print(final)
