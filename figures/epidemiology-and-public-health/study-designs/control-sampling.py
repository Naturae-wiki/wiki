"""Three ways of choosing controls from one cohort, and what the odds ratio then estimates.

Invented closed cohort: 2000 exposed and 8000 unexposed people, constant rates 0.06 and 0.02 per
person-year, 10 years. The curve is the exposed share of those still free of disease.

Used by content/epidemiology-and-public-health/study-designs/case-control-studies.md.

Writes a small hand-built SVG next to this script.
Run: python figures/epidemiology-and-public-health/study-designs/control-sampling.py
"""
from math import exp
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 400
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" stroke-linejoin="round">']


def text(x, y, s, anchor="start", c=INK, extra=""):
    a = "" if anchor == "start" else f' text-anchor="{anchor}"'
    f = "" if c == INK else f' fill="{c}"'
    o.append(f'<text x="{x}" y="{y}"{a}{f}{extra}>{s}</text>')


def title(x, y, s, anchor="middle"):
    text(x, y, s, anchor, INK, ' font-weight="bold" font-size="13"')


def path(d, c=INK, w=1.5, fill="none", extra=""):
    o.append(f'<path d="{d}" fill="{fill}" stroke="{c}" stroke-width="{w}"{extra}/>')


def circle(x, y, r=6, fill="white", c=INK):
    o.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{c}" stroke-width="1.5"/>')


def square(x, y, fill, r=6):
    o.append(f'<rect x="{x - r}" y="{y - r}" width="{2 * r}" height="{2 * r}" fill="{fill}" stroke="{INK}" stroke-width="1.5"/>')


N1, N0, L1, L0, T = 2000, 8000, 0.06, 0.02, 10
A, C = N1 * (1 - exp(-L1 * T)), N0 * (1 - exp(-L0 * T))      # exposed and unexposed cases
P1, P0 = A / L1, C / L0                                      # person-years at risk


def free(t):
    """Exposed proportion among people still free of the disease at time t."""
    e, u = N1 * exp(-L1 * t), N0 * exp(-L0 * t)
    return e / (e + u)


def ratio(p):
    """Odds of exposure in the cases over the odds p / (1 - p) in the controls."""
    return A / C / (p / (1 - p))


X0, X1, Y0, Y1 = 70, 390, 330, 50
px = lambda t: round(X0 + (X1 - X0) * t / T)
py = lambda p: round(Y0 - (Y0 - Y1) * p / 0.45)
title((X0 + X1) // 2, 26, "Percentage exposed")
title(550, 26, "Controls drawn from")
path(f"M{X0} {Y1}V{Y0}H{X1}")
for i in range(5):
    path(f"M{X0 - 5} {py(i / 10)}h5", INK, 1.2)
    text(X0 - 9, py(i / 10) + 4, f"{10 * i} %", "end")
for t in range(0, 11, 2):
    path(f"M{px(t)} {Y0}v5", INK, 1.2)
    text(px(t), Y0 + 19, t, "middle")
text((X0 + X1) // 2, Y0 + 40, "years since the start", "middle")
q = A / (A + C)
path(f"M{X0} {py(q)}H{X1}", RED, 2.5)
text(px(5), py(q) - 10, f"all cases of the 10 years: {100 * q:.1f} %", "middle", RED)
path("M" + "L".join(f"{px(t)} {py(free(t))}" for t in range(11)), BLUE, 2.5)
text(px(0.4), py(0.225), "people still free of the disease", "start", BLUE)
mean = P1 / (P1 + P0)
path(f"M{X0} {py(mean)}H{X1}", GREEN, 1.8, "none", ' stroke-dasharray="6 4"')
circle(px(0), py(free(0)), 6, OCHRE)
square(px(10), py(free(10)), BLUE)
ROWS = ((free(0), "everyone at the start", "the risk ratio", OCHRE, 130),
        (mean, "people at risk over time", "the rate ratio", GREEN, 205),
        (free(10), "those still well at the end", "the odds ratio of the risks", BLUE, 280))
for p, who, what, c, y in ROWS:
    if c == OCHRE:
        circle(428, y - 4, 6, c)
    elif c == BLUE:
        square(428, y - 4, c)
    else:
        path(f"M416 {y - 4}h24", c, 1.8, "none", ' stroke-dasharray="6 4"')
    text(448, y, who, "start", c, ' font-weight="bold"')
    text(448, y + 17, f"{100 * p:.1f} % exposed; study gives {ratio(p):.2f},")
    text(448, y + 33, what)

o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
