"""Clean vector diagrams for the alcohols notes."""
from svgkit import *

PURPLE, ORANGE, GREEN, YELLOW = "#7d3c98", "#e67e22", "#2e9e4f", "#f4d03f"


def box(x, y, w, h, lines, fill="#eef2fa", stroke=NAVY, size=14, bold_first=True):
    o = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7" fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>']
    top = y + h / 2 - (len(lines) - 1) * (size * .62) + size * .35
    for i, t in enumerate(lines):
        o.append(text(x + w / 2, round(top + i * size * 1.24, 1), sub(t), size=size if i == 0 else size - 1.5, bold=bold_first and i == 0))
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


# ====================================================================== carbonyl topic
SILVER = "#b0bec5"


def wedge(x1, y1, x2, y2, w=7, color="#111"):
    a = math.atan2(y2 - y1, x2 - x1)
    nx, ny = -math.sin(a) * w / 2, math.cos(a) * w / 2
    return f'<path d="M{x1} {y1} L{x2+nx:.1f} {y2+ny:.1f} L{x2-nx:.1f} {y2-ny:.1f} Z" fill="{color}"/>'


def dashes(x1, y1, x2, y2, n=6, w=7):
    o = []
    a = math.atan2(y2 - y1, x2 - x1)
    nx, ny = -math.sin(a), math.cos(a)
    for i in range(1, n + 1):
        t = i / n
        x, y = x1 + (x2 - x1) * t, y1 + (y2 - y1) * t
        h = w * t / 2
        o.append(line(round(x + nx * h, 1), round(y + ny * h, 1), round(x - nx * h, 1), round(y - ny * h, 1), "#111", 1.6))
    return "".join(o)


def dbl(x1, y1, x2, y2, gap=3.5, color="#111", w=1.8):
    a = math.atan2(y2 - y1, x2 - x1)
    nx, ny = -math.sin(a) * gap, math.cos(a) * gap
    return (line(round(x1 + nx, 1), round(y1 + ny, 1), round(x2 + nx, 1), round(y2 + ny, 1), color, w)
            + line(round(x1 - nx, 1), round(y1 - ny, 1), round(x2 - nx, 1), round(y2 - ny, 1), color, w))


def curl(x1, y1, cx, cy, x2, y2, color=RED, w=2.2):
    """curly arrow: quadratic curve with a head at (x2, y2)."""
    a = math.atan2(y2 - cy, x2 - cx)
    h = 9
    p = [(x2, y2), (x2 - h * math.cos(a - .45), y2 - h * math.sin(a - .45)), (x2 - h * math.cos(a + .45), y2 - h * math.sin(a + .45))]
    ex, ey = x2 - 5 * math.cos(a), y2 - 5 * math.sin(a)
    return (f'<path d="M{x1} {y1} Q{cx} {cy} {ex:.1f} {ey:.1f}" fill="none" stroke="{color}" stroke-width="{w}" stroke-linecap="round"/>'
            + '<path d="M' + " L".join(f"{x:.1f} {y:.1f}" for x, y in p) + f' Z" fill="{color}"/>')


def lp(x, y, horiz=True, color="#111"):
    """a lone pair drawn as two dots."""
    if horiz:
        return dot(x - 3.5, y, 1.9, color) + dot(x + 3.5, y, 1.9, color)
    return dot(x, y - 3.5, 1.9, color) + dot(x, y + 3.5, 1.9, color)


def sup(s):
    return s.replace("^−", '<tspan font-size="70%" dy="-6">−</tspan><tspan dy="6">&#8203;</tspan>').replace("^+", '<tspan font-size="70%" dy="-6">+</tspan><tspan dy="6">&#8203;</tspan>')


def TS(x, y, t, **kw):
    return text(x, y, sup(sub(t)), **kw)


def cn(x, y, c_first=False, size=19, color="#111"):
    """N≡C drawn with three lines (the font has no good triple bond). x = left letter centre."""
    a, b = ("C", "N") if c_first else ("N", "C")
    o = [text(x, y + 6, a, color, size=size, bold=True), text(x + 44, y + 6, b, color, size=size, bold=True)]
    for dy in (-4, -0.5, 3):
        o.append(line(x + 12, y + dy + 0.5, x + 32, y + dy + 0.5, "#111", 1.6))
    return "".join(o)


def carbonyl_group():
    """the C=O group, planar, polar; aldehyde and ketone side by side."""
    def mol(cx, cy, right, name1, name2, fill):
        o = [rect(cx - 112, 8, 224, 184, fill, "#bbb", 1)]
        o.append(dbl(cx, cy - 8, cx, cy - 52))
        o.append(T(cx, cy - 56, "O", color=RED, size=20, bold=True))
        o.append(T(cx, cy + 6, "C", size=20, bold=True))
        o.append(line(cx - 9, cy + 9, cx - 52, cy + 34, "#111", 1.8))
        o.append(line(cx + 9, cy + 9, cx + 52, cy + 34, "#111", 1.8))
        o.append(T(cx - 62, cy + 50, "R", size=19, bold=True))
        o.append(T(cx + 62, cy + 50, right, size=19, bold=True))
        o.append(T(cx + 26, cy - 3, "δ+", size=13, color=BLU, bold=True))
        o.append(T(cx + 26, cy - 52, "δ−", size=13, color=BLU, bold=True))
        o.append(T(cx, cy + 82, name1, size=14, bold=True))
        o.append(T(cx, cy + 98, name2, size=12.5, bold=False))
        return "".join(o)
    b = mol(125, 78, "H", "ALDEHYDE", "C=O at the END of the chain", "#e8f6ec") + mol(365, 78, "R′", "KETONE", "C=O in the MIDDLE of the chain", "#fff4e0")
    b += T(588, 50, "The C=O group is", size=13, bold=True) + T(588, 68, "flat, about 120°", size=13, bold=True)
    b += T(588, 98, "O pulls the electrons,", size=12) + T(588, 114, "so C is δ+ (attacked by", size=12) + T(588, 130, "nucleophiles) and", size=12) + T(588, 146, "O is δ−", size=12)
    return svg(690, 200, b)


def reduction_diag():
    def row_(y, a, b_, prod, fillA, fillB, note):
        o = [box(10, y, 170, 56, a, fill=fillA), arrow(182, y + 28, 305, y + 28, NAVY, 2),
             T(243, y + 16, "2[H]", size=14, color=RED, bold=True), T(243, y + 46, note, size=11.5, color=GREY),
             box(307, y, 190, 56, b_, fill=fillB), T(590, y + 33, prod, size=12.5, color=GREY)]
        return "".join(o)
    s = row_(8, ["aldehyde", "RCHO"], ["primary alcohol", "RCH2OH"], "ethanal → ethanol", "#e8f6ec", "#e8f6ec", "NaBH4 or LiAlH4")
    s += row_(76, ["ketone", "RCOR′"], ["secondary alcohol", "RCH(OH)R′"], "propanone → propan-2-ol", "#fff4e0", "#fff4e0", "NaBH4 or LiAlH4")
    s += T(345, 158, "[H] = one hydrogen atom supplied by the reducing agent.  The C=O becomes C–OH.", size=12.5, color=BLU)
    return svg(690, 170, s)


def carbonyl_map():
    """hub diagram: where aldehydes and ketones come from and what they make."""
    b = [box(255, 138, 190, 66, ["ALDEHYDE or KETONE", "contains C=O"], fill="#fde9c8", stroke="#b9770e", size=14.5)]
    def node(x, y, w, lines, fill="#eef2fa"):
        b.append(box(x, y, w, 54, lines, fill=fill, size=13.5))
    node(10, 10, 180, ["primary alcohol", "oxidise: distil"], "#e8f6ec")
    node(10, 138, 180, ["secondary alcohol", "oxidise: heat"], "#fff4e0")
    b.append(arrow(100, 66, 270, 136, NAVY, 2)); b.append(arrow(192, 168, 253, 168, NAVY, 2))
    node(255, 10, 190, ["alcohol", "reduce: NaBH4 or LiAlH4"])
    b.append(arrow(350, 136, 350, 68, NAVY, 2))
    node(510, 10, 180, ["hydroxynitrile", "add HCN + KCN"], "#fdeaea")
    node(510, 138, 180, ["orange precipitate", "2,4-DNPH test"], "#fff3b0")
    b.append(arrow(447, 150, 508, 60, NAVY, 2)); b.append(arrow(447, 171, 508, 168, NAVY, 2))
    node(10, 250, 200, ["carboxylic acid", "ALDEHYDES only: oxidise"], "#e8f6ec")
    node(255, 250, 190, ["yellow CHI3", "CH3CO– groups only"], "#fff3b0")
    node(480, 250, 210, ["silver mirror / red ppt", "ALDEHYDES only"], "#e8f6ec")
    b.append(arrow(285, 206, 150, 248, NAVY, 2)); b.append(arrow(350, 206, 350, 248, NAVY, 2)); b.append(arrow(415, 206, 560, 248, NAVY, 2))
    return svg(700, 312, "".join(b), "the C=O group is the centre of everything in this topic")


def mechanism():
    """nucleophilic addition of HCN to a carbonyl compound, two steps."""
    b = []
    def skeleton(x, y, top):
        o = [T(x, y + 7, "C", size=20, bold=True), line(x - 9, y + 10, x - 36, y + 32), T(x - 46, y + 46, "R", size=19, bold=True),
             line(x + 9, y + 10, x + 36, y + 32), T(x + 48, y + 46, "R′", size=19, bold=True)]
        return "".join(o)
    # ---------- step 1
    cx, cy = 190, 112
    b.append(TS(10, 20, "Step 1:  the nucleophile CN^− attacks the δ+ carbon", size=14, bold=True, anchor="start", color=NAVY))
    b.append(skeleton(cx, cy, None)); b.append(dbl(cx, cy - 6, cx, cy - 44)); b.append(T(cx, cy - 50, "O", color=RED, size=20, bold=True))
    b.append(T(cx + 27, cy - 2, "δ+", size=12.5, color=BLU, bold=True)); b.append(T(cx + 29, cy - 52, "δ−", size=12.5, color=BLU, bold=True))
    b.append(cn(58, cy)); b.append(lp(118, cy, False)); b.append(T(116, cy - 18, "−", size=17, color=RED, bold=True))
    b.append(curl(124, cy - 8, 140, cy - 26, cx - 13, cy - 2))                   # lone pair on C of CN- to the carbonyl carbon
    b.append(curl(cx + 4, cy - 28, cx + 28, cy - 42, cx + 12, cy - 56))          # C=O pair onto O
    b.append(arrow(285, cy - 6, 360, cy - 6, NAVY, 2.2))
    ix, iy = 510, 112
    b.append(skeleton(ix, iy, None)); b.append(line(ix, iy - 11, ix, iy - 36)); b.append(TS(ix, iy - 42, "O^−", color=RED, size=20, bold=True))
    b.append(lp(ix + 21, iy - 60, False))
    b.append(line(ix - 11, iy + 2, ix - 44, iy + 2)); b.append(T(ix - 66, iy + 8, "NC", size=18, bold=True))
    b.append(T(ix + 110, iy - 10, "intermediate", size=13, color=GREY))
    # ---------- step 2
    b.append(line(10, 208, 730, 208, "#ccc", 1))
    b.append(TS(10, 232, "Step 2:  the O^− takes H⁺ from a molecule of HCN (CN^− is made again, so it is a catalyst)", size=14, bold=True, anchor="start", color=NAVY))
    jx, jy = 170, 330
    b.append(skeleton(jx, jy, None)); b.append(line(jx, jy - 11, jx, jy - 36)); b.append(TS(jx, jy - 42, "O^−", color=RED, size=20, bold=True))
    b.append(lp(jx + 21, jy - 60, False))
    b.append(line(jx - 11, jy + 2, jx - 44, jy + 2)); b.append(T(jx - 66, jy + 8, "NC", size=18, bold=True))
    b.append(T(285, jy - 42, "H", size=19, bold=True)); b.append(line(297, jy - 45, 322, jy - 45)); b.append(T(342, jy - 39, "CN", size=19, bold=True))
    b.append(curl(jx + 24, jy - 60, jx + 70, jy - 92, 276, jy - 54))
    b.append(curl(310, jy - 56, 330, jy - 82, 346, jy - 58))
    b.append(arrow(420, jy - 6, 490, jy - 6, NAVY, 2.2))
    px, py = 590, 330
    b.append(skeleton(px, py, None)); b.append(line(px, py - 11, px, py - 36)); b.append(T(px, py - 42, "OH", color=RED, size=20, bold=True))
    b.append(line(px - 11, py + 2, px - 44, py + 2)); b.append(T(px - 66, py + 8, "NC", size=18, bold=True))
    b.append(T(668, py - 4, "+", size=18)); b.append(lp(692, py, True)); b.append(cn(706, py, c_first=True, size=17)); b.append(T(703, py - 16, "−", size=15, color=RED, bold=True))
    b.append(T(px, py + 82, "hydroxynitrile (cyanohydrin)", size=13, color=BLU, bold=True))
    return svg(790, 430, "".join(b))


def mirror_products():
    """planar C=O attacked from either face gives two mirror-image products."""
    b = []
    cx, cy = 370, 74
    b.append(T(cx, cy + 6, "C", size=19, bold=True)); b.append(dbl(cx, cy - 8, cx, cy - 34)); b.append(T(cx, cy - 40, "O", color=RED, size=18, bold=True))
    b.append(line(cx - 9, cy + 10, cx - 36, cy + 28)); b.append(T(cx - 58, cy + 40, "H3C", size=17, bold=True))
    b.append(line(cx + 9, cy + 10, cx + 36, cy + 28)); b.append(T(cx + 46, cy + 40, "H", size=17, bold=True))
    b.append(T(cx + 140, cy + 6, "ethanal: the C=O is flat", size=13, color=GREY))
    b.append(arrow(330, 128, 214, 198, RED, 2.2)); b.append(TS(268, 148, "CN^− attacks from the front", color=RED, size=13, bold=True, anchor="end"))
    b.append(arrow(410, 128, 526, 198, RED, 2.2)); b.append(TS(472, 148, "CN^− attacks from the back", color=RED, size=13, bold=True, anchor="start"))
    def prod(cx, cy, flip):
        s_ = -1 if flip else 1
        o = [T(cx, cy + 6, "C", size=19, bold=True), line(cx, cy - 11, cx, cy - 36), T(cx, cy - 42, "OH", color=RED, size=17, bold=True),
             line(cx - s_ * 10, cy + 4, cx - s_ * 40, cy + 12), T(cx - s_ * 58, cy + 18, "CH3", size=16, bold=True),
             wedge(cx + s_ * 10, cy + 6, cx + s_ * 40, cy + 24), T(cx + s_ * 58, cy + 40, "CN", size=16, bold=True),
             dashes(cx, cy + 12, cx - s_ * 8, cy + 42), T(cx - s_ * 8, cy + 58, "H", size=16, bold=True)]
        return "".join(o)
    b.append(prod(150, 262, False)); b.append(prod(590, 262, True))
    b.append(line(370, 205, 370, 330, GREY, 1.4, "5 4")); b.append(T(370, 346, "mirror plane", size=12.5, color=GREY))
    b.append(T(150, 346, "enantiomer 1", size=13, bold=True)); b.append(T(590, 346, "enantiomer 2", size=13, bold=True))
    b.append(T(370, 372, "equal amounts of each: a 50 : 50 (racemic) mixture, no optical activity", size=13, color=BLU, bold=True))
    return svg(740, 384, "".join(b))


def tollens_fehling():
    def tube_(x, fill, lab, kind=None):
        o = [f'<path d="M{x} 10 L{x} 92 A17 17 0 0 0 {x+34} 92 L{x+34} 10" fill="none" stroke="#111" stroke-width="1.8"/>',
             f'<path d="M{x+2} 46 L{x+2} 92 A15 15 0 0 0 {x+32} 92 L{x+32} 46 Z" fill="{fill}" opacity="0.85"/>']
        if kind == "mirror":
            o.append(f'<path d="M{x+2} 46 L{x+2} 92 A15 15 0 0 0 {x+17} 107 L{x+17} 46 Z" fill="{SILVER}"/>')
            o.append(line(x + 4, 50, x + 4, 94, "#eceff1", 3))
        if kind == "ppt":
            o.append("".join(dot(x + 7 + (i * 7) % 21, 86 + (i * 5) % 17, 3.4, "#b03a2e") for i in range(10)))
        o.append(text(x + 17, 128, lab, size=12.5))
        return "".join(o)
    b = [T(110, 148, "TOLLENS’ REAGENT, warm", size=13.5, bold=True, color=NAVY),
         tube_(40, "#eef6fb", "colourless"), arrow(86, 60, 148, 60, NAVY, 2), tube_(160, "#e8eef2", "silver mirror", "mirror"),
         T(500, 148, "FEHLING’S SOLUTION, heat", size=13.5, bold=True, color=NAVY),
         tube_(425, "#4a8fd6", "blue solution"), arrow(472, 60, 534, 60, NAVY, 2), tube_(545, "#cf5a3a", "brick-red ppt", "ppt"),
         T(110, 166, "aldehyde: yes   ·   ketone: stays colourless", size=12, color=GREY),
         T(500, 166, "aldehyde: yes   ·   ketone: stays blue", size=12, color=GREY)]
    return svg(690, 176, "".join(b))


def ald_vs_ket():
    b = []
    b.append(rect(10, 8, 320, 134, "#e8f6ec", "#9bc9a8", 1)); b.append(rect(360, 8, 320, 134, "#fff4e0", "#e3c48f", 1))
    # aldehyde R-C(=O)-H ; [O] inserts between C and H
    b.append(T(170, 30, "ALDEHYDE has a C–H on the C=O", size=13.5, bold=True))
    b.append(T(70, 80, "R", size=19, bold=True)); b.append(line(82, 74, 102, 74)); b.append(T(115, 80, "C", size=19, bold=True))
    b.append(dbl(115, 66, 115, 48)); b.append(T(115, 44, "O", color=RED, size=18, bold=True)); b.append(line(127, 74, 147, 74)); b.append(T(160, 80, "H", size=19, bold=True, color=BLU))
    b.append(arrow(182, 70, 226, 70, NAVY, 2)); b.append(T(204, 62, "[O]", size=13, color=RED, bold=True))
    b.append(T(278, 80, "RCOOH", size=19, bold=True))
    b.append(T(170, 108, "the H is simply swapped for OH:", size=12.5)); b.append(T(170, 126, "easy, so aldehydes are readily oxidised", size=12.5, bold=True, color=GREEN))
    b.append(T(520, 30, "KETONE has no C–H on the C=O", size=13.5, bold=True))
    b.append(T(420, 80, "R", size=19, bold=True)); b.append(line(432, 74, 452, 74)); b.append(T(465, 80, "C", size=19, bold=True))
    b.append(dbl(465, 66, 465, 48)); b.append(T(465, 44, "O", color=RED, size=18, bold=True)); b.append(line(477, 74, 497, 74)); b.append(T(510, 80, "R′", size=19, bold=True))
    b.append(arrow(540, 70, 590, 70, "#999", 2)); b.append(T(568, 62, "[O]", size=13, color=RED, bold=True)); b.append(T(618, 82, "✗", size=24, color=RED, bold=True))
    b.append(T(520, 108, "only C–C bonds could be attacked:", size=12.5)); b.append(T(520, 126, "very hard, so ketones resist oxidation", size=12.5, bold=True, color=RED))
    return svg(690, 150, "".join(b))


def ring(cx, cy, r=30):
    """benzene ring with inner circle, vertices at 0,60,...; returns svg and vertex list."""
    pts = [(cx + r * math.cos(math.radians(a)), cy - r * math.sin(math.radians(a))) for a in (0, 60, 120, 180, 240, 300)]
    o = ['<polygon points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in pts) + '" fill="none" stroke="#111" stroke-width="1.8"/>',
         f'<circle cx="{cx}" cy="{cy}" r="{r*0.62:.1f}" fill="none" stroke="#111" stroke-width="1.5"/>']
    return "".join(o), pts


def dnp_ring(cx, cy):
    """2,4-dinitrophenyl group: ring, two NO2 and the bond to N. returns (svg, x of the N atom, y)."""
    r_, p = ring(cx, cy)
    o = [r_]
    o.append(line(p[1][0], p[1][1], p[1][0] + 12, p[1][1] - 20)); o.append(TS(p[1][0] + 24, p[1][1] - 26, "NO2", size=15, bold=True))
    o.append(line(p[3][0], p[3][1], p[3][0] - 18, p[3][1])); o.append(TS(p[3][0] - 40, p[3][1] + 5, "O2N", size=15, bold=True))
    o.append(line(p[0][0], p[0][1], p[0][0] + 18, p[0][1]))
    return "".join(o), p[0][0] + 28, p[0][1]


def dnph_fig():
    b = []
    o1, nx, ny = dnp_ring(110, 84)
    b.append(o1); b.append(T(nx, ny + 6, "N", size=16, bold=True)); b.append(T(nx, ny + 28, "H", size=14, bold=True))
    b.append(line(nx + 10, ny, nx + 28, ny)); b.append(T(nx + 48, ny + 6, "NH2", size=16, bold=True))
    b.append(rect(nx + 32, ny - 16, 36, 28, "none", RED, 1.4))
    b.append(T(150, 156, "2,4-dinitrophenylhydrazine", size=12.5, bold=True))
    b.append(T(318, 88, "+", size=22))
    cx, cy = 385, 96
    b.append(T(cx, cy + 6, "C", size=19, bold=True)); b.append(dbl(cx, cy - 8, cx, cy - 34)); b.append(T(cx, cy - 40, "O", color=RED, size=18, bold=True))
    b.append(line(cx - 9, cy + 10, cx - 28, cy + 26)); b.append(T(cx - 36, cy + 38, "R", size=17, bold=True))
    b.append(line(cx + 9, cy + 10, cx + 28, cy + 26)); b.append(T(cx + 38, cy + 38, "R′", size=17, bold=True))
    b.append(rect(cx - 14, cy - 54, 28, 26, "none", RED, 1.4))
    b.append(T(cx, 156, "aldehyde or ketone", size=12.5, bold=True))
    b.append(arrow(440, 88, 500, 88, NAVY, 2.2))
    o2, nx2, ny2 = dnp_ring(590, 84)
    b.append(o2); b.append(T(nx2, ny2 + 6, "N", size=16, bold=True)); b.append(T(nx2, ny2 + 28, "H", size=14, bold=True))
    b.append(line(nx2 + 10, ny2, nx2 + 26, ny2)); b.append(T(nx2 + 36, ny2 + 6, "N", size=16, bold=True))
    b.append(dbl(nx2 + 46, ny2, nx2 + 64, ny2)); b.append(T(nx2 + 74, ny2 + 6, "C", size=17, bold=True))
    b.append(line(nx2 + 80, ny2 - 6, nx2 + 94, ny2 - 24)); b.append(T(nx2 + 102, ny2 - 28, "R", size=16, bold=True))
    b.append(line(nx2 + 80, ny2 + 8, nx2 + 94, ny2 + 26)); b.append(T(nx2 + 104, ny2 + 38, "R′", size=16, bold=True))
    b.append(T(640, 156, "2,4-dinitrophenylhydrazone", size=12.5, bold=True, color="#b9770e"))
    b.append(T(640, 172, "(orange precipitate)", size=12, color="#b9770e"))
    b.append(T(470, 112, "+ H2O", size=14, bold=True))
    b.append(T(390, 192, "The boxed atoms leave together as water: a CONDENSATION reaction. The new C=N bond joins the two molecules.", size=12, color=BLU))
    return svg(790, 204, "".join(b))


def iodoform_steps():
    b = [T(10, 22, "Step 1 (halogenation)", size=13.5, bold=True, anchor="start", color=NAVY),
         T(30, 58, "R–CO–CH3", size=19, bold=True, anchor="start"), arrow(150, 52, 250, 52, NAVY, 2),
         T(200, 40, "I2, NaOH(aq)", size=12.5, color=RED, bold=True), T(270, 58, "R–CO–CI3", size=19, bold=True, anchor="start"),
         T(30, 82, "all three H on the CH3 are replaced by I", size=12, anchor="start", color=GREY),
         T(10, 118, "Step 2 (hydrolysis)", size=13.5, bold=True, anchor="start", color=NAVY),
         T(30, 154, "R–CO–CI3", size=19, bold=True, anchor="start"), arrow(150, 148, 250, 148, NAVY, 2),
         T(200, 136, "NaOH(aq)", size=12.5, color=RED, bold=True), TS(270, 154, "RCOO^−  +  CHI3", size=19, bold=True, anchor="start"),
         T(270, 178, "carboxylate ion + tri-iodomethane (pale yellow solid)", size=12, anchor="start", color=GREY)]
    return svg(690, 188, "".join(b))
