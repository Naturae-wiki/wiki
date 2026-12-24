"""Life cycle of a desensitised G-protein-coupled receptor, and tolerance with rebound.

Used by content/pharmacology/pharmacodynamics/tolerance-and-receptor-desensitisation.md
Left: scheme, not to scale. Right: effect y = D - A with dA/dt = k(gD - A), D = 10 for
0 < t < 10 days, k = 0.5 per day, g = 0.8. All values are invented.
Writes a small hand-built SVG next to this script.
Run: python figures/pharmacology/pharmacodynamics/desensitisation-and-adaptation.py
"""
from math import atan2, cos, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 384
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" stroke-linejoin="round">',
     f'<rect width="{W}" height="{H}" fill="white"/>']


def text(x, y, s, anchor="start", c=INK, extra=""):
    a = "" if anchor == "start" else f' text-anchor="{anchor}"'
    f = "" if c == INK else f' fill="{c}"'
    o.append(f'<text x="{round(x)}" y="{round(y)}"{a}{f}{extra}>{s}</text>')


def title(x, y, s, anchor="start"):
    text(x, y, s, anchor, INK, ' font-weight="bold" font-size="13"')


def path(d, c=INK, w=1.5, fill="none", extra=""):
    o.append(f'<path d="{d}" fill="{fill}" stroke="{c}" stroke-width="{w}"{extra}/>')


def rect(x, y, w, h, fill="white", c=INK, sw=1.5, rx=0):
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" '
             f'stroke="{c}" stroke-width="{sw}"/>')


def arrow(x1, y1, x2, y2, c=INK, w=1.8, h=8):
    a = atan2(y2 - y1, x2 - x1)
    p = [(round(x2 - h * cos(a + s)), round(y2 - h * sin(a + s))) for s in (-0.45, 0.45)]
    path(f"M{x1} {y1}L{x2} {y2}", c, w)
    path(f"M{x2} {y2}L{p[0][0]} {p[0][1]}L{p[1][0]} {p[1][1]}Z", c, 1, c)


def curve(pts, c, w=2.2, extra=""):
    path("M" + "L".join(f"{round(x)} {round(y)}" for x, y in pts), c, w, "none", extra)


DASH = ' stroke-dasharray="7 4"'
DOTS = ' stroke-dasharray="2 4"'
LONG = ' stroke-dasharray="12 4 2 4"'


def save():
    o.append("</svg>")
    Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")


from math import exp

S11 = ' font-size="11"'
title(20, 20, "Inside the cell: receptors switched off")
rect(20, 92, 310, 14, "#eadfc8", OCHRE, 1)


def receptor(x, y, c=BLUE):
    rect(x - 7, y - 16, 14, 32, "#d3e0ea", c, 1.8, 5)


def agonist(x, y):
    path(f"M{x} {y - 6}l6 6l-6 6l-6 -6Z", INK, 1, RED)


for x, a, b in ((60, "1 active", "G protein signals"), (170, "2 phosphate", "added by a GRK"), (280, "3 arrestin", "no G protein")):
    text(x, 46, a, "middle", INK, ' font-weight="bold" font-size="11"')
    text(x, 61, b, "middle", INK, S11)
    receptor(x, 99)
    agonist(x, 77)
o.append(f'<ellipse cx="60" cy="128" rx="17" ry="10" fill="#dfe8d3" stroke="{GREEN}" stroke-width="1.5"/>')
text(60, 132, "G", "middle", INK, S11)
for x in (170, 280):
    o.append(f'<circle cx="{x}" cy="121" r="6" fill="white" stroke="{OCHRE}" stroke-width="1.8"/>')
    text(x + 10, 125, "P", "start", OCHRE, S11)
path("M262 130q18 -8 36 0v12q-18 8 -36 0Z", RED, 1.5, "#f2dcd7")
arrow(84, 120, 146, 120)
arrow(194, 120, 254, 120)
arrow(280, 150, 280, 196)
text(272, 176, "4 taken in", "end", INK, S11)
o.append(f'<circle cx="280" cy="222" r="24" fill="white" stroke="{INK}" stroke-width="1.5"/>')
receptor(280, 222)
path("M254 214C190 206 100 196 64 150", BLUE, 1.8)
arrow(68, 157, 63, 146, BLUE)
text(66, 228, "5a recycled:", "start", BLUE, S11)
text(66, 242, "works again", "start", BLUE, S11)
arrow(280, 248, 280, 280, RED)
text(272, 268, "5b broken down", "end", RED, S11)
rect(232, 282, 96, 24, "#f2dcd7", RED, 1.5, 8)
text(280, 298, "lysosome", "middle", INK, S11)
path("M40 280V118", GREEN, 1.8, "none", DASH)
arrow(40, 126, 40, 114, GREEN)
text(24, 296, "new receptors made", "start", GREEN, S11)

title(370, 20, "In the body: adaptation and rebound")
x0, y0, h, w = 410, 62, 250, 250
X = lambda t: x0 + w * (t + 1) / 19
Y = lambda v: y0 + h * (11 - v) / 20
K, G, D, T = 0.5, 0.8, 10, 10
A = lambda t: 0 if t < 0 else G * D * (1 - exp(-K * t)) if t <= T else A(T) * exp(-K * (t - T))
o.append(f'<rect x="{round(X(0))}" y="{y0}" width="{round(X(T)) - round(X(0))}" height="{h}" fill="#f1ede4"/>')
path(f"M{x0} {y0}V{y0 + h}")
path(f"M{x0} {round(Y(0))}H{x0 + w}")
for v in (-5, 0, 5, 10):
    path(f"M{x0} {round(Y(v))}h-5")
    text(x0 - 8, Y(v) + 4, str(v).replace("-", "−"), "end", INK, S11)
for t in (0, 5, 10, 15):
    path(f"M{round(X(t))} {y0 + h}v5")
    text(X(t), y0 + h + 18, t, "middle", INK, S11)
path(f"M{x0} {y0 + h}H{x0 + w}", INK, 1)
text(x0 + w / 2, y0 + h + 36, "days", "middle")
text(x0 - 40, y0 - 10, "effect, arbitrary units")
on = [i * T / 40 for i in range(41)]
off = [T + i * 8 / 32 for i in range(33)]
path(f"M{round(X(0))} {round(Y(0))}V{round(Y(D))}H{round(X(T))}V{round(Y(0))}", INK, 1.5, "none", DOTS)
curve([(X(t), Y(A(t))) for t in on + off], OCHRE, 2, DASH)
net = [(X(-1), Y(0)), (X(0), Y(0))] + [(X(t), Y(D - A(t))) for t in on] + [(X(t), Y(-A(t))) for t in off]
curve(net, RED, 2.6)
text(X(5), Y(10) + 16, "drug's own push", "middle", INK, S11)
text(X(4), Y(5.5), "adaptation", "start", OCHRE, S11)
text(X(4), Y(1), "observed", "start", RED, S11)
text(X(11.3), Y(-6.6), "rebound", "start", RED, S11)
text(X(5), Y(-7.5), "drug present", "middle", INK, S11)
text(340, 372, "Left: scheme, not to scale. Right: computed from an invented model.", "middle", INK, S11)

save()
