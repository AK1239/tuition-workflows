"""Clean vector diagrams for the alcohols notes."""
from svgkit import *

PURPLE, ORANGE, GREEN, YELLOW = "#7d3c98", "#e67e22", "#2e9e4f", "#f4d03f"


def box(x, y, w, h, lines, fill="#eef2fa", stroke=NAVY, size=14, bold_first=True):
    o = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7" fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>']
    top = y + h / 2 - (len(lines) - 1) * (size * .62) + size * .35
    for i, t in enumerate(lines):
        o.append(text(x + w / 2, round(top + i * size * 1.24, 1), t, size=size if i == 0 else size - 1.5, bold=bold_first and i == 0))
    return "".join(o)


def sub(s):
    """CH3 -> CH with a subscript 3 inside svg text."""
    out, down = [], False
    for c in s:
        if c.isdigit() and out and (out[-1].isalpha() or out[-1] == ")" or down):
            if not down:
                out.append('<tspan font-size="70%" dy="3">'); down = True
            out.append(c)
        else:
            if down:
                out.append('</tspan><tspan dy="-3">&#8203;</tspan>'); down = False
            out.append(c)
    if down:
        out.append('</tspan>')
    return "".join(out)


def T(x, y, t, **kw):
    return text(x, y, sub(t), **kw)


def classes():
    def one(cx, left, right, top, title, note, col):
        o = [T(cx, 92, "C", size=18, bold=True)]
        o.append(line(cx, 74, cx, 52)); o.append(T(cx, 45, "OH", color=RED, size=17, bold=True))
        o.append(line(cx - 14, 86, cx - 36, 86)); o.append(T(cx - 40, 91, left, anchor="end", size=15, color=BLU if left != "H" else "#111"))
        o.append(line(cx + 14, 86, cx + 36, 86)); o.append(T(cx + 40, 91, right, anchor="start", size=15, color=BLU if right != "H" else "#111"))
        o.append(line(cx, 100, cx, 122)); o.append(T(cx, 139, top, size=15, color=BLU if top != "H" else "#111"))
        o.append(box(cx - 100, 155, 200, 56, [title, note], fill=col))
        return "".join(o)
    return svg(690, 220, one(110, "H", "H", "CH3", "Primary (1°)", "1 carbon on the C–OH", "#e8f6ec")
               + one(345, "CH3", "H", "CH3", "Secondary (2°)", "2 carbons on the C–OH", "#fff4e0")
               + one(580, "CH3", "CH3", "CH3", "Tertiary (3°)", "3 carbons on the C–OH", "#fdeaea"),
               "ethanol &nbsp;·&nbsp; propan-2-ol &nbsp;·&nbsp; 2-methylpropan-2-ol")


BLU = "#1f5fbf"


def making_map():
    W = 690
    b = [box(270, 165, 150, 62, ["ALCOHOL", "R–OH"], fill="#fde9c8", stroke="#b9770e", size=17)]
    items = [  # x, y, title, start of arrow, end, label lines, label position
        (10, 12, ["alkene"], (110, 56), (275, 165), ["H2O(g),", "H3PO4 catalyst"], (108, 112)),
        (265, 12, ["alkene"], (345, 56), (345, 162), ["cold dilute H+/MnO4^−", "gives a DIOL"], (432, 90)),
        (520, 12, ["halogenoalkane"], (580, 56), (415, 165), ["NaOH(aq),", "heat"], (585, 112)),
        (10, 334, ["aldehyde or ketone"], (130, 334), (285, 230), ["NaBH4 or LiAlH4"], (112, 270)),
        (265, 334, ["carboxylic acid"], (345, 334), (345, 230), ["LiAlH4 only"], (392, 292)),
        (520, 334, ["ester"], (560, 334), (405, 230), ["dilute acid or", "dilute alkali, heat"], (590, 266)),
    ]
    for x, y, t, a, e, lab, lp in items:
        b.append(box(x, y, 160, 44, t))
        b.append(arrow(*a, *e, NAVY, 2))
        for i, l in enumerate(lab):
            s = sub(l).replace("^−", '<tspan font-size="70%" dy="-5">−</tspan>').replace("H+", 'H<tspan font-size="70%" dy="-5">+</tspan><tspan dy="5">&#8203;</tspan>')
            b.append(text(lp[0], lp[1] + i * 16, s, color=RED, size=13.5, bold=True))
    return svg(W, 385, "".join(b), "Six ways to make an alcohol")


def acidity():
    def mol(cx, parts, title, note):
        o = [T(cx, 40, parts, size=20, bold=True), T(cx, 108, title, size=14, bold=True), T(cx, 126, note, size=12.5, color=GREY)]
        return "".join(o)
    b = [mol(110, "H – O – H", "water", "nothing pushes electrons"),
         mol(345, "C2H5 → O – H", "ethanol", "ethyl group pushes electrons to O"),
         mol(580, "C2H5 → O^−", "ethoxide ion", "more negative O: grabs H+ back")]
    s = "".join(b).replace("^−", '<tspan font-size="70%" dy="-7">−</tspan>')
    s += arrow(300, 62, 392, 62, BLU, 2) + text(346, 82, "electron-donating (+ inductive) effect", BLU, size=12.5)
    s += line(215, 14, 215, 132, "#bbb", 1) + line(470, 14, 470, 132, "#bbb", 1)
    return svg(690, 138, s)


def zig(x, y, n, dx=30, dy=17):
    return [(x + i * dx, y + (0 if i % 2 else dy)) for i in range(n)]


def chain(pts, double=None, w=2):
    o = []
    for i in range(len(pts) - 1):
        (x1, y1), (x2, y2) = pts[i], pts[i + 1]
        o.append(line(x1, y1, x2, y2, "#111", w))
        if double == i:
            off = 6 if y2 > y1 else -6
            o.append(line(x1 + 4, y1 + 6, x2 - 4, y2 + 6 if off else y2, "#111", w))
    return "".join(o)


def dehydration():
    b = []
    p = zig(30, 92, 4)
    b.append(chain(p)); b.append(line(p[1][0], p[1][1], p[1][0], p[1][1] - 28, "#111", 2))
    b.append(text(p[1][0], p[1][1] - 33, "OH", RED, size=15, bold=True))
    b.append(T(75, 142, "butan-2-ol", size=13.5))
    b.append(arrow(150, 100, 295, 100, NAVY, 2.2))
    b.append(T(222, 90, "conc. H2SO4, heat", color=RED, size=13, bold=True))
    b.append(T(222, 118, "or hot Al2O3   (– H2O)", color=RED, size=12.5))
    # but-1-ene
    q = zig(330, 40, 4)
    b.append(chain(q)); b.append(line(q[0][0] + 1, q[0][1] - 7, q[1][0] - 2, q[1][1] - 6, "#111", 2))
    b.append(T(375, 90, "but-1-ene", size=13.5))
    # cis-but-2-ene
    c = [(470, 57), (486, 30), (518, 30), (534, 57)]
    b.append(chain(c)); b.append(line(488, 37, 516, 37, "#111", 2))
    b.append(T(502, 90, "cis-but-2-ene", size=13.5))
    # trans
    t = [(575, 58), (595, 34), (625, 50), (645, 26)]
    b.append(chain(t)); b.append(line(596, 41, 620, 54, "#111", 2))
    b.append(T(610, 90, "trans-but-2-ene", size=13.5))
    b.append(T(502, 130, "The H is lost from a carbon NEXT TO the C–OH.", size=13.5, color=BLU))
    b.append(T(502, 150, "Two different neighbours → a mixture of alkenes.", size=13.5, color=BLU))
    return svg(690, 162, "".join(b))


def ester():
    b = [rect(172, 22, 40, 32, "#fde2e2", RED, 1.4), rect(252, 22, 28, 32, "#fde2e2", RED, 1.4),
         T(166, 44, "CH3 – C(=O) –", size=18, bold=True, anchor="end"), T(192, 44, "OH", size=18, bold=True),
         T(232, 44, "+", size=18), T(266, 44, "H", size=18, bold=True), T(286, 44, "– O – C2H5", size=18, bold=True, anchor="start"),
         T(402, 44, "⇌", size=22), T(525, 44, "CH3 – C(=O) – O – C2H5", size=18, bold=True), T(660, 44, "+ H2O", size=16),
         T(120, 82, "carboxylic acid", size=13), T(315, 82, "alcohol", size=13),
         T(525, 82, "ester: ethyl ethanoate", size=13, color=BLU, bold=True),
         T(345, 108, "conc. H2SO4 catalyst, heat under reflux   ·   the shaded atoms leave as water", size=13, color=RED)]
    return svg(690, 118, "".join(b))


def oxidation_paths():
    b = []
    def row_(y, a, lab1, c, lab2=None, d=None, fill="#eef2fa"):
        b.append(box(10, y, 150, 50, a, fill=fill))
        b.append(arrow(162, y + 25, 298, y + 25, NAVY, 2)); b.append(T(230, y + 17, lab1[0], size=12.5, color=RED, bold=True))
        b.append(T(230, y + 41, lab1[1], size=12, color=GREY))
        b.append(box(300, y, 140, 50, c))
        if d:
            b.append(arrow(442, y + 25, 538, y + 25, NAVY, 2)); b.append(T(490, y + 17, lab2[0], size=12.5, color=RED, bold=True))
            b.append(T(490, y + 41, lab2[1], size=12, color=GREY))
            b.append(box(540, y, 140, 50, d))
    row_(10, ["primary", "alcohol"], ["[O]", "distil at once"], ["aldehyde", "RCHO"], ["[O]", "reflux"], ["carboxylic acid", "RCOOH"], "#e8f6ec")
    row_(78, ["secondary", "alcohol"], ["[O]", "heat under reflux"], ["ketone", "RCOR′"], fill="#fff4e0")
    b.append(text(560, 108, "no further oxidation", GREY, size=13))
    b.append(box(10, 146, 150, 50, ["tertiary", "alcohol"], fill="#fdeaea"))
    b.append(arrow(162, 171, 298, 171, "#999", 2))
    b.append(text(230, 182, "✗", RED, size=26, bold=True))
    b.append(box(300, 146, 380, 50, ["no reaction: stays ORANGE", "no H atom on the C–OH carbon"], fill="#fdeaea"))
    b.append(line(540, 12, 540, 12, GREY, 0))
    return svg(690, 206, "".join(b))


def apparatus():
    b = []
    # flask helper
    def flask(cx, cy):
        return (f'<path d="M{cx-9} {cy-52} L{cx-9} {cy-30} A34 34 0 1 0 {cx+9} {cy-30} L{cx+9} {cy-52}" fill="white" stroke="#111" stroke-width="1.8"/>'
                f'<path d="M{cx-31} {cy+4} A32 32 0 0 0 {cx+31} {cy+4} Z" fill="{ORANGE}" opacity="0.65"/>')
    def heat(cx, y):
        return (rect(cx - 36, y, 72, 12, "#ccc") + "".join(arrow(cx + d, y + 34, cx + d, y + 14, RED, 2) for d in (-18, 0, 18))
                + text(cx, y + 50, "heat", RED, size=13, bold=True))
    # distillation
    cx, cy = 80, 175
    b.append(flask(cx, cy)); b.append(heat(cx, cy + 38))
    b.append(f'<path d="M{cx-9} {cy-52} L{cx-9} {cy-92} L{cx+9} {cy-92} L{cx+9} {cy-80}" fill="white" stroke="#111" stroke-width="1.8"/>')
    b.append(line(cx, cy - 112, cx, cy - 66, RED, 3)); b.append(dot(cx, cy - 66, 4, RED))
    b.append(text(cx - 14, cy - 104, "thermometer", anchor="end", size=12))
    x0, y0, x1, y1 = cx + 9, cy - 84, cx + 195, cy - 14
    b.append(f'<path d="M{x0+16} {y0-8} L{x1-20} {y1-22} L{x1-31} {y1+6} L{x0+6} {y0+20} Z" fill="{BLUE}" stroke="#111" stroke-width="1.4"/>')
    b.append(line(x0, y0 - 3, x1, y1 - 7, "#111", 1.6)); b.append(line(x0, y0 + 8, x1, y1 + 4, "#111", 1.6))
    b.append(arrow(x1 - 30, y1 + 36, x1 - 30, y1 + 6, "#2874a6", 2)); b.append(text(x1 - 30, y1 + 50, "cold water in", "#2874a6", size=12))
    b.append(arrow(x0 + 40, y0 - 4, x0 + 40, y0 - 34, "#2874a6", 2)); b.append(text(x0 + 46, y0 - 40, "water out", "#2874a6", anchor="start", size=12))
    b.append(f'<path d="M{x1+2} {y1-6} L{x1+22} {y1+8} L{x1+22} {y1+30}" fill="none" stroke="#111" stroke-width="1.8"/>')
    b.append(f'<path d="M{x1+8} {y1+24} L{x1+8} {y1+80} L{x1+36} {y1+80} L{x1+36} {y1+24}" fill="none" stroke="#111" stroke-width="1.8"/>')
    b.append(rect(x1 + 9, y1 + 58, 26, 21, "#d5f5e3", "none", 0))
    b.append(text(x1 + 22, y1 + 98, "aldehyde", size=13, bold=True))
    b.append(text(150, 292, "DISTILLATION", NAVY, size=16, bold=True))
    b.append(text(150, 310, "product leaves as soon as it forms", size=12.5))
    # reflux
    cx = 520
    b.append(line(365, 10, 365, 310, "#bbb", 1))
    b.append(flask(cx, cy)); b.append(heat(cx, cy + 38))
    b.append(rect(cx - 17, cy - 165, 34, 108, BLUE))
    b.append(rect(cx - 6, cy - 175, 12, 125, "white"))
    b.append(arrow(cx + 62, cy - 75, cx + 19, cy - 75, "#2874a6", 2)); b.append(text(cx + 66, cy - 71, "cold water in", "#2874a6", anchor="start", size=12))
    b.append(arrow(cx + 19, cy - 145, cx + 62, cy - 145, "#2874a6", 2)); b.append(text(cx + 66, cy - 141, "water out", "#2874a6", anchor="start", size=12))
    b.append(text(cx - 28, cy - 112, "vapour condenses", anchor="end", size=12.5)); b.append(text(cx - 28, cy - 96, "and drips back", anchor="end", size=12.5))
    b.append(text(cx - 28, cy - 170, "open at the top", anchor="end", size=12.5))
    b.append(text(cx, 292, "REFLUX", NAVY, size=16, bold=True))
    b.append(text(cx, 310, "nothing escapes: oxidation goes all the way", size=12.5))
    return svg(690, 318, "".join(b))


def tube(x, fill, label_, ppt=False):
    o = [f'<path d="M{x} 10 L{x} 92 A17 17 0 0 0 {x+34} 92 L{x+34} 10" fill="none" stroke="#111" stroke-width="1.8"/>',
         f'<path d="M{x+2} 48 L{x+2} 92 A15 15 0 0 0 {x+32} 92 L{x+32} 48 Z" fill="{fill}" opacity="0.8"/>']
    if ppt:
        o.append("".join(dot(x + 8 + (i * 7) % 20, 88 + (i * 5) % 16, 3.4, "#d4ac0d") for i in range(10)))
    o.append(text(x + 17, 126, label_, size=13))
    return "".join(o)


def dichromate_tubes():
    b = [tube(60, ORANGE, "start: orange"), arrow(115, 62, 185, 62, NAVY, 2), tube(205, GREEN, "1° or 2°: green"),
         tube(360, ORANGE, "3°: stays orange"), tube(540, PURPLE, "KMnO4: purple → colourless")]
    s = "".join(b).replace("KMnO4", 'KMnO<tspan font-size="70%" dy="3">4</tspan><tspan dy="-3">&#8203;</tspan>')
    return svg(690, 135, s, "warm each alcohol with acidified potassium dichromate(VI)")


def iodo_groups():
    def group(x, carbonyl):
        o = [rect(x, 8, 150, 100, "#fff3b0", "#b7950b"),
             T(x + 35, 64, "CH3", size=19, bold=True), line(x + 58, 57, x + 82, 57, "#111", 2),
             T(x + 95, 64, "C", size=19, bold=True), line(x + 108, 57, x + 160, 57, "#111", 2), T(x + 172, 64, "R", size=19)]
        if carbonyl:
            o += [line(x + 91, 45, x + 91, 32, "#111", 2), line(x + 99, 45, x + 99, 32, "#111", 2),
                  T(x + 95, 27, "O", color=RED, size=18, bold=True)]
        else:
            o += [line(x + 95, 45, x + 95, 32, "#111", 2), T(x + 95, 27, "H", size=17, bold=True),
                  line(x + 95, 70, x + 95, 82, "#111", 2), T(x + 95, 100, "OH", color=RED, size=18, bold=True)]
        return "".join(o)
    b = [group(80, False), T(170, 132, "in an ALCOHOL", size=13.5, bold=True),
         T(170, 150, "ethanol (R = H) or a methyl 2° alcohol", size=12.5),
         group(420, True), T(510, 132, "in a CARBONYL compound", size=13.5, bold=True),
         T(510, 150, "ethanal (R = H) or a methyl ketone", size=12.5)]
    return svg(690, 158, "".join(b))


def iodo_tubes():
    b = [tube(190, "#a05a2c", "add I2(aq) + NaOH(aq)"), arrow(245, 62, 345, 62, NAVY, 2), text(295, 52, "warm", RED, size=13, bold=True),
         tube(365, "#fcf3cf", "pale yellow precipitate", ppt=True)]
    s = "".join(b).replace("I2(aq)", 'I<tspan font-size="70%" dy="3">2</tspan><tspan dy="-3">&#8203;</tspan>(aq)')
    return svg(590, 135, s)
