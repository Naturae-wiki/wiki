"""Receptor occupancy against drug concentration, and its approach to equilibrium in time.

Top: [L]/([L] + Kd) on a linear and a logarithmic axis. Bottom: two antihistamines at the human H1 receptor,
rate constants at 25 degrees C from Bosma et al. 2017 (doi 10.3389/fphar.2017.00667), at a free concentration of 10 nmol/L.
Used by content/pharmacology/pharmacodynamics/drug-receptor-interactions.md.

Writes a small hand-built SVG next to this script.
Run: python figures/pharmacology/pharmacodynamics/receptor-occupancy.py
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


from math import exp, log10


def occ(r):
    """Occupancy for r = [L]/Kd."""
    return r / (1 + r)


def yaxis(x0, y0, h, ticks=(0, 25, 50, 75, 100)):
    path(f"M{x0} {y0 - h - 8}V{y0}", INK, 1.2)
    for v in ticks:
        y = round(y0 - h * v / 100)
        path(f"M{x0 - 4} {y}H{x0}", INK, 1)
        text(x0 - 7, y + 4, f"{v}", "end", INK, ' font-size="11"')


# ---- top left: linear axis
title(12, 20, "Occupied receptors (%), linear axis")
X, Y, HH = 46, 200, 150
yaxis(X, Y, HH)
path(f"M{X} {Y}H{X + 270}", INK, 1.2)
SX = 26
for r in (0, 1, 2, 4, 6, 8, 10):
    path(f"M{X + SX * r} {Y}V{Y + 4}", INK, 1)
    text(X + SX * r, Y + 17, f"{r}", "middle", INK, ' font-size="11"')
text(X + 130, Y + 34, "[L] / Kd", "middle")
curve([(X + SX * i / 5, Y - HH * occ(i / 5)) for i in (0, 1, 2, 3, 4, 5, 7, 9, 12, 15, 20, 25, 30, 40, 50)], BLUE)
path(f"M{X} {Y - 75}H{X + SX}V{Y}", RED, 1.3, "none", ' stroke-dasharray="4 3"')
circle(X + SX, Y - 75, 4, RED, RED, 1)
text(X + SX + 10, Y - 66, "half at [L] = Kd", c=RED)
text(X + 268, Y - 104, "ten times Kd: 91 %", "end", BLUE)

# ---- top right: logarithmic axis
title(362, 20, "The same curve, logarithmic axis")
X2 = 396
yaxis(X2, Y, HH)
path(f"M{X2} {Y}H{X2 + 270}", INK, 1.2)
D = 45


def lx(r):
    return X2 + D * (log10(r) + 3)


for e, s in ((-3, "0.001"), (-2, "0.01"), (-1, "0.1"), (0, "1"), (1, "10"), (2, "100"), (3, "1000")):
    x = X2 + D * (e + 3)
    path(f"M{x} {Y}V{Y + 4}", INK, 1)
    text(x, Y + 17, s, "middle", INK, ' font-size="11"')
text(X2 + 135, Y + 34, "[L] / Kd", "middle")
a, b = round(lx(1 / 9)), round(lx(9))
rect(a, 42, b - a, Y - 43, "#f1efec", "none", 0)
curve([(lx(10 ** (e / 5)), Y - HH * occ(10 ** (e / 5))) for e in range(-15, 16)], BLUE)
circle(X2 + 3 * D, Y - 75, 4, RED, RED, 1)
text(b + 8, 120, "10 % to 90 %:")
text(b + 8, 135, "81-fold")

# ---- bottom: time course
title(12, 266, "Same affinity, different speed: 10 nmol/L present for 3 hours, then removed")
X3, Y3, H3, ST = 46, 430, 130, 60
rect(X3, Y3 - H3 - 8, 3 * ST, H3 + 7, "#f1efec", "none", 0)
yaxis(X3, Y3, H3)
path(f"M{X3} {Y3}H{X3 + 430}", INK, 1.2)
for t in range(8):
    path(f"M{X3 + ST * t} {Y3}V{Y3 + 4}", INK, 1)
    text(X3 + ST * t, Y3 + 17, f"{t}", "middle", INK, ' font-size="11"')
text(X3 + 210, Y3 + 34, "time (h)", "middle")
text(X3 + 90, 306, "drug present", "middle")
text(X3 + 186, 306, "drug removed")
L = 10e-9
for name, kon, koff, c, e in (("triprolidine", 36e6, 0.30, RED, ' stroke-dasharray="6 3"'), ("levocetirizine", 1.2e6, 0.008, BLUE, "")):
    kobs, end = kon * L + koff, occ(L * kon / koff)
    top = end * (1 - exp(-kobs * 180))
    ts = [0, 1, 2, 4, 7, 12] + list(range(20, 181, 20))
    pts = [(t, end * (1 - exp(-kobs * t))) for t in ts] + [(180 + t, top * exp(-koff * t)) for t in ts[1:] + [200, 220, 240]]
    curve([(X3 + ST * t / 60, Y3 - H3 * v) for t, v in pts], c, 2.2, e)
    print(name, "Kd nM", round(koff / kon * 1e9, 2), "equilibrium", round(end, 3), "at 3 h", round(top, 3),
          "half-time on", round(0.6931 / kobs, 2), "off", round(0.6931 / koff, 1), "1 h after", round(top * exp(-koff * 60), 4))
text(490, 316, "levocetirizine", c=BLUE, extra=' font-weight="bold"')
text(490, 332, "falls by half in 87 min")
text(490, 362, "triprolidine", c=RED, extra=' font-weight="bold"')
text(490, 378, "falls by half in 2.3 min")
path("M448 312H482", BLUE, 2.2)
path("M448 358H482", RED, 2.2, "none", ' stroke-dasharray="6 3"')

o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
