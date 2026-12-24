"""The GABA-A receptor seen from above with its binding sites, and model curves of
chloride conductance against GABA for GABA alone, with a benzodiazepine and with a high barbiturate concentration.
Used by content/pharmacology/central-nervous-system-drugs/sedative-hypnotic-drugs.md.
Writes a small hand-built SVG next to this script.
Run: python figures/pharmacology/central-nervous-system-drugs/gaba-a-modulators.py"""
from math import atan2, cos, pi, sin
from pathlib import Path

W, H = 700, 400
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


def poly(pts, c, w=2.2, dash=""):
    d = "M" + "L".join(f"{round(x)} {round(y)}" for x, y in pts)
    path(d, c, w, "none", f' stroke-dasharray="{dash}"' if dash else "")


def save():
    o.append("</svg>")
    Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")


# left: receptor from above
title(165, 24, "GABA-A receptor from outside the cell")
CX, CY, R, r = 165, 195, 62, 34
names = [("γ", OCHRE), ("β", BLUE), ("α", GREEN), ("β", BLUE), ("α", GREEN)]
# counterclockwise seen from the synaptic cleft (Baumann et al. 2002, doi 10.1074/jbc.M207663200)
ang = [-pi / 2 - 2 * pi * i / 5 for i in range(5)]
for (n, c), a in zip(names, ang):
    x, y = round(CX + R * cos(a)), round(CY + R * sin(a))
    o.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="white" stroke="{c}" stroke-width="2.5"/>')
    text(x, y + 6, n, "middle", c, ' font-size="18" font-weight="bold"')
o.append(f'<circle cx="{CX}" cy="{CY}" r="20" fill="#e3e9ee" stroke="{INK}"/>')
text(CX, CY + 5, "Cl⁻", "middle")


def site(i, shape, c):
    a = (ang[i] + ang[(i + 1) % 5] - (2 * pi if i == 4 else 0)) / 2
    x, y = round(CX + 82 * cos(a)), round(CY + 82 * sin(a))
    if shape == "tri":
        path(f"M{x} {y - 9}L{x + 9} {y + 7}L{x - 9} {y + 7}Z", c, 1, c)
    else:
        path(f"M{x} {y - 9}L{x + 9} {y}L{x} {y + 9}L{x - 9} {y}Z", c, 1, c)
    return x, y


g1 = site(1, "tri", INK)
g2 = site(3, "tri", INK)
b = site(4, "dia", RED)
path(f"M{b[0] + 8} {b[1] - 8}L248 98", RED, 1.2)
text(215, 76, "benzodiazepine site,", "start", RED)
text(215, 91, "between α and γ", "start", RED)
path("M30 318L39 334L21 334Z", INK, 1, INK)
text(48, 331, "GABA site, between β and α (two)")
path("M30 346L39 355L30 364L21 355Z", RED, 1, RED)
text(48, 360, "benzodiazepine site (one)")
text(20, 387, "Barbiturates bind elsewhere on the receptor.")
# right: curves
X0, X1, Y0, Y1 = 400, 675, 330, 75
LO, HI = -2, 2
title(530, 24, "Conductance in a simple model")


def px(l):
    return X0 + (l - LO) / (HI - LO) * (X1 - X0)


def py(f):
    return Y0 - f * (Y0 - Y1)


path(f"M{X0} {Y1 - 10}V{Y0}H{X1}", INK, 1.2)
for l, s in zip(range(LO, HI + 1), ("0.01", "0.1", "1", "10", "100")):
    x = round(px(l))
    path(f"M{x} {Y0}v5", INK, 1)
    text(x, Y0 + 19, s, "middle")
for f in (0, 0.5, 1):
    y = round(py(f))
    path(f"M{X0 - 5} {y}h5", INK, 1)
    text(X0 - 9, y + 4, f"{round(100 * f)} %", "end")
text(537, Y0 + 40, "GABA concentration / K (logarithmic)", "middle")
text(X0 - 44, 48, "chloride conductance, share of maximum")
S, D = 3, 0.5
plain = lambda x: x / (1 + x)
bzd = lambda x: S * x / (1 + S * x)
barb = lambda x: D + (1 - D) * S * x / (1 + S * x)
grid = [LO + (HI - LO) * i / 40 for i in range(41)]
for f, c, d in ((plain, INK, ""), (bzd, RED, "8 4"), (barb, BLUE, "2 4")):
    poly([(px(l), py(f(10 ** l))) for l in grid], c, 2.4, d)
text(408, 110, "barbiturate, high", "start", BLUE)
text(408, 125, "concentration", "start", BLUE)
text(406, 226, "with benzo-", "start", RED)
text(406, 241, "diazepine", "start", RED)
text(560, 262, "GABA alone")

save()
