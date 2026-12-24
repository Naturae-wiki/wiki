"""Grade and stage as two separate questions, and an invented example of stage migration.\n\nUsed by content/pathology/neoplasia/tumour-grading-and-staging.md.

Writes a small hand-built SVG next to this script.
Run: python figures/pathology/neoplasia/tumour-grading-and-staging.py
"""
from math import atan2, cos, sin
from pathlib import Path

W, H = 690, 512
INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" stroke-linejoin="round">']


def text(x, y, s, anchor="start", c=INK, extra=""):
    a = "" if anchor == "start" else f' text-anchor="{anchor}"'
    f = "" if c == INK else f' fill="{c}"'
    o.append(f'<text x="{x}" y="{y}"{a}{f}{extra}>{s}</text>')


def title(x, y, s, anchor="middle", c=INK):
    text(x, y, s, anchor, c, ' font-weight="bold" font-size="13"')


def path(d, c=INK, w=1.5, fill="none", extra=""):
    o.append(f'<path d="{d}" fill="{fill}" stroke="{c}" stroke-width="{w}"{extra}/>')


def arrow(x1, y1, x2, y2, c=INK, w=1.8, h=8, extra=""):
    a = atan2(y2 - y1, x2 - x1)
    p = [(round(x2 - h * cos(a + s)), round(y2 - h * sin(a + s))) for s in (-0.45, 0.45)]
    path(f"M{x1} {y1}L{x2} {y2}", c, w, "none", extra)
    path(f"M{x2} {y2}L{p[0][0]} {p[0][1]}L{p[1][0]} {p[1][1]}Z", c, 1, c)


def box(x, y, w, h, lines, c=INK, fill="white", dash=False):
    """Rounded box with centred lines of text."""
    d = ' stroke-dasharray="5 3"' if dash else ""
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{fill}" stroke="{c}" stroke-width="1.6"{d}/>')
    y0 = y + h // 2 + 4 - 15 * (len(lines) - 1) // 2
    for i, s in enumerate(lines):
        text(x + w // 2, y0 + 15 * i, s, "middle")


from random import Random

rng = Random(4)


def disc(x, y, r):
    return f"M{x - r} {y}a{r} {r} 0 1 0 {2 * r} 0a{r} {r} 0 1 0 -{2 * r} 0"


def ring(cx, cy, rad, n, r, jit):
    """Nuclei of a gland: n nuclei round a lumen."""
    s = ""
    for i in range(n):
        q = rad + rng.randint(-jit, jit)
        a = 6.283 * i / n
        s += disc(round(cx + q * cos(a)), round(cy + q * sin(a)), r + (rng.randint(0, jit) + 1) // 2)
    return s


# top: grade
title(345, 16, "GRADE: how far the cells differ from normal")
for x, s in ((10, "low grade"), (238, "intermediate"), (466, "high grade")):
    path(f"M{x} 26h214v118h-214z", INK, 1)
    text(x + 107, 160, s, "middle")
path("".join(disc(x, y, 24) + disc(x, y, 11) for x, y in ((45, 57), (117, 56), (189, 57), (81, 112), (153, 112))), GREEN, 1.3)
path("".join(ring(x, y, 17, 10, 3, 0) for x, y in ((45, 57), (117, 56), (189, 57), (81, 112), (153, 112))), GREEN, 1, GREEN)
path("M250 62q8-34 44-28q40-2 38 28q2 30-42 28q-44 2-40-28zM276 62h18M352 60q10-28 46-22q44 0 40 34q-2 24-42 20q-50 0-44-32zM390 58l14 8M280 116q10-20 58-16q72-6 76 18q0 18-66 16q-70 4-68-18zM320 118h16M366 116h12", OCHRE, 1.3)
path(ring(291, 62, 23, 13, 4, 2) + ring(396, 64, 25, 13, 4, 2) + "".join(disc(296 + 14 * i, 110 + 12 * (i % 2), 4 + i % 2) for i in range(8)), OCHRE, 1, OCHRE)
path("".join(disc(484 + 23 * i + rng.randint(-4, 4), 42 + 22 * j + rng.randint(-4, 4), rng.randint(4, 9)) for i in range(8) for j in range(5) if (i + j) % 7), RED, 1, RED)

# middle: stage
title(345, 186, "STAGE: how far the tumour has spread")
for y, s in ((214, "lining"), (238, "submucosa"), (268, "muscle"), (298, "outer layer")):
    path(f"M80 {y - 12}H362", INK, 1)
    text(74, y + 4, s, "end", INK, ' font-size="11"')
path("M80 312H362", INK, 1.6)
for x, d, s in ((108, 238, "T1"), (178, 270, "T2"), (248, 303, "T3"), (322, 326, "T4")):
    path(f"M{x - 18} 202Q{x} 192 {x + 18} 202Q{x + 20} {d - 4} {x} {d}Q{x - 20} {d - 4} {x - 18} 202Z", RED, 1.2, "#e9cfc8")
    text(x, 222, s, "middle", RED, ' font-weight="bold"')
text(220, 346, "T: size or depth of the primary", "middle")
path("M362 262H396M420 262Q436 262 446 240M420 262Q436 264 446 286M410 262", BLUE, 1.6)
for x, y, hit in ((408, 262, 1), (454, 230, 1), (454, 296, 0)):
    path(disc(x, y, 13), BLUE, 1.6, "white")
    if hit:
        path(disc(x, y, 6), RED, 1, RED)
text(434, 346, "N: regional nodes", "middle")
path("M540 236q50-34 128-16q14 30-22 50q-50 30-98 22q-26-26-8-56z", OCHRE, 1.8, "#f4ead8")
path(disc(576, 250, 8) + disc(616, 242, 5) + disc(598, 274, 6), RED, 1, RED)
path("M474 262H526", RED, 1.8, "none", ' stroke-dasharray="5 4"')
text(602, 346, "M: distant organ", "middle")

# bottom: stage migration, computed
P_LOC, P_HID, P_MET = 0.8, 0.4, 0.1
LOC, HID, MET = 50, 10, 40
before = (100 * (LOC * P_LOC + HID * P_HID) / (LOC + HID), 100 * P_MET)
after = (100 * P_LOC, 100 * (HID * P_HID + MET * P_MET) / (HID + MET))
total = LOC * P_LOC + HID * P_HID + MET * P_MET
title(345, 378, "A better scan moves 10 people: five-year survival by group (invented)")
rows = (("called localised", before[0], after[0]), ("called metastatic", before[1], after[1]), ("all 100 people", total, total))
for i, (s, b, a) in enumerate(rows):
    y = 392 + 40 * i
    text(190, y + 20, s, "end")
    path(f"M200 {y}h{round(4 * b)}v14h-{round(4 * b)}z", BLUE, 1.3, "white")
    path(f"M200 {y + 16}h{round(4 * a)}v14h-{round(4 * a)}z", BLUE, 1.3, BLUE)
    text(206 + round(4 * b), y + 12, f"before: {b:.0f} %")
    text(206 + round(4 * a), y + 28, f"after: {a:.0f} %")

o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
