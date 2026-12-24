"""Left: molar conductivity against the square root of concentration for HCl, KCl and NaCl (Onsager limiting
lines in water at 25 °C) and for ethanoic acid (from its ionisation constant). Right: limiting ionic molar conductivities.

Used by content/physical-chemistry/electrochemistry/ionic-conductivity.md
"""
import sys
from math import pi, sqrt
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

F, R, T, E0, QE = 96485.33212, 8.314462618, 298.15, 8.8541878128e-12, 1.602176634e-19
EPS, ETA = 78.4 * E0, 0.89e-3
LAM = {"H^+": 34.98, "OH^−": 19.86, "Cl^−": 7.63, "K^+": 7.35, "Na^+": 5.01, "CH_3COO^−": 4.09, "Li^+": 3.86}
K1 = sqrt(2 * F * F * 1000 / (EPS * R * T))                      # 1/Debye length at 1 mol/L, 1/m
A = 1e3 * F * QE * K1 / (3 * pi * ETA)                            # electrophoretic term, mS m2/mol
B = QE * F * K1 * (2 - sqrt(2)) / (24 * pi * EPS * R * T)         # relaxation term

fig = Svg(660, 350)
X, Y, W, H = 58, 285, 262, 235


def p(s, lam):                                                    # s = sqrt(c/(mol/L)), lam in mS m2/mol
    return X + W * s / 0.1, Y - H * lam / 45


fig.text(X + W / 2, 22, "Dilution and molar conductivity", 15, weight="bold")
fig.line(X, Y, X + W + 6, Y)
fig.line(X, Y, X, Y - H - 6)
for v in range(0, 41, 10):
    fig.line(X - 5, p(0, v)[1], X, p(0, v)[1])
    fig.text(X - 8, p(0, v)[1] + 5, str(v), 13, anchor="end")
for s in (0, 0.02, 0.04, 0.06, 0.08, 0.1):
    fig.line(p(s, 0)[0], Y, p(s, 0)[0], Y + 5)
    fig.text(p(s, 0)[0], Y + 20, f"{s:g}", 13)
fig.text(X + W / 2, Y + 42, "√c / (mol/L)^{1/2}", 13)
fig.raw(f'<text transform="translate(20 168) rotate(-90)" font-size="13" text-anchor="middle" fill="{INK}">'
        'molar conductivity / (mS m² mol⁻¹)</text>')
for name, ion, col, dash, dy in (("HCl", "H^+", RED, None, -9), ("KCl", "K^+", BLUE, "9 4", -9), ("NaCl", "Na^+", GREEN, "2 4", 18)):
    L0 = LAM[ion] + LAM["Cl^−"]
    fig.path([p(s, L0 - (A + B * L0) * s) for s in (0, 0.1)], col, 2.4, dash)
    x, y = p(0.086, L0 - (A + B * L0) * 0.086)
    fig.text(x, y + dy, name, 14, col)
L0, K, pts = LAM["H^+"] + LAM["CH_3COO^−"], 1.8e-5, []
for n in range(81):
    s = 0.1 * (n / 80) ** 1.8
    c = s * s
    a = 1 if c == 0 else 2 * K / (K + sqrt(K * K + 4 * K * c))    # degree of ionisation
    pts.append(p(s, a * L0))
fig.path(pts, OCHRE, 2.6)
fig.text(*p(0.021, 20.5), "ethanoic acid", 14, OCHRE, "start")

X2, W2 = 452, 160
fig.text(X2 + 60, 22, "Limiting ionic conductivities", 15, weight="bold")
for i, (ion, v) in enumerate(LAM.items()):
    y = 52 + 34 * i
    fig.text(X2 - 8, y + 15, ion, 14, anchor="end")
    fig.rect(X2, y, W2 * v / 35, 20, fill="#d9b8ae" if "^+" in ion else "#b9cbd8", stroke=INK, width=1)
    fig.text(X2 + W2 * v / 35 + 6, y + 15, f"{v:.2f}" if v < 30 else "", 13, anchor="start")
    if v >= 30:
        fig.text(X2 + W2 * v / 35 - 6, y + 15, f"{v:.2f}", 13, anchor="end")
fig.text(X2 + 60, Y + 20, "mS m² mol^{−1}, 25 °C", 13)
fig.save(__file__)
