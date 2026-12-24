"""Survival curves and expected age at death in two invented populations.

Abridged period life tables (age groups 0-1, 1-15, 15-45, 45-65, 65-80, 80+) from invented death
rates. Left: survivors out of 100 births, points joined by straight lines, exponential after 80; the
area under each curve is the life expectancy at birth. Right: mean age at death of those who have
reached a given age, x + e(x).
Used by content/epidemiology-and-public-health/public-health/life-expectancy-and-life-tables.md.

Writes a small hand-built SVG next to this script.
Run: python figures/epidemiology-and-public-health/public-health/survival-curves-two-populations.py
"""
from math import exp
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 350
AGE = [0, 1, 15, 45, 65, 80]
A = [0.1, 0.4, 0.5, 0.55, 0.55, None]                  # fraction of the interval lived by those who die
M = {"A": [0.20, 0.012, 0.007, 0.016, 0.06, 0.18], "B": [0.004, 0.0002, 0.001, 0.005, 0.024, 0.11]}


def table(m):
    """Survivors l (out of 1) and life expectancy e at the start of each age group."""
    l, ls, L = 1.0, [], []
    for i, mi in enumerate(m):
        ls.append(l)
        if i == len(m) - 1:
            L.append(l / mi)
            break
        n = AGE[i + 1] - AGE[i]
        d = l * n * mi / (1 + n * (1 - A[i]) * mi)
        L.append(n * (l - d) + A[i] * n * d)
        l -= d
    return ls, [sum(L[i:]) / ls[i] for i in range(len(m))]


o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']


def text(x, y, s, anchor="start", c=INK, extra=""):
    o.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" fill="{c}"{extra}>{s}</text>')


def path(d, c=INK, w=1.3, dash="", fill="none", extra=""):
    o.append(f'<path d="{d}" fill="{fill}" stroke="{c}" stroke-width="{w}"'
             + (f' stroke-dasharray="{dash}"' if dash else "") + f"{extra}/>")


BOLD = ' font-weight="bold"'
Y0, Y1 = 280, 50
X0, X1 = 50, 350
sx = lambda a: round(X0 + a / 105 * (X1 - X0))
sy = lambda s: round(Y0 - s * (Y0 - Y1))
text(200, 26, "Alive, out of 100 births", "middle", extra=BOLD)
C = {"A": (RED, ""), "B": (BLUE, "7 4")}
for k in ("B", "A"):
    ls, e = table(M[k])
    pts = [(a, s) for a, s in zip(AGE, ls)] + [(a, ls[-1] * exp(-M[k][-1] * (a - 80))) for a in range(85, 106, 5)]
    line = "L".join(f"{sx(a)} {sy(s)}" for a, s in pts)
    if k == "A":
        path(f"M{X0} {Y0}L{line}L{sx(105)} {Y0}Z", "none", 0, "", RED, ' fill-opacity=".14"')
    path("M" + line, C[k][0], 2.4, C[k][1])
path(f"M{X0} {Y1}V{Y0}H{X1}")
for v in (0, 25, 50, 75, 100):
    path(f"M{X0 - 4} {sy(v / 100)}h4")
    text(X0 - 7, sy(v / 100) + 4, v, "end")
for a in range(0, 101, 20):
    path(f"M{sx(a)} {Y0}v4")
    text(sx(a), Y0 + 18, a, "middle")
text(200, Y0 + 38, "age / years", "middle")
eA, eB = table(M["A"])[1], table(M["B"])[1]
text(sx(12), sy(.34), "shaded area under A", c=RED)
text(sx(12), sy(.34) + 16, f"= {eA[0]:.1f} years per birth", c=RED)
text(sx(28), sy(.70), "A", c=RED, extra=BOLD)
text(sx(76), sy(.80), "B", c=BLUE, extra=BOLD)

T0, T1 = 425, 600
rx = lambda a: round(T0 + a / 80 * (T1 - T0))
ry = lambda v: round(Y0 - (v - 40) / 50 * (Y0 - Y1))
text(530, 26, "Mean age at death of those", "middle", extra=BOLD)
text(530, 41, "who have reached a given age", "middle", extra=BOLD)
path(f"M{T0} {Y1}V{Y0}H{T1 + 5}")
for v in range(40, 91, 10):
    path(f"M{T0 - 4} {ry(v)}h4")
    text(T0 - 7, ry(v) + 4, v, "end")
for a in range(0, 81, 20):
    path(f"M{rx(a)} {Y0}v4")
    text(rx(a), Y0 + 18, a, "middle")
text((T0 + T1) // 2, Y0 + 38, "age already reached / years", "middle")
for k, e in (("A", eA), ("B", eB)):
    c, d = C[k]
    path("M" + "L".join(f"{rx(a)} {ry(a + v)}" for a, v in zip(AGE, e)), c, 2.2, d)
    for a, v in zip(AGE, e):
        if k == "A":
            o.append(f'<circle cx="{rx(a)}" cy="{ry(a + v)}" r="4" fill="{c}"/>')
        else:
            o.append(f'<rect x="{rx(a) - 4}" y="{ry(a + v) - 4}" width="8" height="8" fill="{c}"/>')
text(rx(0) + 9, ry(eA[0]) + 5, f"{eA[0]:.1f}", c=RED)
text(rx(1) + 8, ry(1 + eA[1]) + 5, f"{1 + eA[1]:.1f}", c=RED)
text(rx(65) + 3, ry(65 + eA[4]) + 17, f"{65 + eA[4]:.1f}", c=RED)
text(rx(0) + 8, ry(eB[0]) - 9, f"{eB[0]:.1f}", c=BLUE)
text(rx(65) - 6, ry(65 + eB[4]) - 9, f"{65 + eB[4]:.1f}", "end", BLUE)
text(612, ry(80 + eA[5]) + 4, "A", c=RED, extra=BOLD)
text(612, ry(80 + eB[5]) + 4, "B", c=BLUE, extra=BOLD)
text(340, 342, "invented populations: A (solid, circles) with high mortality in childhood, B (dashed, squares) with low",
     "middle", extra=' font-size="11"')
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
