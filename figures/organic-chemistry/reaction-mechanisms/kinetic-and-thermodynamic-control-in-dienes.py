"""Addition of HBr to buta-1,3-diene: mechanism through the allylic cation, a Gibbs energy profile with
illustrative levels, and the share of the 1,2 product against time computed from the same levels
(Eyring rate constants, steady state for the cation) at -80 and +40 degrees Celsius.
Used by organic-chemistry/reaction-mechanisms/conjugated-dienes."""
import sys
from math import exp, log10
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN

R, KB, H = 8.314462618e-3, 1.380649e-23, 6.62607015e-34
G12, G14, TS12, TS14 = -80.0, -84.5, 15.0, 17.2      # kJ/mol, cation + bromide = 0

fig = Svg(660, 510)
ZIG = [("", 0, 0), ("", 0.87, 0.5), ("", 1.73, 0), ("", 2.6, 0.5)]
S = 30


def num(p, k, text, dy, color=INK):
    fig.text(p[k][0], p[k][1] + dy, text, 13, color)


p = fig.molecule(ZIG, [(0, 1, 2), (1, 2, 1), (2, 3, 2)], 58, 95, scale=S)
for k, dy in enumerate((18, -8, 18, -8)):
    num(p, k, str(k + 1), dy)
fig.text(58, 146, "+ HBr", 14)
fig.arrow(112, 95, 162, 95)
fig.text(137, 86, "H^+ to C1", 13)
fig.text(137, 113, "slow", 13, italic=True)

p = fig.molecule(ZIG, [(0, 1, 1), (1, 2, 1), (2, 3, 2)], 226, 95, scale=S)
fig.text(p[1][0], p[1][1] - 6, "+", 18, RED, weight="bold")
fig.curved((p[2][0] + p[3][0]) / 2 + 3, 105, p[2][0] + 6, 134, (p[1][0] + p[2][0]) / 2 + 1, 104)
fig.arrow(276, 95, 312, 95, both=True)
p = fig.molecule(ZIG, [(0, 1, 1), (1, 2, 2), (2, 3, 1)], 362, 95, scale=S)
fig.text(p[3][0] + 9, p[3][1] - 2, "+", 18, RED, weight="bold")
fig.path([(182, 58), (176, 58), (176, 138), (182, 138)], INK, 1.6)
fig.path([(415, 58), (421, 58), (421, 138), (415, 138)], INK, 1.6)
fig.text(286, 158, "allylic cation: charge shared by C2 and C4", 13)

fig.arrow(432, 86, 486, 66, BLUE)
fig.arrow(432, 110, 486, 130, RED)
fig.text(454, 56, "Br^− at C2", 13, BLUE)
fig.text(456, 150, "Br^− at C4", 13, RED)
fig.molecule(ZIG + [("Br", 0.87, 1.5)], [(0, 1, 1), (1, 2, 1), (2, 3, 2), (1, 4, 1)], 540, 50, scale=S)
fig.text(618, 50, "1,2", 15, BLUE, weight="bold")
fig.molecule(ZIG + [("Br", 3.46, 0)], [(0, 1, 1), (1, 2, 2), (2, 3, 1), (3, 4, 1)], 548, 140, scale=S)
fig.text(618, 132, "1,4", 15, RED, weight="bold")
fig.line(14, 176, 646, 176, "#d0c7ba", 1)

# profile
Y = lambda g: 278 - 1.75 * g
fig.text(165, 198, "Gibbs energy, kJ/mol (illustrative)", 14)


def hill(x, sign, ts, g, color, dash):
    pts = []
    for k in range(31):
        t = k / 30
        smooth = lambda u: u * u * (3 - 2 * u)
        e = ts * smooth(t / 0.4) if t < 0.4 else ts + (g - ts) * smooth((t - 0.4) / 0.6)
        pts.append((x + sign * 96 * t, Y(e)))
    fig.path(pts, color, 2.4, dash)
    xe = x + sign * 96
    fig.line(xe - 4 * sign, Y(g), xe + 34 * sign, Y(g), color, 3, dash)
    return x + sign * 38, xe + sign * 17


fig.line(152, Y(0), 180, Y(0), INK, 3)
fig.text(166, Y(0) + 19, "cation", 13)
fig.text(166, Y(0) + 34, "+ Br^−", 13)
xt, xp = hill(152, -1, TS12, G12, BLUE, None)
fig.text(xt - 8, Y(TS12) - 8, "15", 13, BLUE)
fig.text(xp + 2, Y(G12) + 20, "1,2: −80", 13, BLUE)
xt, xp = hill(180, 1, TS14, G14, RED, "6 3")
fig.text(xt + 8, Y(TS14) - 8, "17.2", 13, RED)
fig.text(xp - 4, Y(G14) + 20, "1,4: −84.5", 13, RED)
fig.text(166, 470, "lower pass to the left,", 13, italic=True)
fig.text(166, 487, "lower valley to the right", 13, italic=True)

# time course
X0, X1, Y0, Y1 = 400, 640, 440, 220
X = lambda t: X0 + (X1 - X0) * log10(t) / 6
P = lambda f: Y0 - (Y0 - Y1) * f
fig.text(505, 198, "share of 1,2 product (%)", 14)
fig.line(X0, Y0, X1, Y0)
fig.line(X0, Y0, X0, Y1)
for f in (0, 0.25, 0.5, 0.75, 1):
    fig.line(X0 - 5, P(f), X0, P(f), width=1.2)
    fig.text(X0 - 9, P(f) + 5, f"{100 * f:.0f}", 13, anchor="end")
for d in range(0, 7, 2):
    fig.line(X(10 ** d), Y0, X(10 ** d), Y0 + 5, width=1.2)
    fig.text(X(10 ** d), Y0 + 21, "1" if d == 0 else f"10^{d}", 13)
fig.text(520, 487, "time (s), logarithmic scale", 13)
for T, color, dash in ((193.15, GREEN, "7 4"), (313.15, INK, None)):
    k = lambda b: KB * T / H * exp(-b / (R * T))
    p0 = k(TS12) / (k(TS12) + k(TS14))
    a, b = k(TS12 - G12) * (1 - p0), k(TS14 - G14) * p0
    eq = b / (a + b)
    print(T, "kinetic", round(p0, 3), "equilibrium", round(eq, 3), "relaxation time", f"{1 / (a + b):.3g} s")
    fig.path([(X(10 ** (0.1 * n)), P(eq + (p0 - eq) * exp(-(a + b) * 10 ** (0.1 * n)))) for n in range(61)], color, 2.6, dash)
fig.text(630, P(0.80) - 9, "−80 °C", 14, GREEN, "end", weight="bold")
fig.text(452, P(0.70) + 20, "+40 °C", 14, INK, weight="bold")
fig.save(__file__)
