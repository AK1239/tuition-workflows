"""Shared set-up: reuse questions, answers and drawings from the organic bank."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.append(os.path.join(HERE, "..", "organic"))
sys.path.append(os.path.join(HERE, "..", "may_june_2026"))
from common import *
import t_intro, t_hydro


def from_bank(mod, label, src=None):
    x = dict(next(i for i in mod.ITEMS if i['kind'] == 'struct' and i['label'] == label))
    if src:
        x['src'] = src
    return x


def mcq(n, q, letter, reason, src, extra=""):
    return item("mcq", str(n), q, ans(f"<b>{letter}</b> — {reason}" + extra), src)


def compact(items, w=72):
    """shrink scanned structured questions so the answer fits under the question."""
    for x in items:
        if x['kind'] == 'struct' and '<img' in x['q']:
            x['q'] = f"<div style='width:{w}%;margin:0 auto'>{x['q']}</div>"
