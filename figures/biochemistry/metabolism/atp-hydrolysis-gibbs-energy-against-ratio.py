"""Gibbs energy of ATP hydrolysis against the ratio [ATP]/[ADP] at 298.15 K and pH 7, for phosphate at
1 mmol/L and 10 mmol/L, from a transformed standard value of -30 kJ/mol.

Used by content/biochemistry/metabolism/atp-and-coupled-reactions.md
"""
import sys
from math import log
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN

RT, G0 = 8.314462618e-3 * 298.15, -30.0
fig = Svg(660, 380)
X, Y, W, H = 80, 320, 540, 270  # x: log10 ratio -9..3, y: -70..20 kJ/mol


def q(x, g):
    return X + W * (x + 9) / 12, Y - H * (g + 70) / 90


def dg(x, pi):
    return G0 + RT * (log(pi) - x * log(10))


fig.text(X + W / 2, 24, "ATP + H_2O → ADP + P_i at pH 7 and 298 K", 15, weight="bold")
x1, x2 = q(0.5, 0)[0], q(2, 0)[0]
fig.rect(x1, Y - H, x2 - x1, H, fill="#e6e6d3", stroke="none")
fig.text((x1 + x2) / 2, Y - H + 20, "typical", 13, GREEN)
fig.text((x1 + x2) / 2, Y - H + 37, "cell", 13, GREEN)
fig.line(X, Y, X + W, Y)
fig.line(X, Y, X, Y - H)
for x in range(-9, 4, 2):
    a = q(x, 0)[0]
    fig.line(a, Y, a, Y + 5)
    fig.text(a, Y + 21, "10^{%s}" % str(x).replace("-", "−"), 13)
for g in range(-60, 21, 20):
    b = q(0, g)[1]
    fig.line(X - 5, b, X, b)
    fig.text(X - 9, b + 5, str(g).replace("-", "−"), 13, anchor="end")
fig.line(*q(-9, 0), *q(3, 0), INK, 1.2, "4 4")
fig.path([q(-9, dg(-9, 1e-3)), q(3, dg(3, 1e-3))], BLUE, 2.4)
fig.path([q(-9, dg(-9, 1e-2)), q(3, dg(3, 1e-2))], RED, 2.4, "8 4")
for pi, c in ((1e-3, BLUE), (1e-2, RED)):
    x0 = (G0 + RT * log(pi)) / (RT * log(10))
    fig.circle(*q(x0, 0), 4.5, fill=c, stroke=c)
fig.text(*q(-6.6, 8), "equilibrium: ΔG = 0", 14, INK, "start")
fig.text(*q(-3.3, -14), "10 mmol/L P_i", 14, RED, "start")
fig.text(*q(-4.1, -36), "1 mmol/L P_i", 14, BLUE, "end")
fig.text(X + W / 2, Y + 46, "[ATP]/[ADP] (logarithmic scale)", 13)
fig.raw(f'<text transform="translate(26 {Y - H / 2}) rotate(-90)" font-size="13" text-anchor="middle" '
        f'fill="{INK}">ΔG of hydrolysis / (kJ/mol)</text>')
fig.save(__file__)
