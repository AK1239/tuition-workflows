
# ---------- annotated crops (pixel coordinates, S upscales the small photos) ----------
mcq_marks = [("cross", 262, 180, 14), ("text", 300, 172, "D", 26),
             ("tick", 262, 205, 14),
             ("cross", 262, 233, 14), ("text", 300, 225, "C", 26),
             ("tick", 262, 261, 14),
             ("tick", 262, 289, 14),
             ("tick", 262, 316, 14),
             ("cross", 262, 340, 14), ("text", 300, 332, "D", 26)]
a_mcq = annotate("p1.png", (60, 160, 420, 375), mcq_marks, "mcq", 2.0)
a_q3a = annotate("p1.png", (40, 420, 607, 600), [("tick", 560, 436, 24), ("tick", 330, 575, 24), ("tick", 300, 548, 24), ("tick", 360, 523, 24)], "q3a", 1.6)
a_q3c1 = annotate("p1.png", (40, 600, 607, 910), [("tick", 385, 865, 24), ("tick", 420, 690, 22)], "q3c1", 1.6)
a_q3c2 = annotate("p2.png", (30, 140, 540, 262), [("tick", 400, 170, 22), ("tick", 330, 225, 22)], "q3c2", 1.8)
a_hi1 = annotate("p2.png", (30, 285, 540, 450), [("tick", 140, 325, 20), ("tick", 480, 410, 22)], "hi1", 1.8)
a_hi2 = annotate("p2.png", (30, 465, 540, 500), [("cross", 140, 470, 20), ("text", 200, 468, "not attempted: 0.054 mol H2, 0.392 mol HI", 17)], "hi2", 1.8)
a_hi3 = annotate("p2.png", (30, 520, 540, 700), [("tick", 420, 660, 22)], "hi3", 1.8)

q_a1 = qcrop(1, "q_a1", 160, 610)
q_a2 = qcrop(1, "q_a2", 672, 800)
q_b1 = qcrop(2, "q_b1", 100, 440)
q_b2 = qcrop(2, "q_b2", 535, 900)
q_c1 = qcrop(3, "q_c1", 105, 300)
q_c2 = qcrop(3, "q_c2", 380, 565)
q_c3 = qcrop(3, "q_c3", 625, 890)
q_s1 = qcrop(4, "q_s1", 175, 690)
q_s2 = qcrop(5, "q_s2", 100, 880)
q_h1 = qcrop(6, "q_h1", 140, 940)
q_h2 = qcrop(7, "q_h2", 100, 380)
