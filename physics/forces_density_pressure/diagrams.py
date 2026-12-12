"""This topic's diagrams."""
import math
from svgkit import *


def centre_of_gravity():
    b = rect(30, 40, 240, 14) + dot(150, 47) + arrow(150, 47, 150, 120) + text(162, 116, "W", RED, "start", bold=True)
    b += text(150, 30, "G (mid-point)") + text(150, 145, "uniform rule", NAVY, bold=True)
    b += '<path d="M350 42 L470 38 Q585 24 590 47 Q585 72 470 58 L350 52 Z" fill="#ddd" stroke="#111" stroke-width="1.4"/>'
    b += dot(515, 47) + arrow(515, 47, 515, 120) + text(527, 116, "W", RED, "start", bold=True)
    b += text(515, 18, "G (towards heavy end)") + text(470, 145, "non-uniform bat", NAVY, bold=True)
    return svg(620, 155, b)


def moment_two_ways():
    # panel 1: perpendicular distance to the line of action
    b = text(150, 16, "Method 1: find the perpendicular distance", NAVY, bold=True)
    b += rect(40, 80, 200, 12) + dot(40, 86, 6) + text(30, 110, "P", anchor="middle", bold=True)
    ex, ey = 240, 86
    ux, uy = .5, -.866
    b += arrow(ex, ey, ex + 62 * ux, ey + 62 * uy) + text(282, 34, "F", RED, bold=True)
    b += line(ex, ey, ex - 95 * ux, ey - 95 * uy, RED, 1.2, "5 4")
    # foot of perpendicular from P(40,86) on the line of action
    t = (40 - ex) * ux + (86 - ey) * uy
    fx, fy = ex + t * ux, ey + t * uy
    b += line(40, 86, round(fx, 1), round(fy, 1), GRN, 2.2, "6 3") + dot(round(fx, 1), round(fy, 1), 3, GRN)
    b += text(62, 142, "d = L sin θ", GRN, bold=True) + line(240, 86, 285, 86, GREY, 1, "4 3") + text(266, 79, "θ") + span(40, 62, 240, 62, "L", dy=-5)
    b += text(150, 200, "moment = F × d = F L sin θ", "#111", bold=True)
    # panel 2: resolve the force
    b += line(315, 10, 315, 204, "#bbb", 1)
    b += text(480, 16, "Method 2: resolve the force", NAVY, bold=True)
    b += rect(365, 100, 200, 12) + dot(365, 106, 6) + text(355, 130, "P", bold=True)
    ex, ey = 565, 106
    b += arrow(ex, ey, ex + 45, ey - 78) + text(620, 30, "F", RED, bold=True)
    b += arrow(ex, ey, ex, ey - 78, BLUE and "#2a5db0", 2) + text(556, 40, "F sin θ", "#2a5db0", "end")
    b += arrow(ex, ey, ex + 45, ey, "#2a5db0", 2) + text(590, 128, "F cos θ", "#2a5db0")
    b += text(590, 98, "θ") + span(365, 135, 565, 135, "L", dy=16)
    b += text(480, 200, "moment = (F sin θ) × L", "#111", bold=True)
    return svg(640, 208, b, "F cos θ points straight at P, so it has no turning effect.")


def couple():
    b = f'<circle cx="160" cy="100" r="70" fill="none" stroke="#111" stroke-width="7"/>' + dot(160, 100, 6)
    b += line(90, 100, 230, 100, "#111", 3)
    b += arrow(90, 100, 90, 175) + text(78, 168, "F", RED, "end", bold=True)
    b += arrow(230, 100, 230, 25) + text(242, 36, "F", RED, "start", bold=True)
    b += line(90, 182, 90, 205, GREY, 1) + line(230, 106, 230, 205, GREY, 1) + span(90, 198, 230, 198, "s", dy=16)
    b += text(400, 60, "equal in size", NAVY, "start", bold=True) + text(400, 84, "opposite in direction", NAVY, "start", bold=True)
    b += text(400, 108, "parallel, NOT on the same line", NAVY, "start", bold=True)
    b += text(400, 145, "resultant force = 0", "#111", "start") + text(400, 167, "torque τ = F × s", "#111", "start", bold=True)
    return svg(640, 222, b)


def seesaw():
    b = rect(40, 80, 520, 12) + pivot(260, 92)
    b += rect(75, 50, 40, 30, "#c9d6ee") + arrow(95, 92, 95, 160) + text(95, 176, "W₁", RED, bold=True)
    b += rect(490, 58, 30, 22, "#c9d6ee") + arrow(505, 92, 505, 140) + text(505, 156, "W₂", RED, bold=True)
    b += span(95, 30, 260, 30, "d₁") + span(260, 30, 505, 30, "d₂") + line(260, 22, 260, 80, GREY, 1, "4 4")
    b += arrow(260, 148, 260, 118, GRN) + text(292, 140, "R", GRN, bold=True)
    b += text(105, 205, "anticlockwise: W₁d₁", NAVY, bold=True) + text(470, 205, "clockwise: W₂d₂", NAVY, bold=True)
    return svg(600, 215, b, "Balanced: W₁d₁ = W₂d₂ and R = W₁ + W₂ (+ weight of beam).")


def two_supports():
    x = lambda m: 70 + 120 * m
    b = rect(x(0), 70, 480, 12) + pivot(x(0), 82) + pivot(x(3), 82)
    b += text(x(0) - 14, 68, "A", bold=True) + text(x(3), 64, "B", bold=True)
    b += arrow(x(0), 150, x(0), 110, GRN) + text(x(0) - 26, 140, "R<tspan font-size='10' dy='3'>A</tspan>", GRN, bold=True)
    b += arrow(x(3), 150, x(3), 110, GRN) + text(x(3) + 28, 140, "R<tspan font-size='10' dy='3'>B</tspan>", GRN, bold=True)
    b += arrow(x(2), 82, x(2), 140) + text(x(2), 158, "200 N", RED, bold=True)
    b += arrow(x(2.5), 18, x(2.5), 68) + text(x(2.5) + 34, 30, "600 N", RED, bold=True)
    b += span(x(0), 175, x(2), 175, "2.0 m", dy=-5) + span(x(0), 202, x(2.5), 202, "2.5 m", dy=-5)
    b += span(x(0), 229, x(3), 229, "3.0 m", dy=-5)
    return svg(600, 240, b)


def hinge_cable():
    b = rect(40, 0, 24, 205, "#bbb") + rect(64, 160, 260, 12) + dot(64, 166, 7)
    ex, wy = 324, round(166 - 260 * math.tan(math.radians(30)), 1)
    b += line(64, wy, ex, 166, "#111", 1.8)
    b += arrow(ex, 166, ex - 95 * .866, 166 - 95 * .5) + text(258, 108, "T", RED, bold=True)
    b += text(278, 156, "30°") + arrow(194, 172, 194, 215) + text(206, 214, "80 N", RED, "start", bold=True)
    b += arrow(64, 166, 128, 166, GRN) + text(118, 156, "H", GRN, bold=True)
    b += arrow(64, 166, 64, 108, GRN) + text(80, 116, "V", GRN, bold=True)
    b += span(64, 234, 324, 234, "2.0 m", dy=-5)
    b += text(400, 90, "take moments", NAVY, "start", bold=True) + text(400, 112, "about the hinge:", NAVY, "start", bold=True)
    b += text(400, 134, "H and V vanish", NAVY, "start")
    return svg(560, 242, b)


def triangle_method():
    b = line(60, 15, 200, 15, "#111", 3)
    for i in range(70, 200, 16):
        b += line(i, 15, i + 8, 5, "#111", 1)
    ox, oy = 130, 15
    px, py = ox + 130 * .5, oy + 130 * .866
    b += line(ox, oy, px, py, "#111", 1.6) + line(ox, oy, ox, 150, GREY, 1, "4 4") + text(143, 58, "30°")
    b += rect(px - 13, py - 13, 26, 26, "#c9d6ee")
    b += arrow(px, py, px - 30, py - 52, GRN) + text(px - 36, py - 40, "T", GRN, bold=True)
    b += arrow(px, py, px + 62, py) + text(px + 74, py + 5, "F", RED, "start", bold=True)
    b += arrow(px, py, px, py + 72) + text(px + 10, py + 68, "40 N", RED, "start", bold=True)
    b += text(160, 228, "free-body diagram", NAVY, bold=True)
    b += text(330, 110, "➜", NAVY, size=30)
    ax, ay, h = 510, 40, 140
    wx = h * math.tan(math.radians(30))
    b += arrow(ax, ay, ax, ay + h) + text(ax - 10, ay + 75, "W = 40 N", RED, "end", bold=True)
    b += arrow(ax, ay + h, ax + wx, ay + h) + text(ax + wx / 2, ay + h + 20, "F", RED, bold=True)
    b += arrow(round(ax + wx, 1), ay + h, ax, ay, GRN) + text(ax + wx / 2 + 12, ay + h / 2 - 4, "T", GRN, "start", bold=True)
    b += text(ax + 14, ay + 34, "30°") + text(540, 228, "closed vector triangle", NAVY, bold=True)
    return svg(640, 240, b)


def column():
    b = rect(60, 40, 220, 190, BLUE, "none")
    b += line(60, 20, 60, 230, "#111", 2) + line(60, 230, 280, 230, "#111", 2) + line(280, 230, 280, 20, "#111", 2) + line(60, 40, 280, 40, "#2a5db0", 1.6)
    b += '<rect x="130" y="40" width="80" height="140" fill="#8bbcec" fill-opacity=".55" stroke="#111" stroke-dasharray="5 3"/>'
    b += f'<ellipse cx="170" cy="180" rx="40" ry="7" fill="#1b2a6b" fill-opacity=".35" stroke="{NAVY}"/>' + text(170, 204, "area A", NAVY, bold=True)
    b += span(108, 40, 108, 180, "h", dy=4, dx=-12)
    b += arrow(170, 90, 170, 150) + text(188, 125, "W", RED, "start", bold=True)
    b += text(330, 70, "volume of liquid column  V = A h", "#111", "start")
    b += text(330, 100, "mass  m = ρV = ρAh", "#111", "start")
    b += text(330, 130, "weight  W = mg = ρAhg", "#111", "start")
    b += text(330, 165, "pressure  p = W / A = ρAhg / A", "#111", "start")
    b += text(330, 200, "p = ρgh", NAVY, "start", 20, True)
    return svg(640, 240, b)


def vessels():
    b = ""
    shapes = ["M40 30 L40 160 L140 160 L140 30", "M190 30 L235 160 L285 160 L330 30", "M400 30 L400 110 L370 160 L470 160 L440 110 L440 30", "M510 30 L510 160 L545 160 L545 30"]
    fills = ["M40 60 L40 160 L140 160 L140 60 Z", "M200.4 60 L235 160 L285 160 L319.6 60 Z", "M400 60 L400 110 L370 160 L470 160 L440 110 L440 60 Z", "M510 60 L510 160 L545 160 L545 60 Z"]
    for f, s in zip(fills, shapes):
        b += f'<path d="{f}" fill="{BLUE}"/><path d="{s}" fill="none" stroke="#111" stroke-width="2"/>'
    b += line(20, 160, 580, 160, RED, 1.4, "7 4") + line(20, 60, 580, 60, "#2a5db0", 1.2, "3 3")
    b += span(575, 60, 575, 160, "h", dy=4, dx=12)
    b += text(300, 190, "same liquid, same depth h  →  same pressure along the red line", NAVY, bold=True)
    return svg(600, 200, b)


def upthrust_block():
    b = rect(40, 20, 300, 220, BLUE, "none") + line(40, 20, 340, 20, "#2a5db0", 1.8)
    b += rect(140, 80, 100, 90, "#c9a77c")
    for i, x in enumerate((160, 190, 220)):
        b += arrow(x, 55, x, 79, NAVY, 2)
        b += arrow(x, 220, x, 171, NAVY, 2)
    for y, l in ((95, 22), (125, 32), (155, 42)):
        b += arrow(139 - l, y, 139, y, GREY, 1.6) + arrow(241 + l, y, 241, y, GREY, 1.6)
    b += span(100, 20, 100, 80, "h₁", dy=4, dx=-13) + span(70, 20, 70, 170, "h₂", dy=4, dx=-13)
    b += text(370, 70, "top:  p₁ = ρg h₁  (smaller)", "#111", "start")
    b += text(370, 100, "bottom:  p₂ = ρg h₂  (larger)", "#111", "start")
    b += text(370, 140, "side forces cancel", GREY, "start")
    b += text(370, 180, "U = p₂A − p₁A = ρg(h₂ − h₁)A", "#111", "start")
    b += text(370, 215, "U = ρgV", NAVY, "start", 20, True)
    return svg(640, 250, b)


def floating():
    b = ""
    for i, (title, top, rel) in enumerate((("floats: U = W", 62, "eq"), ("rises: U > W", 115, "up"), ("sinks: U < W", 115, "dn"))):
        x = 20 + 210 * i
        b += rect(x, 70, 170, 110, BLUE, "none") + line(x, 70, x + 170, 70, "#2a5db0", 1.8)
        b += rect(x + 60, top, 50, 40, "#c9a77c")
        cy = top + 20
        u, w = {"eq": (52, 52), "up": (62, 34), "dn": (34, 62)}[rel]
        b += arrow(x + 72, cy, x + 72, cy - u, GRN) + text(x + 58, cy - u + 12, "U", GRN, bold=True)
        b += arrow(x + 98, cy, x + 98, cy + w) + text(x + 112, cy + w - 2, "W", RED, bold=True)
        b += text(x + 85, 222, title, NAVY, bold=True)
    return svg(640, 228, b)
