#!/usr/bin/env python3
"""Organic cheatcode (propene hub), two diagram pages + table: blank and answers PDFs.
Run: python3 chemistry/schemes/cheatcode/build.py"""
import os, random, re, shutil, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "toolkit"))
import build as B                                  # noqa
from render import CSS                             # noqa

INK, PENCIL = "#1b2a6b", "#555"
random.seed(11)
j = lambda a=1.4: random.uniform(-a, a)


def fmt(t):
    toks = re.findall(r"\^.|(?<=[A-Za-z\)])\d+|[^\^]+?(?=\^|(?<=[A-Za-z\)])\d|$)", t)
    out, cur = "", 0
    for k in toks:
        tgt, txt, fs = (-8, k[1], "72%") if k.startswith("^") else (6, k, "72%") if k.isdigit() else (0, k, "100%")
        out += f"<tspan dy='{tgt - cur}' font-size='{fs}'>{txt}</tspan>"
        cur = tgt
    return out + (f"<tspan dy='{-cur}'> </tspan>" if cur else "")


def hfmt(t):
    t = re.sub(r"(?<=[A-Za-z\)])(\d+)", r"<sub>\1</sub>", t)
    return re.sub(r"\^(.)", r"<sup>\1</sup>", t)


# id: (cx, cy, w, h, formula lines, name, letter, given?)
N1 = {
 "I": (180, 90, 320, 84, ["(CH3)2C(OH)CN"], "2-hydroxy-2-methylpropanenitrile", "I", False),
 "ket": (620, 90, 220, 84, ["CH3COCH3"], "propanone", None, True),
 "H": (1000, 90, 250, 84, ["CH3CH(OH)CH3"], "propan-2-ol", "H", False),
 "cl2p": (1400, 90, 260, 84, ["CH3CHClCH3"], "2-chloropropane", None, True),
 "E": (600, 290, 280, 84, ["CH3COO^-Na^+"], "sodium ethanoate", "E", False),
 "A": (1000, 290, 260, 84, ["CH3CHBrCH3"], "2-bromopropane", "A", False),
 "ace": (600, 490, 240, 84, ["CH3COOH"], "ethanoic acid", None, True),
 "propene": (1000, 490, 250, 84, ["CH3CH=CH2"], "propene", None, True),
 "diol": (600, 690, 280, 84, ["CH3CH(OH)CH2OH"], "propane-1,2-diol", None, True),
 "p2ol": (1400, 730, 250, 84, ["CH3CH(OH)CH3"], "propan-2-ol", None, True),
 "G": (200, 690, 290, 90, ["CHI3 (yellow ppt)"], "+ HOCH2COO^-Na^+", "G", False),
 "F": (600, 890, 260, 84, ["CH3COCOOH"], "2-oxopropanoic acid", "F", False),
 "K": (200, 890, 290, 84, ["CH3COCOO^-Na^+"], "sodium 2-oxopropanoate", "K", False),
}
N2 = {
 "propene": (190, 90, 230, 84, ["CH3CH=CH2"], "propene", None, True),
 "propane": (560, 90, 230, 84, ["CH3CH2CH3"], "propane", None, True),
 "cl1": (930, 90, 240, 84, ["CH3CH2CH2Cl"], "1-chloropropane", None, True),
 "nit": (1300, 90, 250, 84, ["CH3CH2CH2CN"], "butanenitrile", None, True),
 "amine": (1670, 90, 250, 84, ["CH3CH2CH2NH2"], "propylamine", None, True),
 "J": (560, 330, 250, 84, ["CH3CH2CH2CH2OH"], "butan-1-ol", "J", False),
 "pair": (1115, 330, 640, 84, ["CH3CH2CH2COOH  +  CH3CH2CH2OH"], "butanoic acid + propan-1-ol", None, True),
 "cl2": (1670, 330, 250, 84, ["CH3CH2CH2Cl"], "1-chloropropane", None, True),
 "C": (480, 570, 330, 100, ["CH3CH2CH2COOH +", "CH3CH2CH2OH"], "butanoic acid + propan-1-ol", "C", False),
 "B": (930, 570, 340, 84, ["CH3CH2CH2COOCH2CH2CH3"], "propyl butanoate", "B", False),
 "pr3": (1300, 570, 250, 84, ["CH3CH=CH2"], "propene", None, True),
 "pr2": (1670, 570, 250, 84, ["CH3CH=CH2"], "propene", None, True),
 "D": (930, 800, 340, 100, ["CH3CH2CH2COO^-Na^+ +", "CH3CH2CH2OH"], "sodium butanoate + propan-1-ol", "D", False),
}

# (page, num, points, segment holding the number, label side, short label, type, full reagents, from, to)   "|" = new line
R = [
 (1, 1, [(1000, 448), (1000, 332)], 0, "right", "HBr(g)", "Electrophilic addition", "HBr(g), room temperature", "propene", "A"),
 (1, 2, [(1125, 470), (1400, 470), (1400, 134)], 1, "left", "HCl(g)", "Electrophilic addition", "HCl(g), room temperature", "propene", "CH3CHClCH3"),
 (1, 24, [(1125, 510), (1400, 510), (1400, 688)], 1, "left", "H2O(g) / H3PO4,|300 °C, 60 atm", "Electrophilic addition (hydration)", "H2O(g) with H3PO4 catalyst, 300 °C, 60 atm", "propene", "CH3CH(OH)CH3"),
 (1, 12, [(875, 490), (722, 490)], 0, "above", "hot conc.|acidified KMnO4", "Oxidative cleavage (oxidation)", "hot, concentrated acidified KMnO4 (also gives CO2)", "propene", "CH3COOH"),
 (1, 13, [(600, 448), (600, 334)], 0, "left", "Na2CO3", "Acid–carbonate (neutralisation)", "Na2CO3(aq), room temperature (CO2 fizzes)", "CH3COOH", "E"),
 (1, 14, [(940, 532), (940, 690), (742, 690)], 1, "above", "cold dil.|acidified KMnO4", "Oxidation (to a diol)", "cold, dilute acidified KMnO4 (purple → colourless)", "propene", "CH3CH(OH)CH2OH"),
 (1, 15, [(600, 732), (600, 846)], 0, "right", "[O]", "Oxidation (primary → acid, secondary → ketone)", "excess acidified K2Cr2O7 (orange → green), heat under reflux", "CH3CH(OH)CH2OH", "F"),
 (1, 16, [(460, 690), (347, 690)], 0, "above", "I2(aq),|alkaline", "Oxidation: tri-iodomethane (iodoform) reaction", "I2(aq) + NaOH(aq), warm (yellow ppt of CHI3)", "CH3CH(OH)CH2OH", "G"),
 (1, 25, [(470, 890), (347, 890)], 0, "below", "Na2CO3(aq)", "Acid–carbonate (neutralisation)", "Na2CO3(aq), room temperature (CO2 fizzes)", "F", "K"),
 (1, 17, [(1270, 90), (1127, 90)], 0, "above", "NaOH(aq)", "Nucleophilic substitution (hydrolysis)", "NaOH(aq), heat under reflux", "CH3CHClCH3", "H"),
 (1, 26, [(875, 90), (732, 90)], 0, "above", "[O]", "Oxidation (secondary alcohol → ketone)", "acidified K2Cr2O7, heat under reflux", "H", "CH3COCH3"),
 (1, 18, [(508, 90), (342, 90)], 0, "above", "KCN / HCN", "Nucleophilic addition", "KCN with a little HCN, room temperature", "CH3COCH3", "I"),
 (2, 4, [(307, 90), (443, 90)], 0, "above", "H2 / Ni", "Addition (hydrogenation) / reduction", "H2(g), Ni catalyst, about 150 °C", "propene", "CH3CH2CH3"),
 (2, 5, [(677, 90), (810, 90)], 0, "above", "Cl2,|UV light", "Free-radical substitution", "Cl2(g), UV light", "CH3CH2CH3", "CH3CH2CH2Cl"),
 (2, 7, [(1052, 90), (1173, 90)], 0, "above", "KCN in|ethanol,|reflux", "Nucleophilic substitution", "KCN dissolved in ethanol, heat under reflux", "CH3CH2CH2Cl", "CH3CH2CH2CN"),
 (2, 6, [(930, 134), (930, 288)], 0, "left", "NaOH(aq),|reflux", "Nucleophilic substitution (hydrolysis)", "NaOH(aq), heat under reflux", "CH3CH2CH2Cl", "CH3CH2CH2OH"),
 (2, 8, [(1300, 134), (1300, 288)], 0, "right", "dil. H2SO4,|reflux", "Acid hydrolysis of a nitrile", "dilute H2SO4 (or HCl), heat under reflux", "CH3CH2CH2CN", "CH3CH2CH2COOH"),
 (2, 22, [(795, 330), (687, 330)], 0, "above", "[H]", "Reduction", "LiAlH4 in dry ether", "CH3CH2CH2COOH", "J"),
 (2, 19, [(1435, 330), (1543, 330)], 0, "above", "PCl5", "Nucleophilic substitution (OH replaced by Cl)", "PCl5, room temperature (or SOCl2)", "CH3CH2CH2OH", "CH3CH2CH2Cl"),
 (2, 23, [(1670, 288), (1670, 134)], 0, "left", "excess NH3 in|ethanol, sealed|tube, heat", "Nucleophilic substitution", "excess NH3 dissolved in ethanol, heat in a sealed tube", "CH3CH2CH2Cl", "CH3CH2CH2NH2"),
 (2, 20, [(1670, 374), (1670, 528)], 0, "left", "NaOH in|ethanol, heat", "Elimination", "NaOH in ethanol, heat under reflux", "CH3CH2CH2Cl", "CH3CH=CH2"),
 (2, 9, [(930, 374), (930, 528)], 0, "right", "conc. H2SO4,|heat", "Esterification (condensation)", "conc. H2SO4 catalyst, heat", "CH3CH2CH2COOH + CH3CH2CH2OH", "B"),
 (2, 21, [(1300, 374), (1300, 528)], 0, "right", "conc. H2SO4,|170 °C", "Elimination (dehydration)", "conc. H2SO4 (or H3PO4), heat to about 170 °C", "CH3CH2CH2OH", "CH3CH=CH2"),
 (2, 10, [(760, 570), (647, 570)], 0, "below", "acid|hydrolysis", "Acid hydrolysis of an ester", "dilute H2SO4 (or HCl), heat under reflux", "B", "C"),
 (2, 11, [(930, 614), (930, 748)], 0, "right", "alkali|hydrolysis", "Alkaline hydrolysis of an ester", "NaOH(aq), heat under reflux", "B", "D"),
]
GIVEN = {1: "HBr(g)", 4: "H2 / Ni", 10: "acid|hydrolysis", 11: "alkali|hydrolysis", 13: "Na2CO3", 15: "[O]", 16: "I2(aq),|alkaline",
         17: "NaOH(aq)", 18: "KCN / HCN", 22: "[H]", 26: "[O]"}
ANS_LABEL = {  # fuller reagent labels for the answers diagram
 1: "HBr(g)", 2: "HCl(g)", 4: "H2 / Ni,|heat", 5: "Cl2,|UV light", 6: "NaOH(aq),|reflux", 7: "KCN in|ethanol,|reflux", 8: "dil. H2SO4,|reflux",
 9: "conc. H2SO4,|heat", 10: "dil. acid,|reflux", 11: "NaOH(aq),|reflux", 12: "hot conc.|acidified KMnO4", 13: "Na2CO3(aq)",
 14: "cold dil. acidified|KMnO4", 15: "K2Cr2O7 / H^+,|excess, reflux", 16: "I2(aq), NaOH(aq),|warm", 17: "NaOH(aq),|reflux", 18: "KCN / HCN",
 19: "PCl5", 20: "NaOH in|ethanol, heat", 21: "conc. H2SO4,|170 °C", 22: "LiAlH4,|dry ether", 23: "excess NH3 in|ethanol, sealed|tube, heat",
 24: "H2O(g) / H3PO4,|300 °C, 60 atm", 25: "Na2CO3(aq)", 26: "K2Cr2O7 / H^+,|reflux"}
LET = {"A": "CH3CHBrCH3 (2-bromopropane)", "E": "CH3COO^-Na^+ (sodium ethanoate)", "F": "CH3COCOOH (2-oxopropanoic acid)",
       "G": "CHI3 (yellow ppt) + HOCH2COO^-Na^+", "K": "CH3COCOO^-Na^+ (sodium 2-oxopropanoate)",
       "B": "CH3CH2CH2COOCH2CH2CH3 (propyl butanoate)", "C": "CH3CH2CH2COOH + CH3CH2CH2OH",
       "D": "CH3CH2CH2COO^-Na^+ + CH3CH2CH2OH", "H": "CH3CH(OH)CH3 (propan-2-ol)", "I": "(CH3)2C(OH)CN (hydroxynitrile)",
       "J": "CH3CH2CH2CH2OH (butan-1-ol)"}


def box(n, answers):
    cx, cy, w, h, lines, name, letter, given = n
    x0, x1, y0, y1 = cx - w / 2, cx + w / 2, cy - h / 2, cy + h / 2
    pts = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    o = ""
    for i in range(4):
        (a, b), (c, e) = pts[i], pts[(i + 1) % 4]
        o += f"<path d='M{a+j():.1f},{b+j():.1f} L{c+j():.1f},{e+j():.1f}' stroke='{PENCIL}' stroke-width='2.2' fill='none' stroke-linecap='round'/>"
    if letter:
        o += (f"<circle cx='{x0:.0f}' cy='{y0:.0f}' r='17' fill='#fff' stroke='{INK}' stroke-width='2.2'/>"
              f"<text x='{x0:.0f}' y='{y0 + 8:.0f}' text-anchor='middle' class='ltr'>{letter}</text>")
    if given or answers:
        vis = max(len(re.sub(r"[\^]", "", l)) for l in lines)
        fs = int(min(30, (w - 70) / (0.66 * vis)))
        k = len(lines)
        y = cy - 4 - (k - 1) * fs * 0.5 + (0 if answers else 12)
        for i, ln in enumerate(lines):
            o += f"<text x='{cx}' y='{y + i * fs:.1f}' text-anchor='middle' class='ink' font-size='{fs}'>{fmt(ln)}</text>"
        if answers:
            nfs = min(18, (w - 20) / (0.5 * len(re.sub(r"[\^]", "", name))))
            o += f"<text x='{cx}' y='{y1 - 10:.1f}' text-anchor='middle' class='nm' font-size='{nfs:.1f}'>{fmt(name)}</text>"
    return o


def arrow(r, answers):
    num, pts, seg, side = r[1], r[2], r[3], r[4]
    lab = ANS_LABEL[num] if answers else GIVEN.get(num)
    d = "M" + " L".join(f"{x},{y}" for x, y in pts)
    (xa, ya), (xb, yb) = pts[-2], pts[-1]
    import math
    a = math.atan2(yb - ya, xb - xa)
    hx = [(xb - 17 * math.cos(a - .4), yb - 17 * math.sin(a - .4)), (xb - 17 * math.cos(a + .4), yb - 17 * math.sin(a + .4))]
    (sx, sy), (ex, ey) = pts[seg], pts[seg + 1]
    cx, cy = (sx + ex) / 2, (sy + ey) / 2
    o = (f"<path d='{d}' stroke='{PENCIL}' stroke-width='2.6' fill='none' stroke-linejoin='round'/>"
         f"<path d='M{hx[0][0]:.1f},{hx[0][1]:.1f} L{xb},{yb} L{hx[1][0]:.1f},{hx[1][1]:.1f}' stroke='{PENCIL}' stroke-width='2.6' fill='none' stroke-linecap='round' stroke-linejoin='round'/>"
         f"<circle cx='{cx:.0f}' cy='{cy:.0f}' r='17' fill='#fff' stroke='{PENCIL}' stroke-width='2.2'/>"
         f"<text x='{cx:.0f}' y='{cy + 7:.0f}' text-anchor='middle' class='num'>{num}</text>")
    if lab:
        ls = lab.split("|"); n = len(ls); lh = 25
        for i, t in enumerate(ls):
            if side == "above":
                tx, ty, an = cx, cy - 30 - (n - 1 - i) * lh, "middle"
            elif side == "below":
                tx, ty, an = cx, cy + 42 + i * lh, "middle"
            elif side == "right":
                tx, ty, an = cx + 28, cy + 8 + (i - (n - 1) / 2) * lh, "start"
            else:
                tx, ty, an = cx - 28, cy + 8 + (i - (n - 1) / 2) * lh, "end"
            o += f"<text x='{tx:.0f}' y='{ty:.0f}' text-anchor='{an}' class='rg'>{fmt(t)}</text>"
    return o


def svg(page, answers):
    nodes, vb = (N1, "0 5 1600 1000") if page == 1 else (N2, "0 5 1860 880")
    s = "".join(box(n, answers) for n in nodes.values())
    s += "".join(arrow(r, answers) for r in R if r[0] == page)
    return f"<svg viewBox='{vb}' xmlns='http://www.w3.org/2000/svg'>{s}</svg>"


def cell(x, answers):
    if x in LET:
        return f"<b>{x}</b>" + (f" = {hfmt(LET[x])}" if answers else "")
    return hfmt(x)


def table(answers):
    rows = "".join(
        f"<tr><td class='c'>{r[1]}</td><td>{cell(r[8], answers)}</td><td>{cell(r[9], answers)}</td>"
        f"<td>{r[6] if answers else ''}</td><td>{hfmt(r[7]) if answers else hfmt(GIVEN.get(r[1], '').replace('|', ' '))}</td></tr>"
        for r in sorted(R, key=lambda r: r[1]))
    return "<table class='t'><tr><th>No.</th><th>From</th><th>To</th><th>Type of reaction</th><th>Reagents and conditions</th></tr>" + rows + "</table>"


CSSX = f"""@page{{size:A4 landscape;margin:10mm 12mm 16mm 12mm}}
body{{margin:0}} h1{{font-size:16pt;margin:0 0 1mm;color:#1b2a6b}} .sub{{font-size:9.5pt;color:#444;margin-bottom:1mm}}
.ink{{font-family:'Bradley Hand','Noteworthy',cursive;font-weight:bold;fill:{INK}}}
.nm{{font-family:'Bradley Hand','Noteworthy',cursive;fill:#555}}
.ltr{{font-family:'Bradley Hand','Noteworthy',cursive;font-weight:bold;fill:{INK};font-size:21px}}
.rg{{font-family:'Gill Sans MT','Gill Sans',sans-serif;font-size:22px;fill:#111}}
.num{{font-family:'Gill Sans MT','Gill Sans',sans-serif;font-weight:bold;font-size:19px;fill:#c62828}}
svg{{display:block;height:162mm;width:auto;max-width:100%;margin:0 auto}}
.pg{{break-after:page}} table.t{{border-collapse:collapse;width:100%;font-size:9.6pt}}
.t th{{background:#1b2a6b !important;color:#fff !important;text-align:left;padding:1.6mm 2mm}} .t td{{border:1px solid #bbb;padding:1.4mm 2mm;vertical-align:top;height:7.4mm}}
.t td.c{{text-align:center;font-weight:bold;color:#c62828;width:11mm}} .t tr{{break-inside:avoid}}
"""


def make(answers):
    tag = "Answers" if answers else "Blank"
    t1 = f"Organic cheatcode, part 1: propene, alcohols, carbonyls and acids ({tag.lower()})"
    t2 = f"Organic cheatcode, part 2: halogenoalkanes, nitriles and esters ({tag.lower()})"
    sub = ("Boxes completed in blue; the table at the end explains every numbered arrow." if answers else
           "Give the type of reaction and the reagents and conditions for each numbered arrow, and fill every empty box. Reagents already given are on the arrows.")
    html = (f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>{CSS}{CSSX}</style></head><body>"
            f"<div class='pg'><h1>{t1}</h1><div class='sub'>{sub}</div>{svg(1, answers)}</div>"
            f"<div class='pg'><h1>{t2}</h1><div class='sub'>{sub}</div>{svg(2, answers)}</div>"
            f"<h1>Organic cheatcode: all reactions ({tag.lower()})</h1><div class='sub'>{'Type of reaction and reagents and conditions for every arrow.' if answers else 'Write the type of reaction and the reagents and conditions.'}</div>{table(answers)}</body></html>")
    h = os.path.join(HERE, f"_2p_{tag}.html"); p = os.path.join(HERE, f"_2p_{tag}.pdf")
    open(h, "w").write(html); B.to_pdf(h, p)
    ok, msgs, pages = B.check(p, None)
    print(tag, "OK" if ok else "FAIL", pages, "pages", msgs)
    out = os.path.join(B.ROOT, "output", "Chemistry", "Organic Chemistry", f"Organic cheatcode (2-page) - {tag}.pdf")
    os.makedirs(os.path.dirname(out), exist_ok=True); shutil.copy(p, out); print(out)


make(False); make(True)
