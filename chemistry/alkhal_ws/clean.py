"""dx media -> src/qN.png (white background, trimmed); image4/5 split into separate questions at blank bands."""
from PIL import Image, ImageChops
CROP = {7: (0.03, 1), 8: (0, 1)}
def load(n):
    im = Image.open(f"dx/ALKENES_AND_HALOGONALKANES/media/image{n}.png").convert("RGBA")
    im = Image.alpha_composite(Image.new("RGBA", im.size, "white"), im).convert("RGB")
    t, b = CROP.get(n, (0, 1)); return im.crop((0, int(im.height*t), im.width, int(im.height*b)))
def trim(im):
    box = ImageChops.difference(im, Image.new("RGB", im.size, "white")).convert("L").point(lambda v: 255 if v > 40 else 0).getbbox()
    return im.crop((max(0, box[0]-12), max(0, box[1]-10), min(im.width, box[2]+12), min(im.height, box[3]+10)))
def bands(im, gap=40):
    g = im.convert("L").point(lambda v: 255 if v < 200 else 0); px = g.load(); rows = []
    for y in range(im.height):
        rows.append(any(px[x, y] for x in range(0, im.width, 2)))
    out, start, blank = [], None, 0
    for y, r in enumerate(rows):
        if r:
            if start is None: start = y
            blank = 0; end = y
        elif start is not None:
            blank += 1
            if blank > gap: out.append((start, end)); start = None
    if start is not None: out.append((start, end))
    return out
for n in range(1, 14):
    im = load(n)
    if n in (4, 5):
        for i, (a, b) in enumerate(bands(im, 60 if n == 4 else 90)):
            trim(im.crop((0, a, im.width, b + 1))).save(f"src/q{n}_{i+1}.png"); print(n, i+1, a, b)
    else:
        trim(im).save(f"src/q{n}.png")
