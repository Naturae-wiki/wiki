"""Standard potentials at pH 7 of the main redox couples of the respiratory chain, with the Gibbs
energy released by two electrons at each step (computed as -2 F dE) and the protons exported.

Used by content/biochemistry/metabolism/oxidative-phosphorylation.md
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, OCHRE

F = 96485.33212
C = [("NAD^+/NADH", -0.32), ("ubiquinone", 0.045), ("cytochrome c", 0.25), ("O_2/H_2O", 0.815)]
STEP = [("complex I", "4 H^+ exported"), ("complex III", "4 H^+ exported"), ("complex IV", "2 H^+ exported")]
fig = Svg(660, 400)


def y(e):
    return 60 + (e + 0.4) * 235


fig.line(70, y(-0.4), 70, y(0.9))
for e in (-0.4, -0.2, 0, 0.2, 0.4, 0.6, 0.8):
    fig.line(65, y(e), 70, y(e))
    fig.text(61, y(e) + 5, f"{e:+.1f}".replace("-", "−").replace("+0.0", "0"), 13, anchor="end")
fig.text(20, 24, "E°′ / V (pH 7), more positive downwards", 14, anchor="start")
X = [90, 230, 370, 510]
for (n, e), x in zip(C, X):
    fig.line(x, y(e), x + 110, y(e), BLUE, 3)
    fig.text(x + 55, y(e) - 9, n, 14, BLUE, weight="bold")
    fig.text(x + 50, y(e) + 18, f"{e:+.3f}".replace("-", "−") + " V", 13)
for i, (n, h) in enumerate(STEP):
    e0, e1 = C[i][1], C[i + 1][1]
    fig.arrow(X[i] + 112, y(e0) + 2, X[i + 1] + 8, y(e1) - 24, RED, 2)
    g = -2 * F * (e1 - e0) / 1000
    tx, ty = X[i + 1] + 12, y(e0) - (26 if i == 1 else 4)
    fig.text(tx, ty, n, 14, RED, "start", "bold")
    fig.text(tx, ty + 18, f"−{-g:.0f} kJ/mol", 13, INK, "start")
    fig.text(tx, ty + 36, h, 13, OCHRE, "start")
fig.save(__file__)
