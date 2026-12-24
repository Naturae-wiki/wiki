"""Top: velocities of ions in a fused-silica capillary, as the sum of electrophoresis and electro-osmotic flow.
Bottom: computed electropherogram (limiting mobilities in water at 25 °C, diffusion as the only broadening).

Used by content/analytical-chemistry/separation-methods/electrophoresis.md
"""
import sys
from math import exp, sqrt
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

F, KT_E = 96485.33, 1.380649e-23 * 298.15 / 1.602176634e-19
EOF = 78.4 * 8.8541878e-12 * 0.080 / 0.89e-3            # m2/(V s), zeta potential −80 mV
FIELD, LD = 25e3 / 0.60, 0.50
IONS = [("K^+", 7.35, 1, RED), ("Na^+", 5.01, 1, RED), ("Li^+", 3.86, 1, RED), ("neutral", 0, 0, INK),
        ("ethanoate^−", 4.09, -1, BLUE), ("Cl^−", 7.63, -1, BLUE)]

fig = Svg(660, 430)
fig.text(330, 20, "Net velocity = electro-osmotic flow + electrophoresis", 15, weight="bold")
fig.rect(60, 34, 540, 122, stroke=INK, width=2)
fig.text(32, 100, "+", 24)
fig.text(628, 100, "−", 24)
for i in range(18):
    fig.text(82 + i * 29, 49, "−", 13)
    fig.text(82 + i * 29, 153, "−", 13)
SC = 1.0e9
for (name, lam, s, col), y in zip([IONS[1], IONS[3], IONS[4], IONS[5]], (66, 88, 110, 132)):
    u = s * lam * 1e-3 / F
    fig.text(190, y + 5, name, 14, color=col)
    x0 = 270
    fig.arrow(x0, y, x0 + (u + EOF) * SC * 1.6, y, col, 2.4, dash=None if s >= 0 else "6 4")
fig.text(530, 84, "walls: SiO^−", 13)
fig.text(530, 114, "bulk liquid", 13)
fig.text(530, 131, "flows to −", 13)

X, Y, W, H, TM = 60, 385, 560, 175, 700
fig.text(330, 190, "Computed electropherogram, 25 kV over 0.60 m", 15, weight="bold")
fig.line(X, Y, X + W, Y)
fig.line(X, Y, X, Y - H)
for t in range(0, 701, 100):
    fig.line(X + W * t / TM, Y, X + W * t / TM, Y + 5)
    fig.text(X + W * t / TM, Y + 20, str(t), 13)
fig.text(X + W / 2, Y + 39, "time at the detector / s", 13)
fig.raw(f'<text transform="translate(42 {Y - H / 2}) rotate(-90)" font-size="13" text-anchor="middle" fill="{INK}">signal</text>')
for name, lam, s, col in IONS[:5]:
    u = s * lam * 1e-3 / F
    v = (u + EOF) * FIELD
    t = LD / v
    # drawn peaks are ten times wider than diffusion alone would give
    D = abs(u) * KT_E if u else 1.0e-9
    w = 10 * sqrt(2 * D * t) / v
    h = 125
    pts = [(X + W * (t + k * w / 5) / TM, Y - h * exp(-(k / 5) ** 2 / 2)) for k in range(-18, 19)]
    fig.path(pts, col, 2)
    dx = {"K^+": -8, "Li^+": 8}.get(name, 0)
    fig.text(X + W * t / TM + dx, Y - h - (22 if name == "Na^+" else 8), name, 14, color=col)
fig.text(X + W * 0.52, Y - 95, "Cl^− never arrives:", 13)
fig.text(X + W * 0.52, Y - 78, "it drifts back to +", 13)
fig.save(__file__)
