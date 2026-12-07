#!/usr/bin/env python3
"""Marked submission: Introduction to Organic - Worksheet 1.
Run:  python3 marking/intro-organic-ws1/build_marking.py
"""
import os, sys, shutil, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, "toolkit"))
from common import sk                      # noqa
from render import CSS                     # noqa
import build as B                          # noqa  (to_pdf, check)
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops

RED = (200, 28, 28)
FONT = "/System/Library/Fonts/Supplemental/Bradley Hand Bold.ttf"
S2 = 1.2
M = lambda f: "file://" + f.replace(" ", "%20")
QPDF = os.path.join(ROOT, "output", "Chemistry", "Introduction to Organic",
                    "Introduction to Organic - Worksheet 1 - Questions.pdf")
if not os.path.exists(QPDF):             # output/ is not in git: build it on a new PC
    subprocess.run([sys.executable, os.path.join(ROOT, "toolkit", "build.py"),
                    os.path.join(ROOT, "chemistry", "intro_organic")], check=True)
QDIR = os.path.join(HERE, "q")
os.makedirs(QDIR, exist_ok=True)
os.makedirs(os.path.join(HERE, "marked"), exist_ok=True)


def q(name, page, top, bottom, w="100%"):
    """crop a question from the questions PDF (coordinates at 100 dpi)."""
    base = os.path.join(QDIR, f"page{page}")
    if not os.path.exists(base + ".png"):
        subprocess.run(["pdftoppm", "-r", "200", "-f", str(page), "-l", str(page), "-singlefile",
                        "-png", QPDF, base], check=True)
    out = os.path.join(QDIR, name + ".png")
    Image.open(base + ".png").crop((100, top * 2, 1550, bottom * 2)).save(out)
    return f"<img class='qimg' src='{M(out)}' style='width:{w}'>"


def flatten(im):
    """even out the phone shadow so faint pencil stays readable."""
    g = im.convert("L")
    bg = g.resize((g.width // 8, g.height // 8)).filter(ImageFilter.MaxFilter(5)) \
        .filter(ImageFilter.GaussianBlur(6)).resize(g.size)
    flat = ImageChops.invert(g)
    flat = ImageChops.subtract(flat, ImageChops.invert(bg))
    flat = ImageChops.invert(flat).point(lambda v: int(255 * (max(v - 40, 0) / 215) ** 1.5))
    return flat.convert("RGB")


def annotate(photo, box, marks, name):
    im = flatten(Image.open(os.path.join(HERE, "photos", photo)).convert("RGB").crop(box))
    im = im.resize((int(im.width * S2), int(im.height * S2)), Image.LANCZOS)
    d = ImageDraw.Draw(im)
    P = lambda x, y: ((x - box[0]) * S2, (y - box[1]) * S2)
    for m in marks:
        kind, x, y = m[0], m[1], m[2]
        px, py = P(x, y)
        if kind == "white":
            d.rectangle([P(x, y), P(m[3], m[4])], fill=(255, 255, 255))
        elif kind == "tick":
            s = (m[3] if len(m) > 3 else 50) * S2
            d.line([(px, py), (px + .38 * s, py + .55 * s), (px + 1.15 * s, py - .7 * s)], fill=RED, width=8, joint="curve")
        elif kind == "cross":
            s = (m[3] if len(m) > 3 else 46) * S2
            d.line([(px, py), (px + s, py + s)], fill=RED, width=8)
            d.line([(px + s, py), (px, py + s)], fill=RED, width=8)
        elif kind == "text":
            f = ImageFont.truetype(FONT, int((m[4] if len(m) > 4 else 36) * S2))
            d.text((px, py), m[3], fill=RED, font=f)
    out = os.path.join(HERE, "marked", name + ".png")
    im.save(out)
    return out


ok = lambda t: f"<div class='ok'><span>✓</span> {t}</div>"
no = lambda t: f"<div class='no'><span>✗</span> {t}</div>"
tp = lambda t: f"<div class='tp'><span>➜</span> {t}</div>"
row = lambda *a: "<div class='molrow'>" + "".join(a) + "</div>"


def head(label, src, score):
    return f"<div class='qh'><span class='qn'>{label}</span><span class='src'>{src}</span><span class='score'>{score}</span></div>"


def photo(img, w, lab="YOUR ANSWER — marked"):
    return f"<div class='stu'><div class='lab'>{lab}</div><img src='{M(img)}' style='width:{w}'></div>"


def marking(*c):
    return "<div class='mk'><div class='lab'>MARKING</div>" + "".join(c) + "</div>"


def fix(title, body):
    return f"<div class='fix'><div class='lab'>{title}</div>{body}</div>"


def block(label, src, score, qhtml, img, w, comments, correction="", pre=""):
    # question heading + question stay together; answer and marking follow
    return (f"<div class='keep'>{pre}{head(label, src, score)}<div class='qb'>{qhtml}</div>{photo(img, w)}"
            + marking(*comments) + "</div>" + correction)


def sect(topic, sub):
    return f"<div class='topic'><h2>{topic}</h2><div class='sub'>{sub}</div></div>"


# ---------------- annotated crops ----------------
a_t1q1 = annotate("p4.jpg", (90, 1190, 800, 1340), [
    ("cross", 350, 1255, 46), ("text", 440, 1255, "not attempted", 38)], "t1q1")
a_t1q23 = annotate("p4.jpg", (90, 1350, 1420, 1675), [
    ("tick", 1355, 1385, 38), ("tick", 640, 1463, 38), ("tick", 905, 1463, 38), ("tick", 1360, 1450, 38),
    ("tick", 1360, 1550, 38), ("tick", 500, 1625, 38)], "t1q23")
a_t1q4 = annotate("p4.jpg", (90, 1700, 1420, 1885), [
    ("tick", 500, 1775), ("tick", 780, 1775), ("tick", 1180, 1775)], "t1q4")
a_t1q5 = annotate("p3.jpg", (140, 190, 1150, 650), [
    ("tick", 505, 340), ("tick", 815, 340), ("tick", 1075, 340), ("tick", 410, 545),
    ("text", 520, 480, "one isomer missing:", 38), ("text", 520, 535, "2,3-dimethylbutane", 38),
    ("cross", 940, 505, 40)], "t1q5")
a_t1q6 = annotate("p3.jpg", (100, 720, 800, 1125), [
    ("tick", 360, 835), ("tick", 640, 900), ("tick", 700, 985), ("tick", 480, 1040), ("tick", 700, 1105, 38)], "t1q6")
a_t1q7 = annotate("p3.jpg", (150, 1190, 1380, 1490), [
    ("tick", 390, 1355), ("tick", 700, 1360), ("tick", 990, 1350)], "t1q7")
a_t2q1 = annotate("p2.jpg", (170, 190, 1130, 400), [
    ("tick", 590, 345), ("tick", 935, 345), ("text", 760, 222, "hept-1-ene and hept-3-ene", 34)], "t2q1")
a_t2q2 = annotate("p2.jpg", (170, 490, 1130, 830), [
    ("tick", 465, 605), ("cross", 760, 625, 40), ("tick", 435, 755), ("cross", 790, 760, 40),
    ("text", 840, 545, "no names,", 36), ("text", 840, 590, "no type", 36)], "t2q2")
a_t2q3 = annotate("p2.jpg", (170, 1000, 1330, 1385), [
    ("tick", 490, 1140), ("tick", 855, 1140), ("tick", 1235, 1140), ("tick", 690, 1280),
    ("text", 480, 1330, "= hex-2-ene, numbered from other end", 30)], "t2q3")
a_t2q4 = annotate("p2.jpg", (170, 1420, 800, 1700), [
    ("cross", 440, 1590, 46), ("text", 510, 1590, "not attempted", 34)], "t2q4")
a_t2q5a = annotate("p1.jpg", (140, 220, 1380, 625), [
    ("cross", 790, 305, 40), ("cross", 1300, 330, 40), ("text", 440, 300, "not asked", 30),
    ("text", 560, 565, "all three are pentan-ols, not 2-methylbutane", 32)], "t2q5a")
a_t2q5b = annotate("p1.jpg", (140, 650, 1380, 850), [
    ("cross", 465, 715, 40), ("text", 540, 680, "no OH drawn", 34), ("cross", 1100, 720, 40)], "t2q5b")
a_t3 = annotate("p1.jpg", (130, 1190, 800, 1295), [
    ("cross", 580, 1230, 46), ("text", 640, 1235, "pentanal", 34)], "t3q1")


def mcqs(items, pre=""):
    """one block per MCQ: question, student's own line, marking."""
    for i, (n, qimg, photo_name, box, marks, right, text) in enumerate(items):
        img = annotate(photo_name, box, marks, f"mcq_{qimg[0]}")
        b.append(block(f"MCQ {n}", "Section A", "1 / 1" if right else "0 / 1", q(*qimg), img,
                       f"{(box[2] - box[0]) / 12.5:.0f}%", [(ok if right else no)(text)], pre=pre if i == 0 else ""))


T = lambda x, y: [("tick", x, y, 40)]

# ---------------- body ----------------
b = []
PB = "<div style='break-before:page'></div>"

mcqs([
    (1, ("t1m1", 2, 296, 530, "62%"), "p4.jpg", (90, 672, 800, 738),
     [("cross", 340, 695, 28), ("text", 400, 690, "no answer", 32)], False,
     "Left blank. Answer <b>B</b>: butan-2-ol and 2-methylpropan-2-ol are both C₄H₁₀O. Never leave an MCQ empty."),
    (2, ("t1m2", 2, 590, 710, "90%"), "p4.jpg", (90, 745, 800, 810), T(330, 775), True,
     "<b>B</b> — same molecular formula, different structural formulae."),
    (3, ("t1m3", 2, 770, 890, "90%"), "p4.jpg", (90, 820, 450, 886), T(330, 850), True,
     "<b>A</b> — methylpropane is C₄H₁₀ like butane, with a branched chain."),
    (4, ("t1m4", 2, 946, 1068, "90%"), "p4.jpg", (90, 812, 1160, 962), [("white", 90, 812, 450, 884)] + T(330, 925), True,
     "<b>B</b> — three isomers, and your three drawings are right."),
    (5, ("t1m5", 3, 100, 220, "90%"), "p4.jpg", (90, 975, 1160, 1038), T(1040, 1005), True,
     "<b>C</b> — pentane is straight, 2-methylbutane is branched. Good reason."),
    (6, ("t1m6", 3, 278, 590, "74%"), "p4.jpg", (90, 1044, 800, 1100), T(330, 1065), True,
     "<b>D</b> — it has 7 carbons (C₇H₁₆); A, B and C are C₆H₁₄."),
], pre=sect("1. Isomerism and Chain Isomerism", "Section A — multiple choice"))
b.append(block("Question 1", "Past paper — part (b)", "0 / 1", q("t1q1", 3, 712, 950, "70%"), a_t1q1, "55%", [
        no("Not attempted."),
        tp("C₄H₈ is an alkene. Chain isomers need one straight and one branched chain; avoid but-2-ene because it shows E/Z isomerism."),
    ], fix("MODEL ANSWER", row(sk("x_but1ene", 4, doubles=((0, 1),), caption="but-1-ene"),
        sk("x_mepropene", 3, doubles=((0, 1),), subs={1: [("u", "C", 1)]}, caption="2-methylpropene")))))
b.append(block("Questions 2 and 3", "Past papers", "7 / 7",
    q("t1q2", 4, 96, 465, "74%") + q("t1q3", 4, 530, 748, "74%"), a_t1q23, "100%", [
        ok("<b>Q2 (4/4):</b> same molecular formula, different structural formulae; chain, positional and functional group."),
        ok("<b>Q3 (3/3):</b> same molecular formula, different structural formulae; chain isomerism."),
        tp("In Q3, naming the formula (“both are C₄H₁₀”) makes the first mark certain."),
    ]))
b.append(block("Question 4", "Chain isomers of C₅H₁₂", "6 / 6", q("t1q4", 4, 805, 858), a_t1q4, "92%", [
        ok("All three isomers drawn and named correctly: pentane, 2-methylbutane, 2,2-dimethylpropane."),
        tp("Write names with a hyphen after the number: <b>2-methylbutane</b>, not “2, methyl butane”."),
    ]))
b.append(block("Question 5", "Chain isomers of hexane", "8 / 10", q("t1q5", 4, 913, 940), a_t1q5, "80%", [
        ok("hexane, 2-methylpentane, 3-methylpentane and 2,2-dimethylbutane — drawings and names correct."),
        no("<b>2,3-dimethylbutane</b> is missing. Hexane has <b>5</b> isomers."),
        tp("Work down the longest chain: 6 C, then 5 C, then 4 C. On 4 C, try both methyls on one carbon, then one on each."),
    ], fix("THE ONE YOU MISSED", row(sk("x_dm23", 4, subs={1: [("u", "C", 1)], 2: [("d", "C", 1)]}, caption="2,3-dimethylbutane")))))
b.append(block("Question 6", "Same molecule or isomer?", "5 / 5", q("t1q6", 5, 96, 450, "70%"), a_t1q6, "62%", [
        ok("<b>(a)</b> A and B. <b>(b)</b> 2-methylpentane. <b>(c)</b> 3-methylpentane, hexane, chain isomers."),
    ]))
b.append(block("Question 7", "Chain isomers of pent-1-ene", "4 / 4", q("t1q7", 5, 512, 560), a_t1q7, "96%", [
        ok("<b>2-methylbut-1-ene</b> and <b>3-methylbut-1-ene</b> — drawings and names correct."),
    ]))

mcqs([
    (1, ("t2m1", 6, 282, 400, "90%"), "p3.jpg", (110, 1746, 480, 1814), T(380, 1778), True,
     "<b>A</b> — butan-2-ol: same chain, OH moved to carbon 2."),
    (2, ("t2m2", 6, 458, 578, "90%"), "p3.jpg", (110, 1826, 480, 1896), T(380, 1862), True,
     "<b>A</b> — but-1-ene and but-2-ene differ only in where the C=C is."),
    (3, ("t2m3", 6, 638, 758, "90%"), "p3.jpg", (560, 1746, 930, 1814), T(810, 1778), True,
     "<b>A</b> — pentan-3-one: same chain, C=O moved to carbon 3."),
    (4, ("t2m4", 6, 816, 938, "90%"), "p3.jpg", (545, 1828, 915, 1896), T(810, 1862), True,
     "<b>B</b> — hex-1-ene, hex-2-ene and hex-3-ene."),
], pre=sect("2. Positional Isomerism", "Multiple choice, then structured questions"))
b.append(block("Question 1", "Past paper — Q5(a)", "2 / 2", q("t2q1", 7, 150, 562, "62%"), a_t2q1, "70%", [
        ok("Both positional isomers of hept-2-ene correct: <b>hept-1-ene</b> and <b>hept-3-ene</b>, 7 carbons each."),
    ]))
b.append(block("Question 2", "The two propanols", "2 / 5", q("t2q2", 7, 632, 712), a_t2q2, "76%", [
        ok("Both skeletal formulae correct (2 marks)."),
        no("<b>(b)</b> asks you to <u>name</u> them and state the <u>type of isomerism</u>. Neither is there (3 marks lost)."),
        no("Your two structural formulae are also wrong (not asked, so no extra penalty): a carbon cannot be written as CH₃ in the middle of a chain."),
        tp("Underline each instruction word (draw, name, state) and tick it off."),
    ], fix("CORRECTION", "<b>propan-1-ol</b>, CH₃CH₂CH₂OH &nbsp; and &nbsp; <b>propan-2-ol</b>, CH₃CH(OH)CH₃<br>Type: <b>positional isomerism</b>.")))
b.append(block("Question 3", "Hexenes", "5 / 5", q("t2q3", 7, 772, 872), a_t2q3, "92%", [
        ok("<b>(a)</b> hex-2-ene and hex-3-ene drawn and named correctly (hex-1-ene was given)."),
        ok("<b>(b)</b> Accepted: you have the idea that it gives the same compound because of how the chain is numbered."),
        tp("Say it precisely: “C=C between C4 and C5 is <b>hex-2-ene</b> numbered from the other end; the C=C takes the <b>lowest number</b>.” "
           "“Smallest carbon chain” is not what you mean."),
    ]))
b.append(block("Question 4", "Ketones of C₆", "0 / 5", q("t2q4", 7, 920, 1015), a_t2q4, "45%", [
        no("Not attempted."),
        tp("A ketone has C=O inside the chain; at the end of the chain it is an aldehyde."),
    ], fix("MODEL ANSWER",
        "<b>(a)</b> hexan-3-one, CH₃CH₂COCH₂CH₂CH₃" + row(sk("x_hex3one", 6, subs={2: [("d", "O", 2)]}, caption="hexan-3-one"))
        + "<b>(b)</b> A ketone’s C=O carbon is bonded to two carbon atoms. On carbon 1 it is bonded to one carbon and one H, "
          "so it is an aldehyde: <b>hexanal</b>, CH₃CH₂CH₂CH₂CH₂CHO."
        + row(sk("x_hexanal", 7, doubles=((5, 6),), labels={6: "O"}, caption="hexanal")))))

b.append("<div class='keep'>" + head("Question 5", "Alcohols from 2-methylbutane", "0 / 9") + "<div class='qb'>"
    + q("t2q5", 8, 96, 165) + "</div>" + photo(a_t2q5a, "100%") + photo(a_t2q5b, "100%", "YOUR ANSWER — continued") + "</div>")
b.append(marking(
    no("The question says the carbon skeleton must be <b>2-methylbutane</b> (a branch on C2). You put OH on <b>pentane</b> instead."),
    ok("Your pentan-1-ol, pentan-2-ol and pentan-3-ol are correctly drawn and named, but they do not answer this question."),
    no("“2,2-dimethylpropanol” has no OH drawn, so it shows an alkane. Pentan-3-ol is CH₃CH₂CH(OH)CH₂CH₃, not what you wrote."),
    no("Type of isomerism not stated."),
    tp("Draw the skeleton you are given four times, then move the OH to a different carbon each time.")))
b.append(fix("CORRECTION — OH on the 2-methylbutane skeleton",
    row(sk("x_2mb1", 5, labels={0: "OH"}, subs={2: [("d", "C", 1)]}, caption="2-methylbutan-1-ol"),
        sk("x_2mb2", 4, subs={1: [("u", "OH", 1), ("d", "C", 1)]}, caption="2-methylbutan-2-ol"))
    + row(sk("x_3mb2", 4, subs={1: [("u", "OH", 1)], 2: [("d", "C", 1)]}, caption="3-methylbutan-2-ol"),
          sk("x_3mb1", 5, labels={0: "OH"}, subs={3: [("u", "C", 1)]}, caption="3-methylbutan-1-ol"))
    + "<div style='text-align:center'>They are <b>positional isomers</b>.</div>"))

mcqs([
    (1, ("t3m1", 9, 282, 400, "90%"), "p1.jpg", (130, 1000, 600, 1066), T(390, 1030), True,
     "<b>A</b> — propanal is C₃H₆O like propanone, but is an aldehyde."),
    (2, ("t3m2", 9, 458, 878, "74%"), "p1.jpg", (130, 1074, 600, 1140), T(390, 1105), True,
     "<b>C</b> — an ether with the same formula, C₄H₁₀O."),
], pre=sect("3. Functional Group Isomerism", "Multiple choice and structured"))
b.append(block("Question 1", "Section B", "0 / 2", q("t3q1", 9, 996, 1022), a_t3, "55%", [
        no("Not attempted (2 marks: draw and name)."),
        tp("Same formula, C=O moved to the end of the chain = aldehyde."),
    ], fix("MODEL ANSWER", row(sk("x_pentanal", 6, doubles=((4, 5),), labels={5: "O"}, caption="pentanal")))))

mcqs([
    (1, ("t4m1", 10, 282, 548, "80%"), "p1.jpg", (110, 1462, 600, 1526), T(390, 1494), True,
     "<b>A</b> — 2,3-dimethylpentane."),
    (2, ("t4m2", 10, 612, 842, "80%"), "p1.jpg", (110, 1530, 940, 1600), T(860, 1560), True,
     "<b>B</b> — 3-methylbut-1-ene. Good reason: the C=C gets the lowest number."),
    (3, ("t4m3", 10, 900, 1022, "90%"), "p1.jpg", (110, 1620, 1180, 1790), T(390, 1652) + T(1110, 1735), True,
     "<b>B</b> — 4-methylpentan-2-ol. Your sketch is right."),
], pre=sect("4. Naming Organic Compounds", "Multiple choice"))

# ---------------- cover ----------------
rows = [("1", "MCQ 1–6", "5 / 6"), ("1", "Q1 Chain isomers of C₄H₈", "0 / 1"), ("1", "Q2–Q3 Definitions", "7 / 7"),
        ("1", "Q4–Q7 Drawing and naming chain isomers", "23 / 25"),
        ("2", "MCQ 1–4", "4 / 4"), ("2", "Q1 and Q3 Alkene positional isomers", "7 / 7"),
        ("2", "Q2 Propanols", "2 / 5"), ("2", "Q4 Ketones", "0 / 5"), ("2", "Q5 Alcohols from 2-methylbutane", "0 / 9"),
        ("3", "MCQ 1–2 and Q1", "2 / 4"), ("4", "MCQ 1–3", "3 / 3")]
got = sum(int(r[2].split("/")[0]) for r in rows)
out_of = sum(int(r[2].split("/")[1]) for r in rows)
pct = round(100 * got / out_of)
summary = ("<div class='cover'><h1>Marked Submission</h1><div class='kind'>Introduction to Organic Chemistry — Worksheet 1</div>"
    f"<div class='big'>{got} / {out_of} &nbsp; <span>({pct}%)</span></div>"
    "<table class='toc'><tr><th>Topic</th><th>Questions</th><th>Score</th></tr>"
    + "".join(f"<tr><td class='n'>{a}</td><td>{x}</td><td class='c'>{c}</td></tr>" for a, x, c in rows) + "</table>"
    "<div class='sumtxt'><p><b>Strong:</b> definitions of isomerism, chain isomers of alkanes and alkenes, skeletal formulae and MCQs.</p>"
    "<p><b>To work on:</b> (1) read the whole question: use the skeleton given and answer every part (name, state the type); "
    "(2) structural formulae of alcohols, e.g. CH₃CH(OH)CH₃; (3) aldehydes and ketones; (4) attempt every question.</p>"
    "<p><b>Not in the submission:</b> Topic 4 MCQ 4–5 and structured questions, Topics 5 and 6. These are not counted.</p></div></div>")

EXTRA = """
.toc{margin-top:0}.toc th{text-align:left;font-size:10pt;color:#555}.toc td{padding:1.4mm 2mm}.toc td.n{width:14mm}
.cover{padding-top:0}.cover h1{margin-top:6mm}
.cover .big{font-size:30pt;font-weight:bold;color:#c62828;margin:0 0 5mm;font-family:'Bradley Hand','Noteworthy',cursive}
.cover .big span{font-size:19pt}
.sumtxt{width:84%;margin:5mm auto 0;text-align:left;font-size:11pt}
.score{font-family:'Bradley Hand','Noteworthy',cursive;font-weight:bold;color:#c62828;font-size:17pt}
.qh{gap:6mm}.qh .src{flex:1;text-align:right}
.keep{break-inside:avoid}
.qimg{display:block;margin:1mm auto}
.key{margin:1mm 0}
.stu{break-inside:avoid;margin:2mm 0;border:1px solid #bbb;border-radius:2mm;padding:1.5mm;background:#fafafa;text-align:center}
.stu img{display:block;margin:0 auto;border-radius:1mm}
.lab{font-size:8pt;font-weight:bold;letter-spacing:.09em;color:#555;text-align:left;margin-bottom:1mm}
.mk{break-inside:avoid;margin:2mm 0 3mm;padding:1.5mm 3mm;border-left:4px solid #6b7280;background:#f3f4f6;font-size:10.5pt}
.ok,.no,.tp{margin:.8mm 0;padding-left:6mm;text-indent:-6mm}
.ok span{color:#2e8b3d;font-weight:bold}.no span{color:#c62828;font-weight:bold}.tp span{color:#1b2a6b;font-weight:bold}
.fix{break-inside:avoid;background:#eaf6ea;border-left:4px solid #2e8b3d;padding:2mm 3.5mm 2.5mm;margin:2mm 0 5mm;font-size:10.5pt}
.fix .lab{color:#2e8b3d}
.topic{break-before:auto}
"""
doc = ("<!DOCTYPE html><html><head><meta charset='utf-8'><style>" + CSS + EXTRA + "</style></head><body>"
       + summary + "<div style='break-before:page'></div>" + "".join(b) + "</body></html>")
html = os.path.join(HERE, "_build.html")
pdf = os.path.join(HERE, "_build.pdf")
open(html, "w").write(doc)
B.to_pdf(html, pdf)
okk, msgs, pages = B.check(pdf, None)
print("score", got, out_of, pct, "pages", pages, okk)
for m in msgs:
    print(" -", m)
final = os.path.join(ROOT, "output", "Chemistry", "Introduction to Organic",
                     "Introduction to Organic - Worksheet 1 - Marked.pdf")
os.makedirs(os.path.dirname(final), exist_ok=True)
shutil.copy(pdf, final)
print(final)
