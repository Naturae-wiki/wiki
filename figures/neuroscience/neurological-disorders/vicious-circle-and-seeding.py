"""Left: four processes that harm a neuron and feed one another. Right: growth of aggregates from two seeds.

The curves solve dM/dt = K M (1 - M), with M the aggregated share of the protein.
K and the two starting values are invented for illustration.
Used by content/neuroscience/neurological-disorders/neurodegeneration.md.

Writes a small hand-built SVG next to this script.
Run: python figures/neuroscience/neurological-disorders/vicious-circle-and-seeding.py
"""
from math import atan2, cos, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
PALE, SKY, SAND = "#f3ead9", "#c9d8e4", "#e2cfae"
W, H = 680, 420
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" stroke-linejoin="round">']


def text(x, y, s, anchor="middle", c=INK, bold=False):
    a = "" if anchor == "start" else f' text-anchor="{anchor}"'
    f = "" if c == INK else f' fill="{c}"'
    b = ' font-weight="bold"' if bold else ""
    for i, line in enumerate(s.split("|")):
        o.append(f'<text x="{x}" y="{y + 15 * i}"{a}{f}{b}>{line}</text>')


def path(d, c=INK, w=1.5, fill="none", dash=""):
    e = f' stroke-dasharray="{dash}"' if dash else ""
    o.append(f'<path d="{d}" fill="{fill}" stroke="{c}" stroke-width="{w}"{e}/>')


def circle(x, y, r, fill="white", c=INK, w=1.5):
    o.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{c}" stroke-width="{w}"/>')


def rect(x, y, w, h, fill="white", c=INK, sw=1.5, r=0):
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{c}" stroke-width="{sw}"/>')


def arrow(x1, y1, x2, y2, c=INK, w=1.8, h=8):
    a = atan2(y2 - y1, x2 - x1)
    p = [(round(x2 - h * cos(a + s)), round(y2 - h * sin(a + s))) for s in (-0.45, 0.45)]
    path(f"M{x1} {y1}L{x2} {y2}", c, w)
    path(f"M{x2} {y2}L{p[0][0]} {p[0][1]}L{p[1][0]} {p[1][1]}Z", c, 1, c)


from math import exp

# left: the circle of causes
text(16, 22, "Four processes that feed one another", "start", bold=True)
BOX = [(135, 40, "Aggregates", "misfolded protein", RED), (270, 170, "Mitochondria fail", "less ATP, more|oxidants", OCHRE),
       (135, 316, "Excitotoxicity", "too much glutamate|and calcium", BLUE), (4, 170, "Inflammation", "active glia,|cytokines", GREEN)]
for x, y, t, s, c in BOX:
    rect(x, y, 134, 66, "white", c, 2.5, 6)
    text(x + 67, y + 20, t, bold=True)
    text(x + 67, y + 38, s)


def both(x1, y1, x2, y2):
    arrow(x1, y1, x2, y2)
    arrow(x2, y2, x1, y1)


both(275, 86, 322, 162)
both(322, 244, 275, 326)
both(129, 326, 82, 244)
both(82, 162, 129, 86)
# the neuron in the centre
path("M178 180l-14 -14M184 172l-4 -20M196 172l8 -18M176 192l-18 4", INK, 2.5)
circle(188, 184, 15, SAND)
circle(188, 184, 5, INK)
path("M198 195L222 226", INK, 3)
path("M222 226l14 2M222 226l4 14", INK, 2, dash="3 3")
text(202, 274, "1 synapses|2 axon|3 cell body")
text(202, 258, "lost in order:")

# right: aggregation curves
K, X0, Y0, SX, SY = 0.5, 456, 330, 5.2, 230


def m(t, m0):
    return 1 / (1 + (1 / m0 - 1) * exp(-K * t))


text(424, 22, "Seeds and the silent phase", "start", bold=True)
text(424, 44, "share aggregated", "start")
path(f"M{X0} 60V{Y0}H668", INK)
for v, s in ((0, "0"), (0.5, "50 %"), (1, "100 %")):
    y = Y0 - SY * v
    path(f"M{X0 - 4} {y}H{X0}", INK)
    text(X0 - 7, y + 4, s, "end")
for t in (0, 10, 20, 30, 40):
    x = X0 + SX * t
    path(f"M{x} {Y0}v4", INK)
    text(x, Y0 + 18, str(t))
text(562, Y0 + 38, "years (assumed rate)")
path(f"M{X0} {Y0 - SY / 2}H664", INK, 1, dash="2 4")
for m0, c, d, t50 in ((1e-3, RED, "", 13.8), (1e-6, BLUE, "7 4", 27.6)):
    pts = " ".join(f"{X0 + SX * t:.0f},{Y0 - SY * m(t, m0):.1f}" for t in range(0, 41, 2))
    path("M" + pts.replace(" ", "L"), c, 2.5, dash=d)
    x = round(X0 + SX * t50)
    circle(x, Y0 - SY / 2, 4, c, c)
    text(x + 7, Y0 - SY / 2 + 16, f"{t50}", "start", c, True)
path("M430 388h26", RED, 2.5)
text(462, 392, "seed 1 in 1000", "start")
path("M430 406h26", BLUE, 2.5, dash="7 4")
text(462, 410, "seed 1 in 1 000 000", "start")

o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
