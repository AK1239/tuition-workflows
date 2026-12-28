import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "organic"))
from common import *

SC = lambda s: '<div class="scene">' + s.svg() + '</div>'
def q(*n, w=82):
    """question images at w% of the text width, so each question and its answer share a page"""
    return "<style>.it{break-inside:avoid}</style>" + "".join(im(f"src/q{i}.png").replace('class="qi"', f'class="qi" style="max-width:{w}%"') for i in n)
