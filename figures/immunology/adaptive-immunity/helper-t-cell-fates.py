"""Helper T cell subsets and why the choice is stable.

Top: cytokines that steer a naive CD4 cell, master factor, products, main targets.
Bottom: toy model of two factors that repress each other (invented parameters).
Used by content/immunology/adaptive-immunity/helper-t-cell-subsets.md.

Writes a small hand-built SVG next to this script.
Run: python figures/immunology/adaptive-immunity/helper-t-cell-fates.py
"""
from math import atan2, cos, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
LRED, LBLUE, LOCHRE, LGREEN = "#f2dcd7", "#d3e0ea", "#eadfc8", "#dfe8d3"
W, H = 680, 474
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" stroke-linejoin="round">']


def text(x, y, s, anchor="start", c=INK, extra=""):
    a = "" if anchor == "start" else f' text-anchor="{anchor}"'
    f = "" if c == INK else f' fill="{c}"'
    o.append(f'<text x="{x}" y="{y}"{a}{f}{extra}>{s}</text>')


def title(x, y, s, anchor="start"):
    text(x, y, s, anchor, INK, ' font-weight="bold" font-size="13"')


def path(d, c=INK, w=1.5, fill="none", extra=""):
    o.append(f'<path d="{d}" fill="{fill}" stroke="{c}" stroke-width="{w}"{extra}/>')


def circle(x, y, r, fill="white", c=INK, w=1.5):
    o.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{c}" stroke-width="{w}"/>')


def rect(x, y, w, h, fill="white", c=INK, sw=1.5, rx=0, extra=""):
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" '
             f'stroke="{c}" stroke-width="{sw}"{extra}/>')


def arrow(x1, y1, x2, y2, c=INK, w=1.8, h=8):
    """Straight arrow with a filled head drawn as its own path."""
    a = atan2(y2 - y1, x2 - x1)
    p = [(round(x2 - h * cos(a + s)), round(y2 - h * sin(a + s))) for s in (-0.45, 0.45)]
    path(f"M{x1} {y1}L{x2} {y2}", c, w)
    path(f"M{x2} {y2}L{p[0][0]} {p[0][1]}L{p[1][0]} {p[1][1]}Z", c, 1, c)


def curve(pts, c, w=2.2, extra=""):
    path("M" + "L".join(f"{round(x)} {round(y)}" for x, y in pts), c, w, "none", extra)


# ---- top: four fates
title(12, 20, "One naive cell, four main fates")
for x, s in ((150, "steering cytokines"), (292, "factor"), (366, "products"), (520, "main task")):
    text(x, 42, s, extra=' font-style="italic"')
circle(58, 146, 34, "white", INK, 2)
text(58, 143, "naive", "middle")
text(58, 158, "CD4", "middle")
rows = [("Th1", "IL-12, IFN-γ", "T-bet", "IFN-γ", "microbes inside cells", BLUE, LBLUE),
        ("Th2", "IL-4", "GATA3", "IL-4, IL-5, IL-13", "worms; allergy", OCHRE, LOCHRE),
        ("Th17", "IL-6, IL-23, TGF-β", "RORγt", "IL-17, IL-22", "bacteria, fungi outside", RED, LRED),
        ("Tfh", "IL-6, IL-21", "Bcl6", "IL-21, CD40L", "helps B cells", GREEN, LGREEN)]
for i, (n, cyt, fac, prod, task, c, lc) in enumerate(rows):
    y = 72 + 50 * i
    a = atan2(y - 146, 86)
    path(f"M{round(58 + 38 * cos(a))} {round(146 + 38 * sin(a))}L144 {y}", c, 1.6)
    arrow(144, y, 282, y, c)
    text(150, y - 6, cyt)
    circle(312, y, 23, lc, c, 2)
    text(312, y - 1, n, "middle", INK, ' font-weight="bold"')
    text(312, y + 12, fac, "middle", INK, ' font-size="11"')
    text(366, y + 4, prod)
    text(520, y + 4, task)

# ---- bottom: toy model of mutual repression
N, DT = 4, 0.01


def run(x, y, inputs, end, every=0.5):
    """inputs(t) gives the two drives; returns samples (t, x, y)."""
    out, k = [], round(every / DT)
    for i in range(round(end / DT) + 1):
        t = i * DT
        if i % k == 0:
            out.append((t, x, y))
        a, b = inputs(t)
        x, y = x + DT * (a / (1 + y**N) - x), y + DT * (b / (1 + x**N) - y)
    return out


def axes(x0, w, tmax, ymax, ticks):
    path(f"M{x0} 300V430H{x0 + w}", INK, 1.2)
    for v in ticks:
        yy = round(430 - 130 * v / ymax)
        path(f"M{x0 - 4} {yy}H{x0}", INK, 1)
        text(x0 - 7, yy + 4, f"{v}", "end", INK, ' font-size="11"')
    for t in range(0, tmax + 1, 10):
        xx = round(x0 + w * t / tmax)
        path(f"M{xx} 430V434", INK, 1)
        text(xx, 446, f"{t}", "middle", INK, ' font-size="11"')
    text(x0 + w / 2 if w % 2 else x0 + w // 2, 463, "time (lifetimes of a factor)", "middle")


title(12, 272, "A small bias decides, and is remembered")
rect(40, 300, 130, 130, "#f1efec", "none", 0)
axes(40, 260, 40, 2.5, (0, 1, 2))
s1 = run(0.1, 0.1, lambda t: (2.2, 2) if t < 20 else (2, 2), 40)
curve([(40 + 6.5 * t, 430 - 52 * x) for t, x, y in s1], BLUE)
curve([(40 + 6.5 * t, 430 - 52 * y) for t, x, y in s1], RED, 2.2, ' stroke-dasharray="6 4"')
text(46, 293, "drives 2.2 and 2.0")
text(178, 293, "both 2.0")
text(200, 344, "factor A", c=BLUE)
text(200, 412, "factor B", c=RED)

title(362, 272, "Overturning it takes a strong drive")
axes(392, 260, 20, 2.5, (0, 1, 2))
x0, y0 = s1[-1][1:]
for b, c, e in ((6, BLUE, ""), (8, OCHRE, ' stroke-dasharray="6 4"')):
    s2 = run(x0, y0, lambda t: (2, b), 20, 0.25)
    curve([(392 + 13 * t, 430 - 52 * x) for t, x, y in s2], c, 2.2, e)
    print("drive of B", b, "end A, B:", [round(v, 2) for v in s2[-1][1:]])
print("end of left run:", [round(v, 3) for v in s1[-1][1:]], "at 20:", [round(v, 3) for v in s1[40][1:]])
text(510, 346, "A, if B is driven at 6", c=BLUE)
text(524, 392, "A, if B is driven at 8", c=OCHRE)

o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
