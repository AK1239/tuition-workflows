"""Primitives for the clean vector diagrams in notes (handwritten answer drawings use ink.py)."""
import math

NAVY, RED, GRN, GREY, BLUE = "#1b2a6b", "#c0392b", "#1e7a3a", "#666", "#d6e9fb"


def svg(w, h, body, cap=""):
    c = f'<div class="cap2">{cap}</div>' if cap else ""
    return (f'<div class="fig"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'font-family="Gill Sans" font-size="14">{body}</svg>{c}</div>')


def text(x, y, t, color="#111", anchor="middle", size=14, bold=False):
    weight = ' font-weight="bold"' if bold else ""
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" fill="{color}" font-size="{size}"{weight}>{t}</text>'


def line(x1, y1, x2, y2, color="#111", w=1.6, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{w}"{d}/>'


def arrow(x1, y1, x2, y2, color=RED, w=2.4):
    a = math.atan2(y2 - y1, x2 - x1)
    h = 9
    p = [(x2, y2), (x2 - h * math.cos(a - .42), y2 - h * math.sin(a - .42)), (x2 - h * math.cos(a + .42), y2 - h * math.sin(a + .42))]
    return (line(x1, y1, round(x2 - 6 * math.cos(a), 1), round(y2 - 6 * math.sin(a), 1), color, w)
            + '<path d="M' + " L".join(f"{x:.1f} {y:.1f}" for x, y in p) + f' Z" fill="{color}"/>')


def span(x1, y1, x2, y2, label, color=GREY, dy=-6, dx=0):
    """double-headed dimension arrow with a label."""
    return (arrow((x1 + x2) / 2, (y1 + y2) / 2, x1, y1, color, 1.2) + arrow((x1 + x2) / 2, (y1 + y2) / 2, x2, y2, color, 1.2)
            + text((x1 + x2) / 2 + dx, (y1 + y2) / 2 + dy, label, color))


def rect(x, y, w, h, fill="#ddd", stroke="#111", sw=1.4):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def dot(x, y, r=4.5, color="#111"):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{color}"/>'


def pivot(x, y):
    return f'<path d="M{x} {y} L{x-13} {y+24} L{x+13} {y+24} Z" fill="#bbb" stroke="#111" stroke-width="1.4"/>' + line(x - 24, y + 24, x + 24, y + 24)
