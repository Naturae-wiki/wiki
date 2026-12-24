"""Two limits on cell size: surface per volume against radius (left) and the steady oxygen
profile inside consuming spheres of four radii (right).

Used by content/cell-biology/organelles-and-compartments/cell-size-and-surface-to-volume-ratio.md
"""
import sys
from math import log10
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

fig = Svg(660, 350, font=13)

# left: S/V = 3/R, log-log, R from 0.3 to 300 um
X0, X1, Y0, Y1 = 62, 305, 290, 50
def px(r): return X0 + (log10(r) + 0.6) / 3.2 * (X1 - X0)
def py(s): return Y0 - (log10(s) + 2.2) / 3.4 * (Y0 - Y1)
fig.text(183, 24, "Surface per volume of a sphere", weight="bold")
fig.line(X0, Y0, X1, Y0); fig.line(X0, Y0, X0, Y1)
for r in (1, 10, 100):
    fig.line(px(r), Y0, px(r), Y0 + 5); fig.text(px(r), Y0 + 19, str(r))
for s in (0.01, 0.1, 1, 10):
    fig.line(X0 - 5, py(s), X0, py(s)); fig.text(X0 - 8, py(s) + 4, f"{s:g}", anchor="end")
fig.text(183, 330, "radius R (µm)")
fig.text(X0 + 6, 46, "S/V (per µm)", anchor="start")
fig.path([(px(r), py(3 / r)) for r in (0.3, 300)], BLUE, 2.4)
fig.text(px(2.4), py(1.9), "S/V = 3/R", color=BLUE, anchor="start")
for r, lab in ((0.5, "0.5 µm: 6"), (10, "10 µm: 0.3")):
    fig.circle(px(r), py(3 / r), 4.5, fill=INK)
    fig.text(px(r) + (10 if r < 1 else -10), py(3 / r) + (0 if r < 1 else 18), lab, anchor="start" if r < 1 else "end")
R, h = 100, 1
shell = 3 * R**2 / (R**3 - (R - h)**3)
fig.circle(px(R), py(3 / R), 4.5, fill=INK)
fig.text(px(R) - 10, py(3 / R) + 18, "100 µm: 0.03", anchor="end")
fig.arrow(px(R), py(3 / R) - 8, px(R), py(shell) + 9, RED, dash="5 4")
fig.rect(px(R) - 5, py(shell) - 5, 10, 10, fill=RED, stroke=RED)
fig.text(X1 + 4, py(shell) - 32, "cytoplasm only", color=RED, anchor="end")
fig.text(X1 + 4, py(shell) - 15, f"1 µm thick: {shell:.1f}", color=RED, anchor="end")

# right: oxygen profile
D, c0, q = 1500.0, 50.0, 20.0        # um^2/s, umol/L, umol/L/s (assumed)
K = 6 * D * c0 / q                   # Rmax^2
def profile(R):
    """Return (core radius, c(r)); the core has no oxygen if R > Rmax."""
    a = 0.0
    if R * R > K:
        lo, hi = 0.0, 1.0
        for _ in range(60):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if 1 - 3 * m**2 + 2 * m**3 > K / R**2 else (lo, m)
        a = lo * R
    return a, lambda r: 0.0 if r <= a and a > 0 else c0 - q / (6 * D) * R * R if r == 0 else c0 - q / (6 * D) * ((R * R - r * r) + 2 * a**3 * (1 / R - 1 / r))
X0, X1 = 392, 640
def qx(r): return X0 + r / 210 * (X1 - X0)
def qy(c): return Y0 - c / 55 * (Y0 - Y1)
fig.text(516, 24, "Oxygen inside a consuming sphere", weight="bold")
fig.line(X0, Y0, X1, Y0); fig.line(X0, Y0, X0, Y1)
for r in (0, 50, 100, 150, 200):
    fig.line(qx(r), Y0, qx(r), Y0 + 5); fig.text(qx(r), Y0 + 19, str(r))
for c in (0, 25, 50):
    fig.line(X0 - 5, qy(c), X0, qy(c)); fig.text(X0 - 8, qy(c) + 4, str(c), anchor="end")
fig.text(516, 330, "distance from the centre r (µm)")
fig.text(X0 + 6, 46, "oxygen (µmol/L)", anchor="start")
for R, col, dash in ((50, BLUE, None), (100, GREEN, "8 4"), (150, OCHRE, "3 4"), (200, RED, None)):
    a, c = profile(R)
    fig.path([(qx(R * i / 60), qy(c(R * i / 60))) for i in range(61)], col, 2.4, dash)
    fig.circle(qx(R), qy(c0), 3.5, fill=col, stroke=col)
    fig.text(qx(R), qy(c0) - 9, f"R = {R}" if R == 50 else str(R), color=col)
    print(R, "core", round(a, 1), "centre", round(c(1e-9), 1), "share of volume without oxygen", round((a / R)**3, 3))
fig.text(qx(50), qy(1.4), "no oxygen", color=RED, anchor="start")
fig.save(__file__)
