"""dx/ALKENES images -> src/qN.png: trim scan bars / leftover lines, remove pale watermarks, trim white."""
from PIL import Image, ImageChops

# image number: (top, bottom) fractions to keep
CROP = {3: (0.11, 0.945), 6: (0.03, 0.96), 7: (0.05, 1), 12: (0.0, 1), 11: (0.05, 1), 9: (0.01, 1), 13: (0.02, 1)}
WATERMARK = {4, 5}

for n in range(1, 14):
    im = Image.open(f"dx/ALKENES/media/image{n}.png").convert("RGBA")
    bg = Image.new("RGBA", im.size, "white")
    im = Image.alpha_composite(bg, im).convert("RGB")
    w, h = im.size
    t, b = CROP.get(n, (0, 1))
    im = im.crop((0, int(h * t), w, int(h * b)))
    if n in WATERMARK:
        px = im.load()
        for y in range(im.height):
            for x in range(im.width):
                r, g, bl = px[x, y]
                if (r + g + bl) / 3 > 193 or (bl - r > 30 and r > 90):
                    px[x, y] = (255, 255, 255)
    box = ImageChops.difference(im, Image.new("RGB", im.size, "white")).convert("L").point(lambda v: 255 if v > 18 else 0).getbbox()
    im.crop((max(0, box[0] - 12), max(0, box[1] - 10), min(im.width, box[2] + 12), min(im.height, box[3] + 10))).save(f"src/q{n}.png")

im = Image.open("src/q9.png")
cut = int(im.height * 0.555)
im.crop((0, 0, im.width, cut)).save("src/q9a.png")
im.crop((0, cut, im.width, im.height)).save("src/q9b.png")
