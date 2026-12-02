
# ---------- annotated scan crops ----------
a_q1a = annotate("s-1.png", (50, 50, 780, 210), [("tick", 700, 190)], "q1a", 0.9)
a_q1b = annotate("s-1.png", (50, 215, 780, 760), [("cross", 330, 612, 22), ("text", 370, 590, "t = √(10 / 4.9) = 1.43 s", 18),
                                                   ("cross", 345, 728, 22), ("text", 385, 700, "h = 5.7 m", 20),
                                                   ("text", 300, 295, "B: u = 3.0 m/s upward, never used", 16)], "q1b", 0.9)
a_q1c1 = annotate("s-1.png", (50, 770, 780, 1100), [("tick", 330, 845, 22), ("cross", 590, 1062, 22),
                                                     ("text", 420, 1085, "= same time (see (c)(i))", 16)], "q1c1", 0.9)
a_q1c2 = annotate("s-2.png", (30, 40, 780, 215), [("cross", 650, 72, 22), ("text", 440, 105, "SAME time", 18),
                                                   ("cross", 600, 158, 22), ("text", 580, 195, "GREATER speed", 18)], "q1c2", 0.9)
a_mcq5 = annotate("s-2.png", (30, 205, 780, 400), [("cross", 360, 362, 22), ("text", 440, 335, "24 − 3 = 21 m, so B", 18)], "mcq5", 0.9)
a_mcq6 = annotate("s-2.png", (30, 410, 780, 630), [("cross", 215, 590, 22), ("text", 320, 535, "s = ½gt² = 1.2 m, so A", 18)], "mcq6", 0.9)
a_mcq7 = annotate("s-2.png", (30, 640, 780, 890), [("cross", 215, 855, 22), ("text", 400, 765, "t = √(2h/g) = 1.6 s, so C", 18)], "mcq7", 0.9)
a_ac1 = annotate("s-3.png", (30, 55, 780, 410), [("cross", 700, 85, 22), ("text", 330, 130, "rate of change of VELOCITY", 17),
                                                   ("cross", 300, 235, 22), ("text", 340, 240, "curved (parabolic) path", 17)], "ac1", 0.9)
a_ac2 = annotate("s-3.png", (30, 410, 780, 1090), [("tick", 400, 612), ("text", 150, 700, "(iii) left blank", 16),
                                                   ("cross", 430, 968, 22), ("text", 120, 1010, "35 m/s answers (iii): credited", 17),
                                                   ("text", 120, 1045, "(iv) needs √(35² + 42²) = 55 m/s", 17)], "ac2", 0.9)
a_sky = annotate("s-4.png", (30, 55, 780, 270), [("cross", 440, 180, 22), ("text", 260, 215, "tangent at t = 9 s gives 0.9 to 1.1 m/s²", 16)], "sky", 0.9)
a_car = annotate("s-4.png", (30, 240, 780, 585), [("cross", 330, 520, 22), ("text", 70, 555, "240 m: area under v–t graph, v = p / m", 16)], "car", 0.9)
a_rock = annotate("s-4.png", (30, 585, 780, 830), [("cross", 470, 603, 22), ("tick", 340, 690, 22), ("cross", 320, 757, 22),
                                                    ("text", 120, 800, "5.0 − 1.8 = 3.2 m", 17)], "rock", 0.9)
a_tr1 = annotate("s-4.png", (30, 825, 780, 905), [("cross", 420, 845, 22), ("text", 470, 850, "decelerates", 17)], "tr1", 0.9)
a_tr2 = annotate("s-4.png", (30, 905, 780, 1005), [("cross", 440, 925, 22), ("text", 400, 955, "gradient = 0.24 m/s", 16)], "tr2", 0.9)
a_man = annotate("s-5.png", (30, 55, 780, 520), [("tick", 455, 196), ("tick", 385, 268), ("tick", 555, 500)], "man", 0.9)

# ---------- question crops ----------
q_q1ab = qcrop(1, "q_q1ab")
q_q1c = qcrop(2, "q_q1c", 100, 670)
q5 = qcrop(3, "q_mcq5", 115, 420)
q6 = qcrop(3, "q_mcq6", 432, 560)
q7 = qcrop(3, "q_mcq7", 590, 700)
q_ac_a = qcrop(4, "q_ac_a")
q_ac_b = qcrop(5, "q_ac_b")
q_wall1 = qcrop(6, "q_wall1")
q_wall2 = qcrop(7, "q_wall2", 100, 450)
q_sky = qcrop(8, "q_sky", 100, 760)
q_car = qcrop(9, "q_car", 100, 740)
q_block = qcrop(10, "q_block", 100, 820)
q_rock = qcrop(11, "q_rock", 100, 900)
q_man = qcrop(12, "q_man", 100, 940)
q_parcel = qcrop(13, "q_parcel", 100, 900)
q_kick = qcrop(14, "q_kick", 100, 730)
q_train = qcrop(15, "q_train", 100, 740)

# skydiver correction: tangent drawn on the printed graph (calibrated on the 250-dpi render)
def tangent_fix():
    im = Image.open(os.path.join(HERE, "q", "hi-08.png")).convert("RGB")
    k = im.width / 850.0
    x0, x30 = 246 * k, 643 * k
    y0, y45 = 462 * k, 165 * k
    X = lambda t: x0 + (x30 - x0) * t / 30.0
    Y = lambda v: y0 - (y0 - y45) * v / 45.0
    d = ImageDraw.Draw(im)
    d.line([(X(0), Y(26)), (X(18), Y(44))], fill=RED, width=5)
    d.line([(X(9), Y(35) - 22), (X(9), Y(35) + 22)], fill=INK, width=3)
    fo = ImageFont.truetype(FONT, 46)
    d.text((X(10.5), Y(27)), "tangent at t = 9.0 s", fill=RED, font=fo)
    d.text((X(10.5), Y(23)), "gradient = (44 − 26) / (18 − 0) = 1.0 m/s²", fill=RED, font=fo)
    im = im.crop((int(130 * k), int(150 * k), int(700 * k), int(520 * k)))
    out = os.path.join(HERE, "marked", "sky_fix.png")
    im.save(out)
    return out
sky_fix = tangent_fix()
