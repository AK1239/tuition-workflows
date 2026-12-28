"""Shared page styling + HTML renderer. Used by build.py."""
FOOTER = "© Akil Chem Tuitions | +255 783 845 395"

CSS = """
@page{size:A4;margin:15mm 14mm 18mm 14mm;@bottom-center{content:"© Akil Chem Tuitions | +255 783 845 395";font-family:'Gill Sans MT','Gill Sans',sans-serif;font-size:10pt;color:#222}}
*{box-sizing:border-box}
body{font-family:'Gill Sans MT','Gill Sans','Gill Sans Light',sans-serif;font-size:11pt;line-height:1.38;color:#111;margin:0}
h1{font-size:26pt;margin:0 0 3mm}
.cover{text-align:center;padding-top:34mm}
.cover h1{font-size:30pt}
.cover .kind{font-size:17pt;color:#1b2a6b;margin:2mm 0 12mm;font-weight:bold}
.toc{width:78%;margin:0 auto;border-collapse:collapse;font-size:12.5pt}
.toc td{padding:2.2mm 3mm;border-bottom:1px solid #ccd}
.toc td.n{width:9mm;font-weight:bold;color:#1b2a6b}
.toc td.c{text-align:right;color:#555;font-size:10.5pt}
.topic{break-before:page}
.topic h2{font-size:21pt;margin:0;color:#fff;background:#1b2a6b;padding:4mm 5mm 3mm;border-radius:2px}
.topic .sub{background:#e8eef7;padding:1.6mm 5mm;margin-bottom:5mm;color:#1b2a6b;font-size:11.5pt}
h3.sec{font-size:14pt;margin:6mm 0 3mm;border-bottom:2px solid #1b2a6b;padding-bottom:1mm;color:#1b2a6b;break-after:avoid}
.qh{display:flex;justify-content:space-between;align-items:baseline;margin:5mm 0 2mm;padding:1.4mm 3mm;background:#eef2f8;border-left:4px solid #1b2a6b;break-after:avoid}
.qn{font-weight:bold;font-size:12.5pt}
.src{font-size:9.5pt;color:#555}
.qb{break-inside:avoid}
.ppi{break-before:page}
.ppi.first{break-before:auto}
.ppi .ans{break-inside:auto}
.ppi .scene,.ppi .molrow,.ppi table{break-inside:avoid}
.ppi .scene svg{max-width:92%}
.ppi .ans{padding-top:1.5mm}
.qb{margin:0 0 2mm 0}
.qb p{margin:1mm 0}
img.qi{display:block;max-width:100%;margin:0 auto 1.5mm;break-inside:avoid}
.ans{break-inside:avoid;background:#eaf6ea;border-left:4px solid #2e8b3d;padding:2mm 3.5mm 2.5mm;margin:2mm 0 5mm;font-size:10.5pt;line-height:1.42}
.ans:before{content:"ANSWER";display:block;font-size:8pt;font-weight:bold;color:#2e8b3d;letter-spacing:.09em;margin-bottom:.5mm}
table.t{border-collapse:collapse;margin:2mm auto;font-size:10pt}
table.t td,table.t th{border:1px solid #556;padding:1mm 2.6mm;text-align:left;vertical-align:top}
table.t th{background:#dfe7f5}
table.mk td:nth-child(1){white-space:nowrap}
table.mk td:nth-child(2){white-space:nowrap;text-align:center;color:#1b2a6b;font-weight:bold}
ul{margin:1mm 0 1mm 5mm;padding-left:4mm}
.mol{display:inline-block;text-align:center;margin:1mm 3mm 1.5mm 3mm;vertical-align:top}
.mol svg{display:block;margin:0 auto}
.cap{font-family:'Bradley Hand','Noteworthy',cursive;font-weight:bold;color:#1b2a6b;font-size:12.5pt;margin-top:-1mm}
.molrow{text-align:center}
.scene{break-inside:avoid;text-align:center;margin:2mm 0;background:#fff;border:1px dashed #b9c4dd;padding:1mm}
.scene svg{max-width:100%;height:auto}
.hwl{font-family:'Bradley Hand','Noteworthy',cursive;font-weight:bold;color:#1b2a6b;font-size:13pt;text-align:center}
.sub3{margin-bottom:2mm}
sub{font-size:7.5pt}
.al{font-size:11.5pt;margin:.5mm 0 1.2mm;color:#14532d}
.st{margin:.6mm 0 1mm 4.5mm;padding-left:3mm}.st li{margin:.5mm 0}
.fin{background:#fff;border:1.5px solid #2e8b3d;border-radius:2mm;padding:.8mm 2.5mm;margin:1.2mm 0;font-weight:bold}
.own{font-size:8.5pt;color:#9a5b00;margin-top:1.2mm}
.ky{display:inline-block;margin-right:3mm}
"""


# Overrides applied on top of an existing single-document HTML (physics worksheets) so it gets the house look.
THEME = """
@page{size:A4;margin:15mm 14mm 18mm 14mm;@bottom-center{content:"© Akil Chem Tuitions | +255 783 845 395";font-family:'Gill Sans MT','Gill Sans',sans-serif;font-size:10pt;color:#222}}
body{font-family:'Gill Sans MT','Gill Sans','Gill Sans Light',sans-serif;line-height:1.38}
h1{color:#1b2a6b;font-size:24pt}
h2{color:#fff;background:#1b2a6b;border:0;padding:3.5mm 5mm 2.5mm;border-radius:2px;font-size:17pt}
h3{background:#eef2f8;border-left:4px solid #1b2a6b;color:#111}
.ans{border-left:4px solid #2e8b3d;margin-bottom:3mm}
.part{margin-top:3mm}
.tot{margin:-1mm 0 0;line-height:1;height:0;overflow:visible}
.al{font-size:11.5pt;margin:.5mm 0 1.2mm;color:#14532d}
.st{margin:.6mm 0 1mm 4.5mm;padding-left:3mm}.st li{margin:.5mm 0}
.fin{background:#fff;border:1.5px solid #2e8b3d;border-radius:2mm;padding:.8mm 2.5mm;margin:1.2mm 0;font-weight:bold}
.own{font-size:8.5pt;color:#9a5b00;margin-top:1.2mm}
.ky{display:inline-block;margin-right:3mm}
"""


def render(mods, title, with_answers, blurb="Complete question bank, organised by topic."):
    kind = "Questions and Answers" if with_answers else "Questions"
    out = [f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>{CSS}</style></head><body>"]
    out.append(f"<div class='cover'><h1>{title}</h1><div class='kind'>{kind}</div>"
               f"<div style='font-size:12pt;color:#444;margin-bottom:9mm'>{blurb}<br>In each topic: multiple choice first, then structured questions"
               + (" — every question is followed by its answer." if with_answers else ".") + "</div><table class='toc'>")
    for i, m in enumerate(mods, 1):
        nm = sum(1 for x in m.ITEMS if x['kind'] == 'mcq')
        ns = sum(1 for x in m.ITEMS if x['kind'] == 'struct')
        cnt = " · ".join(p for p in [f"{nm} {getattr(m, 'MCQ_UNIT', 'MCQ set')}{'s' if nm != 1 else ''}" if nm else "", f"{ns} structured" if ns else ""] if p)
        out.append(f"<tr><td class='n'>{i}</td><td>{m.TITLE}</td><td class='c'>{cnt}</td></tr>")
    out.append("</table></div>")
    for i, m in enumerate(mods, 1):
        out.append(f"<div class='topic'><h2>{i}. {m.TITLE}</h2><div class='sub'>{m.SUB}</div>")
        first_item = True
        for kind_, head in (("mcq", "Section A — Multiple choice questions"), ("struct", "Section B — Structured questions")):
            its = [x for x in m.ITEMS if x['kind'] == kind_]
            if not its:
                continue
            ppi = with_answers and getattr(m, 'PAGE_PER_ITEM', False)
            if not ppi:
                out.append(f"<h3 class='sec'>{head}</h3>")
            for n, x in enumerate(its, 1):
                lab = x['label'] if kind_ == 'mcq' else (x['label'][1:] if x['label'].startswith('!') else f"Question {n}")
                if kind_ == 'mcq':
                    lab = f"MCQ {x['label']}"
                pre = ""
                cls = "it"
                if ppi:
                    cls = "it ppi" + (" first" if first_item else "")
                    first_item = False
                    if n == 1:
                        pre = f"<h3 class='sec'>{head}</h3>"
                out.append(f"<div class='{cls}'>{pre}<div class='qh'><span class='qn'>{lab}</span><span class='src'>{x['src']}</span></div><div class='qb'>{x['q']}</div>")
                if with_answers:
                    out.append(x['a'])
                out.append("</div>")
        out.append("</div>")
    out.append("</body></html>")
    return "".join(out)


