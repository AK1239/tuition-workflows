
blocks = []
PB = "<div style='break-before:page'></div>"
blocks.append("<h3 class='sec'>Section A — Multiple choice</h3>")
blocks.append(qblock("MCQ 1", "Displacement at t = 20 s", "0 / 1", qimg(q5, "78%"), a_mcq5, [
    no("You chose <b>D (27 m)</b>. The area 0–16 s is +24 m, but from 16 s to 20 s the velocity is <u>negative</u>, so that area (½ × 4 × 1.5 = 3) is <b>subtracted</b>, not added."),
    ok("Correct answer: <b>B (21 m)</b>: 24 − 3 = 21 m. (Mark scheme 9702/13/MJ/25, Q5: B.)"),
    tp("Displacement is a signed quantity: area above the time axis is positive, area below is negative. Distance would add them."),
], imgw="82%"))
blocks.append(qblock("MCQ 2", "Time of fall in a vacuum tube", "0 / 1", qimg(q6, "78%"), a_mcq6, [
    no("You chose <b>B (2.5 m)</b>. You used s = ½(u + v)t with v = 9.81 m/s, but 9.81 is the <u>acceleration</u>, not the speed after 0.5 s."),
    ok("Correct answer: <b>A (1.2 m)</b>: s = ½gt² = ½ × 9.81 × 0.5² = 1.2 m. (Mark scheme 9702/13/MJ/25, Q6: A.)"),
    tp("From rest, use s = ½gt² directly. Only use ½(u + v)t if you have first found v = gt."),
], imgw="82%"))
blocks.append(PB); blocks.append(qblock("MCQ 3", "Ball released from a 12 m window", "0 / 1", qimg(q7, "78%"), a_mcq7, [
    no("You chose <b>D (2.4 s)</b>: the same slip. 9.81 was used as the final speed, but it is g."),
    ok("Correct answer: <b>C (1.6 s)</b>: t = √(2s/g) = √(2 × 12 / 9.81) = 1.56 s."),
    tp("<b>Note for Akil:</b> I could not find this question in the 9702 Paper 1 papers 2016–2025 that I checked, so this answer is my own working, not from a mark scheme."),
], imgw="82%"))

blocks.append("<h3 class='sec'>Section B — Structured questions</h3>")
blocks.append(qblock("Question 1", "Two objects released from a building · 9702/23/MJ/25 Q1 · (a) 1/1 · (b) 0/3", "1 / 8", qimg(q_q1ab, "88%"), a_q1a, [
    ok("<b>(a) Velocity:</b> “rate of change of displacement” ✓ (B1)."),
], imgw="85%"))
blocks.append("<div class='stu'><div class='lab'>(b) Calculate h — your answer</div><img src='" + M(a_q1b) + "' style='width:85%'></div>")
blocks.append("<div class='mk'><div class='lab'>MARKING</div>"
    + no("<b>(b) 0 / 3.</b> Setting up s = ut + ½at² for A with u = 0 is right, but 10 = 4.9t² gives t = √(10 / 4.9) = <b>1.4 s</b>, not √(10 − 4.9). The first C1 needs t = 1.4 s, so it is lost.")
    + no("You listed B’s u = 3.0 m/s but never used it. Object B needs its own equation (C1) with the same t: h = −(3.0 × 1.4) + ½ × 9.81 × 1.4² = <b>5.7 m</b> (A1). Your 18.2 m is more than the 10 m height A falls, which should have warned you.")
    + tp("Mark scheme: C1 t = √(2 × 10 / 9.81) = 1.4 s; C1 B: s = ut + ½at²; A1 h = 5.7 m. Alternative: h = −(3 × 1.4) + 10 = 5.7 m.") + "</div>")
blocks.append("<div class='fix'><div class='lab'>CORRECTION — (b)</div>A: 10 = ½ × 9.81 × t² → t = 1.4 s<br>B (up taken as negative displacement): h = −(3.0 × 1.4) + ½ × 9.81 × 1.4² = <b>5.7 m</b></div>")
blocks.append(PB + "<div class='lab'>Question 1 — part (c)</div>" + qimg(q_q1c, "88%"))
blocks.append("<div class='stu'><div class='lab'>(c)(i) your working</div><img src='" + M(a_q1c1) + "' style='width:78%'></div>")
blocks.append("<div class='stu'><div class='lab'>(c)(i) and (ii) your answers</div><img src='" + M(a_q1c2) + "' style='width:85%'></div>")
blocks.append("<div class='mk'><div class='lab'>MARKING</div>"
    + ok("You found the vertical component correctly: 6.0 cos 60° = <b>3.0 m/s</b>. That is exactly the key idea.")
    + no("<b>(c)(i) 0 / 2.</b> That 3.0 m/s is the <u>same</u> as B’s initial vertical velocity in (b), so the time to reach the ground is the <b>same</b> (B1), because the initial vertical component of velocity is the same (B1). You said “longer”.")
    + no("<b>(c)(ii) 0 / 2.</b> B starts with more total energy (the horizontal motion adds kinetic energy), the change in gravitational potential energy is the same, so the speed at the ground is <b>greater</b>. You said less, using mgh; the height is the same as in (b).")
    + tp("Mark scheme (9702/23/MJ/25): time the same; initial vertical velocity the same; initial energy greater; ΔGPE the same, so speed greater.")
    + "</div>")

blocks.append(PB); blocks.append(qblock("Question 2", "Aircraft and parcel · 9702/23/ON/24 Q1 (a), (b)(i)–(iv)", "3 / 7", qimg(q_ac_a, "86%"), a_ac1, [
    no("<b>(a) 0 / 1.</b> Acceleration is the rate of change of <b>velocity</b>, not of speed. (Speed is a scalar, acceleration is a vector.)"),
    no("<b>(b)(i) 0 / 1.</b> The parcel keeps the aircraft’s 42 m/s horizontal velocity, so the path is a <b>curve</b>: horizontal at release, then steeper (increasing negative gradient) towards the ground. A straight vertical line is wrong."),
], None))
blocks.append("<div class='fix'><div class='lab'>CORRECTION — (b)(i)</div>" + aircraft_path + "</div>")
blocks.append(PB + qimg(q_ac_b, "86%"))
blocks.append("<div class='stu'><div class='lab'>(b)(ii)–(iv) your answers</div><img src='" + M(a_ac2) + "' style='width:85%'></div>")
blocks.append("<div class='mk'><div class='lab'>MARKING</div>"
    + ok("<b>(b)(ii) 2 / 2.</b> 63 = ½ × 9.81 × t² gives t = 3.6 s (3.585 s ✓)."))
blocks.append("<div class='mk' style='margin-top:0'>"
    + ok("<b>(b)(iii) 1 / 1.</b> You worked out the vertical component, v = √(2 × 9.81 × 63) = 35 m/s, but labelled it (iv). I have credited it here, as the working is clearly for (iii).")
    + no("<b>(b)(iv) 0 / 2.</b> The speed is the <u>resultant</u> of the vertical (35 m/s) and horizontal (42 m/s) components: speed² = 35² + 42° → <b>55 m/s</b> (C1, A1). 35 m/s alone ignores the horizontal motion.".replace("42°","42²"))
    + tp("Mark scheme (9702/23/ON/24): (a) rate of change of velocity; (i) curved path; (ii) 3.6 s; (iii) 35 m/s; (iv) 55 m/s.") + "</div>")

blocks.append(PB); blocks.append(qblock("Question 3", "Skydiver · 9702/22/MJ/24 Q2(a)(ii)", "0 / 2", qimg(q_sky, "80%"), a_sky, [
    no("You used two points, (25, 9) and (30, 25), which do not match the graph, and there is no tangent drawn. The acceleration at t = 9.0 s is the <b>gradient of the tangent</b> at that point (C1 tangent drawn, A1 gradient)."),
    ok("Mark scheme: a = gradient of tangent = Δv / Δt, e.g. (44 − 26) / (18 − 0) → accepted range <b>0.9 to 1.1 m/s²</b>."),
    tp("Draw a ruler line touching the curve at exactly t = 9.0 s, extend it across several grid squares, then read two points far apart on that line."),
], "<div class='lab'>CORRECTION — tangent at t = 9.0 s</div><img src='" + M(sky_fix) + "' style='width:75%;display:block;margin:auto'>", imgw="85%"))

blocks.append(PB); blocks.append(qblock("Question 4", "Car momentum graph · 9702/21/ON/24 Q2(b)(iv)", "0 / 2", qimg(q_car, "82%"), a_car, [
    ok("You took the area of two triangles under the graph (½ × 4 × 7.2 and ½ × 8 × 7.2), which is the right idea."),
    no("But the graph is <b>momentum</b> p against t, so its area is not distance. Convert to speed first: v = p / m, with the maximum p = 7.2 × 10⁴ N s, so v = 7.2 × 10⁴ / 1800 = 40 m/s. Then distance = area under the <u>velocity–time</u> graph = ½ × 40 × (8 + 4) = <b>240 m</b> (C1, A1)."),
    tp("Always check the axis label and units before you take an area: 43.2 m for a car in 12 s (3.6 m/s) is clearly too small to be the answer. The mark scheme also allows ½ × 72 000 × (8 + 4) / 1800 = 240 m."),
], imgw="85%"))

blocks.append(PB); blocks.append(qblock("Question 5", "Rock on a planet · 9702/21/MJ/22 Q1(b)(i)", "2 / 3", qimg(q_rock, "82%"), a_rock, [
    ok("<b>Area under the v–t graph</b> used for displacement (C1) and v = 2.4 m/s read at t = 4.0 s (C1)."),
    ok("½ × 2.5 × 4.0 = 5.0 m is the rise ✓."),
    no("½ × 1.5 × 2.4 = <b>1.8 m</b> (you wrote 3.33), and since the velocity is negative after 2.5 s the rock is <u>falling</u>, so this area is <b>subtracted</b>: 5.0 − 1.8 = <b>3.2 m</b> (A1). You added the two areas (8.33 m)."),
    tp("Mark scheme: C1 area under graph; C1 v = (−)2.4 at t = 4.0 s; A1 height = ½ × 2.5 × 4.0 − ½ × 1.5 × 2.4 = 3.2 m. Same rule as MCQ 1: area below the axis counts negative."),
    tp("Part (a) “Define velocity” was not answered; see the last section."),
], imgw="85%"))

blocks.append(qblock("Question 6", "Ball thrown from a wall · 9702/22/MJ/22 Q3(a), (b)", "4 / 4", qimg(q_man, "80%"), a_man, [
    ok("<b>(a) 2 / 2.</b> v² = u² + 2as gives s = 5.6² / (2 × 9.81) = 1.6 m, and 3.1 + 1.6 = <b>4.7 m</b> ✓ (C1, A1)."),
    ok("<b>(b) 2 / 2.</b> From the top, 4.7 = ½ × 9.81 × t², so t = <b>0.98 s</b> ✓ (C1, A1)."),
    tp("Well done: correct equation chosen, correct substitution, and a clean answer."),
], imgw="85%"))

blocks.append(PB); blocks.append(qblock("Question 7", "Toy train · 9702/22/ON/20 Q1(b)", "0 / 3", qimg(q_train, "80%"), a_tr1, [
    no("<b>(i) 0 / 1.</b> Between 0 and 1.0 s the d–t graph gets <u>less steep</u>, so the gradient (speed) is falling: the train <b>decelerates</b> (speed decreases). “Increasing speed” is the opposite."),
], None))
blocks.append("<div class='stu'><div class='lab'>(ii) your answer</div><img src='" + M(a_tr2) + "' style='width:85%'></div>")
blocks.append("<div class='mk'><div class='lab'>MARKING</div>"
    + no("<b>(ii) 0 / 2.</b> You used v = d / t = 0.31 / 2 = 0.155 m/s. That is the <u>average</u> speed over the first 2 s, not the speed <u>at</u> t = 2.0 s. On a distance–time graph, speed at an instant = <b>gradient</b> (C1): e.g. (0.56 − 0.20) / 1.5 = <b>0.24 m/s</b> (A1).")
    + tp("Mark scheme (9702/22/ON/20): (i) decelerates / speed decreases; (ii) gradient, 0.24 m/s.") + "</div>")

# ---------- not attempted ----------
blocks.append(PB + "<h3 class='sec'>Section C — Not attempted: model answers (mark-scheme verified)</h3>")
blocks.append("<div class='mk'><div class='lab'>NOT IN THE SUBMISSION — NOT COUNTED IN THE SCORE</div>"
    + "<b>These parts were left blank. Try them, then compare with the mark scheme answers below.</b></div>")
blocks.append("<div class='qh'><span class='qn'>Ball over a wall</span><span class='src'>9702/21/MJ/24 Q2(a), (b)(i), (b)(iii) · 6 marks</span><span class='score'>—</span></div>"
    + qimg(q_wall1, "86%") + qimg(q_wall2, "86%")
    + "<div class='fix'><div class='lab'>MARK SCHEME ANSWER</div>"
      "<b>(a)</b> change in displacement / time (B1)<br>"
      "<b>(i)</b> horizontal velocity = 22 cos 40° (C1); time = 36 / (22 cos 40°) = <b>2.1 s</b> (A1)<br>"
      "<b>(iii)</b> u (vertical) = 22 sin 40° = 14 m/s; s = ut + ½at² = (14 × 2.1) + (½ × −9.81 × 2.1²) = 7.8 m (C1, C1); "
      "height of wall = 7.8 + 1.2 = <b>9.0 m</b> (A1)</div>")
blocks.append(PB + "<div class='qh'><span class='qn'>Block in flight</span><span class='src'>9702/22/MJ/23 Q2(c)(iii), (iv) · 2 marks</span><span class='score'>—</span></div>"
    + qimg(q_block, "80%")
    + "<div class='fix'><div class='lab'>MARK SCHEME ANSWER</div>"
      "<b>(iii)</b> no variation: the acceleration is always vertically downwards (B1)<br>"
      "<b>(iv)</b> horizontal straight line at a non-zero value of velocity (B1)" + block_graph + "</div>")
blocks.append("<div class='qh'><span class='qn'>Rock — part (a)</span><span class='src'>9702/21/MJ/22 Q1(a) · 1 mark</span><span class='score'>—</span></div>"
    "<div class='fix'><div class='lab'>MARK SCHEME ANSWER</div>Velocity = change in displacement / time (taken) (B1)</div>")
blocks.append(PB + "<div class='qh'><span class='qn'>Parcel from a remote-controlled aircraft</span><span class='src'>9702/21/MJ/20 Q2(b) · 4 marks</span><span class='score'>—</span></div>"
    + qimg(q_parcel, "80%")
    + "<div class='fix'><div class='lab'>MARK SCHEME ANSWER</div>"
      "<b>(i)</b> arrow drawn vertically downwards from X (B1)" + parcel_arrow +
      "<b>(ii)</b> s = ut + ½at² (C1); h = ½ × 9.81 × 0.81² = <b>3.2 m</b> (A1)<br>"
      "<b>(iii)</b> d = 5.4 × 0.81 = <b>4.4 m</b> (A1)</div>")
blocks.append(PB + "<div class='qh'><span class='qn'>Ball kicked at 60°</span><span class='src'>9702/22/MJ/20 Q2(b)(i), (ii) · 4 marks</span><span class='score'>—</span></div>"
    + qimg(q_kick, "80%")
    + "<div class='fix'><div class='lab'>MARK SCHEME ANSWER</div>"
      "<b>(i)</b> u = 15 sin 60° (= 13 m/s) (C1); t = 15 sin 60° / 9.81 (C1) = <b>1.3 s</b> (A1)<br>"
      "<b>(ii)</b> the force in the horizontal direction is zero (B1), so no horizontal acceleration</div>")

rows = [("MCQ 1–3", "Displacement from v–t graph; free fall (×2)", "0 / 3"),
        ("Q1", "Two objects released from a building", "1 / 8"),
        ("Q2", "Aircraft and parcel", "3 / 7"),
        ("Q3", "Skydiver: acceleration at t = 9.0 s", "0 / 2"),
        ("Q4", "Car: distance from a momentum graph", "0 / 2"),
        ("Q5", "Rock on a planet: height at t = 4.0 s", "2 / 3"),
        ("Q6", "Ball thrown from a wall", "4 / 4"),
        ("Q7", "Toy train: d–t graph", "0 / 3")]
summary = ("<div class='cover'><h1>Marked Submission</h1><div class='kind'>Kinematics Worksheet</div>"
           "<div class='big'>10 / 32 &nbsp; <span>(31%)</span></div>"
           "<table class='toc'>" + "".join(f"<tr><td class='n'>{a}</td><td>{b_}</td><td class='c'>{c}</td></tr>" for a, b_, c in rows) + "</table>"
           "<div class='sumtxt'><p><b>Strong:</b> projectile-free vertical motion with a clear method (Q6 full marks), the velocity definition, the vertical component of a velocity (6.0 cos 60° = 3.0 m/s) and the fall time for the parcel.</p>"
           "<p><b>To work on:</b> (1) <b>read graphs correctly:</b> area under a v–t graph is displacement (subtract area below the axis), gradient of a d–t graph is speed, and convert a momentum graph to velocity before you take an area; "
           "(2) <b>horizontal and vertical motion are independent:</b> time depends only on the vertical motion, and speed at the ground combines both components; "
           "(3) <b>definitions:</b> acceleration is rate of change of <u>velocity</u>; "
           "(4) in free fall from rest, use s = ½gt²; 9.81 is the acceleration, never the speed.</p>"
           "<p><b>Not attempted (17 marks, not counted):</b> ball over a wall, the block in flight, the parcel from the remote-controlled aircraft, the ball kicked at 60°, and “define velocity” for the rock. Model answers are at the end.</p>"
           "<p style='font-size:9.5pt;color:#555'>All answers checked against the Cambridge mark schemes: 9702/23/MJ/25, 9702/23/ON/24, 9702/21/ON/24, 9702/22/MJ/24, 9702/21/MJ/24, 9702/22/MJ/23, 9702/21/MJ/22, 9702/22/MJ/22, 9702/21/MJ/20, 9702/22/MJ/20, 9702/22/ON/20 and 9702/13/MJ/25 (MCQ). "
           "<b>Own answer, no mark scheme found:</b> MCQ 3 (12 m window). Q2(b)(iii) is credited although it was written under (iv); change it if you prefer.</p></div></div>")

EXTRA = """
.toc td.n{width:24mm;white-space:nowrap}
.cover .big{font-size:34pt;font-weight:bold;color:#c62828;margin:0 0 8mm;font-family:'Bradley Hand','Noteworthy',cursive}
.cover .big span{font-size:20pt}
.sumtxt{width:80%;margin:8mm auto 0;text-align:left;font-size:11.5pt}
.score{font-family:'Bradley Hand','Noteworthy',cursive;font-weight:bold;color:#c62828;font-size:17pt}
.qh{gap:6mm}.qh .src{flex:1;text-align:right;font-size:9.5pt}
.qb{margin:1mm 0 2mm}
.qi{display:block;margin:1mm auto}
.stu{break-inside:avoid;margin:2mm 0;border:1px solid #bbb;border-radius:2mm;padding:1.5mm;background:#fafafa;text-align:center}
.stu img{display:block;margin:0 auto;border-radius:1mm}
.lab{font-size:8pt;font-weight:bold;letter-spacing:.09em;color:#555;text-align:left;margin-bottom:1mm}
.mk{break-inside:avoid;margin:2mm 0 3mm;padding:1.5mm 3mm;border-left:4px solid #6b7280;background:#f3f4f6;font-size:10.5pt}
.mk .lab{color:#555}
.ok,.no,.tp{margin:.8mm 0;padding-left:6mm;text-indent:-6mm}
.ok span{color:#2e8b3d;font-weight:bold}.no span{color:#c62828;font-weight:bold}.tp span{color:#1b2a6b;font-weight:bold}
.fix{break-inside:avoid;background:#eaf6ea;border-left:4px solid #2e8b3d;padding:2mm 3.5mm 2.5mm;margin:2mm 0 5mm;font-size:10.5pt}
.fix .lab{color:#2e8b3d}
"""
doc = ("<!DOCTYPE html><html><head><meta charset='utf-8'><style>" + CSS + EXTRA + "</style></head><body>" + summary
       + "<div class='topic'><h2>Kinematics Worksheet — marked</h2><div class='sub'>Question, your answer (ticked), marking comments, and the correction where needed</div>"
       + "".join(blocks) + "</div></body></html>")
html = os.path.join(HERE, "_build.html")
pdf = os.path.join(HERE, "_build.pdf")
open(html, "w").write(doc)
B.to_pdf(html, pdf)
okk, msgs, pages = B.check(pdf, None)
print("pages", pages, okk)
for m in msgs:
    print(" -", m)
outdir = os.path.join(ROOT, "output", "Physics", "Kinematics")
os.makedirs(outdir, exist_ok=True)
final = os.path.join(outdir, "Kinematics Worksheet - Marked.pdf")
os.makedirs(os.path.dirname(final), exist_ok=True)
shutil.copy(pdf, final)
print(final)
