"""Shared helpers for the physical-chemistry topic files."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "toolkit"))
from common import *
from graphs import *

_custom, _scene = custom, scene


def custom(k, fn, caption=None, scale=1.55, pad=14):
    return _custom(k, fn, caption=caption, scale=scale, pad=pad)


def scene(k, fn, scale=1.45, pad=14, cls="scene"):
    return _scene(k, fn, scale=scale, pad=pad, cls=cls)

G = 'src/Ideal_Gases_Worksheet/'
E = 'src/Equlibira_Worksheet_1/'
R = 'src/Rate_of_Reactions_Worksheet/'
BD = 'dx/Bonding_Worksheet/media/image%d.png'


def gi(n, k, crop=None):
    import glob
    return im(glob.glob(f"{G}doc-{n}_{k}.*")[0], crop)


def ei(n, k, crop=None):
    import glob
    return im(glob.glob(f"{E}doc-{n}_{k}.*")[0], crop)


def ri(n, k, crop=None):
    import glob
    return im(glob.glob(f"{R}doc-{n}_{k}.*")[0], crop)


def bi(n, crop=None):
    return im(BD % n, crop)


def A(letter, text=""):
    return f'<div class="al"><b>Answer: {letter}</b>' + (f" — {text}" if text else "") + "</div>"


def steps(*xs, start=1):
    return '<ol class="st">' + "".join(f"<li>{x}</li>" for x in xs) + "</ol>"


def fin(t):
    return f'<div class="fin">{t}</div>'


def own(t="Own working (no mark scheme supplied) — please check"):
    return f'<div class="own">⚑ {t}</div>'


def key(letter, text):
    return f'<span class="ky"><b>{letter}</b> {text}</span>'


def wrong(*rows):
    """rows = (letter, reason) -> small elimination table"""
    return tab(["option", "why it is right / wrong"], rows, "mk")


def scn(k, fn, scale=1.45, pad=10):
    return scene(k, fn, scale=scale, pad=pad)


def ice(rows, headers=("", "initial / mol", "change / mol", "equilibrium / mol")):
    return tab(list(headers), rows, "")
