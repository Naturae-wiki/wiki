"""From binding to phagolysosome, with the step at which some microbes interrupt the process.

Used by content/immunology/innate-immunity/phagocytosis.md. pH values from Rosales and Uribe-Querol 2017.
Run: python figures/immunology/innate-immunity/phagosome-maturation.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
MID = 'text-anchor="middle"'
BOLD = ' font-weight="bold"'


def start(w, h):
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
         f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
    for k, c in (("i", INK), ("r", RED), ("b", BLUE)):
        s.append(f'<marker id="{k}" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="6" markerHeight="6" '
                 f'orient="auto"><path d="M0 0L8 4L0 8z" fill="{c}"/></marker>')
    return s


def text(x, y, s, a="", c=INK):
    o.append(f'<text x="{x}" y="{y}" fill="{c}" {a}>{s}</text>')


def path(d, c=INK, w=1.5, f="none", a=""):
    o.append(f'<path d="{d}" fill="{f}" stroke="{c}" stroke-width="{w}" {a}/>')


def circle(x, y, r, c=INK, f="none", a=""):
    o.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" stroke="{c}" stroke-width="1.5" {a}/>')


def rect(x, y, w, h, c=INK, f="none", a=""):
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{f}" stroke="{c}" {a}/>')


def save():
    o.append("</svg>")
    Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")


def microbe(x, y, r=17):
    circle(x, y, r, OCHRE, OCHRE, 'fill-opacity=".45"')


o = start(690, 400)
# cell interior and its membrane, with the cup of stage 2
M = "M6 118H166Q170 92 176 116A27 27 0 1 0 224 116Q230 92 234 118H684"
o.append(f'<path d="{M}V262H6Z" fill="{BLUE}" fill-opacity=".1"/>')
path(M, BLUE, 3)
X = (72, 200, 324, 466, 614)
for i, (x, s) in enumerate(zip(X, ("Binding", "Engulfment", "Early phagosome", "Late phagosome", "Phagolysosome"))):
    text(x, 20, f"{i + 1} {s}", MID + BOLD)
text(26, 252, "inside the phagocyte", 'font-style="italic"', BLUE)
# 1 binding: opsonins (Y) held by receptors (cups)
microbe(72, 76)
for x in (56, 72, 88):
    y = 92 if x != 72 else 94
    path(f"M{x - 4} {y}L{x} {y + 5}L{x + 4} {y}M{x} {y + 5}V108", RED, 2)
    path(f"M{x - 5} 106Q{x} 114 {x + 5} 106M{x} 110V118", BLUE, 2)
text(72, 38, "opsonin (red) held", MID)
text(72, 52, "by a receptor (blue)", MID)
# 2 cup
microbe(200, 129)
text(200, 38, "actin pushes the", MID)
text(200, 52, "membrane round", MID)
text(200, 184, "closes in minutes", MID)
# 3 to 5
for x, r in ((324, 26), (466, 26), (614, 34)):
    circle(x, 170, r, BLUE, "white")
microbe(324, 170)
microbe(466, 170)
for dx, dy in ((-14, -10), (8, -14), (-4, 6), (14, 6), (-18, 10), (4, 20)):
    path(f"M{614 + dx - 4} {170 + dy}q4 -7 8 0", OCHRE, 3)
for x, y in ((526, 148), (534, 170), (526, 192)):
    circle(x, y, 8, GREEN, GREEN, 'fill-opacity=".5"')
path("M546 170H577", GREEN, 2, "none", 'marker-end="url(#i)"')
text(526, 218, "lysosomes", MID, GREEN)
for a, b in ((234, 294), (354, 436)):
    path(f"M{a} 170H{b}", INK, 1.8, "none", 'marker-end="url(#i)"')
for x, s in ((324, "pH 6.1 to 6.5"), (466, "pH 5.5 to 6.0"), (614, "pH down to 4.5")):
    text(x, 138 if x < 500 else 130, s, MID + BOLD, RED)
text(614, 230, "enzymes, oxidants", MID)
text(614, 245, "microbe digested", MID)
# lower row
path("M6 278H684", INK, 0.7, "none", 'stroke-dasharray="3 3"')
text(345, 296, "Where some microbes interrupt it", MID + BOLD)
for x, w, l in ((8, 158, ("Bacterial capsule", "step 1: hinders", "recognition")),
                (176, 158, ("S. aureus", "step 1: protein A holds", "IgG by the wrong end")),
                (344, 158, ("M. tuberculosis", "steps 3 to 5: hinders", "maturation, stays inside")),
                (512, 172, ("Listeria monocytogenes", "before step 5: opens the", "phagosome and escapes"))):
    rect(x, 308, w, 72, RED, "none", 'rx="6"')
    for k, s in enumerate(l):
        text(x + w // 2, 330 + 18 * k, s, MID + (BOLD + (' font-style="italic"' if x > 8 else "") if k == 0 else ""))
save()
