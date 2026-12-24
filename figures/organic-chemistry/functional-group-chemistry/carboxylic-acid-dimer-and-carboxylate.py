"""Cyclic dimer of ethanoic acid, the two resonance forms of the ethanoate ion, and the computed fraction of
molecules paired in the vapour against total pressure at 298 K and 400 K.
Used by organic-chemistry/functional-group-chemistry/carboxylic-acids."""
import sys
from math import exp, log, log10, sqrt
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, RED, BLUE

fig = Svg(660, 510)
fig.text(165, 28, "dimer held by two hydrogen bonds", 14, weight="bold")
A = [("<H_3C", -2.9, 0), ("", -1.9, 0), ("O", -1.4, 0.87), ("O", -1.4, -0.87), ("H", -0.45, -0.87),
     ("CH_3", 2.9, 0), ("", 1.9, 0), ("O", 1.4, -0.87), ("O", 1.4, 0.87), ("H", 0.45, 0.87)]
B = [(0, 1, 1), (1, 2, 2), (1, 3, 1), (3, 4, 1), (4, 7, "dash"), (5, 6, 1), (6, 7, 2), (6, 8, 1), (8, 9, 1), (9, 2, "dash")]
fig.molecule(A, B, 165, 98, scale=42)
fig.text(500, 28, "ethanoate: two equivalent forms", 14, weight="bold")
one = [("<H_3C", -1, 0), ("", 0, 0), ("O", 0.5, 0.87), ("O^−", 0.5, -0.87)]
two = [("<H_3C", -1, 0), ("", 0, 0), ("O^−", 0.5, 0.87), ("O", 0.5, -0.87)]
fig.molecule(one, [(0, 1, 1), (1, 2, 2), (1, 3, 1)], 420, 98, scale=42)
fig.molecule(two, [(0, 1, 1), (1, 2, 1), (1, 3, 2)], 590, 98, scale=42)
fig.arrow(476, 98, 522, 98, both=True)

L, W, Y0, H = 90, 500, 440, 220
x = lambda lp: L + (lp + 6) / 6 * W
y = lambda f: Y0 - H * f
R = 8.314462e-3
K298 = 1.3e3 / 1.01325           # atm^-1 converted to bar^-1


def paired(p, K):
    m = (sqrt(1 + 4 * K * p) - 1) / (2 * K)   # m + K m^2 = p
    d = p - m
    return 2 * d / (m + 2 * d)


fig.line(L, y(1) - 8, L, Y0)
fig.line(L, Y0, L + W, Y0)
for f in (0, 0.25, 0.5, 0.75, 1):
    fig.line(L - 5, y(f), L, y(f))
    fig.text(L - 9, y(f) + 5, f"{100 * f:.0f}", 13, anchor="end")
for lp in range(-6, 1):
    fig.line(x(lp), Y0, x(lp), Y0 + 5)
    fig.text(x(lp), Y0 + 22, f"10^{{{str(lp).replace('-', '−')}}}" if lp else "1", 13)
fig.text(L + W / 2, Y0 + 50, "total pressure of the vapour / bar (logarithmic scale)", 14)
fig.raw('<text x="34" y="330" font-size="14" text-anchor="middle" transform="rotate(-90 34 330)">molecules in dimers / %</text>')
top = log10(0.02)                # near the vapour pressure at 298 K
fig.path([(x(-6 + i * (top + 6) / 70), y(paired(10 ** (-6 + i * (top + 6) / 70), K298))) for i in range(71)], BLUE, 2.4)
K400 = K298 * exp(66.5 / R * (1 / 400 - 1 / 298.15))
fig.path([(x(-6 + i / 12), y(paired(10 ** (-6 + i / 12), K400))) for i in range(73)], RED, 2.4, "7 4")
fig.text(x(-3.3), y(0.66), "298 K", 14, BLUE, "end")
fig.text(x(-0.95), y(0.3), "400 K", 14, RED, "end")
fig.save(__file__)
print(K400, paired(.01, K298), paired(.01, K400), paired(1e-6, K298), paired(1, K400))
