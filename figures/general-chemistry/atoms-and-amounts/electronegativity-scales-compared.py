"""Mulliken and Allred-Rochow electronegativities plotted against the Pauling scale.

Mulliken: (I + A)/2 in eV, for main-group atoms with a measured positive electron affinity.
Allred-Rochow: force k e^2 Z_eff / r^2 in nN, with Slater's Z_eff and the covalent radius (pm).
Data: Python package mendeleev 1.4. The lines are least-squares fits without hydrogen, computed here.
Used by general-chemistry/atoms-and-amounts/electronegativity.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

# symbol: Pauling value, I (eV), A (eV), Slater Z_eff, covalent radius (pm)
DATA = {
    "H": (2.2, 13.60, 0.75, 1.00, 31), "Li": (0.98, 5.39, 0.62, 1.30, 128), "B": (2.04, 8.30, 0.28, 2.60, 84),
    "C": (2.55, 11.26, 1.26, 3.25, 73), "O": (3.44, 13.62, 1.46, 4.55, 66), "F": (3.98, 17.42, 3.40, 5.20, 57),
    "Na": (0.93, 5.14, 0.55, 2.20, 166), "Al": (1.61, 5.99, 0.43, 3.50, 121), "Si": (1.9, 8.15, 1.39, 4.15, 111),
    "P": (2.19, 10.49, 0.75, 4.80, 107), "S": (2.58, 10.36, 2.08, 5.45, 105), "Cl": (3.16, 12.97, 3.61, 6.10, 102),
    "K": (0.82, 4.34, 0.50, 2.20, 203), "Ca": (1.0, 6.11, 0.02, 2.85, 176), "Ga": (1.81, 6.00, 0.43, 5.00, 122),
    "Ge": (2.01, 7.90, 1.23, 5.65, 120), "As": (2.18, 9.79, 0.80, 6.30, 119), "Se": (2.55, 9.75, 2.02, 6.95, 120),
    "Br": (2.96, 11.81, 3.36, 7.60, 120), "Rb": (0.82, 4.18, 0.49, 2.20, 220), "Sr": (0.95, 5.69, 0.05, 2.85, 195),
    "In": (1.78, 5.79, 0.30, 5.00, 142), "Sn": (1.96, 7.34, 1.11, 5.65, 139), "Sb": (2.05, 8.61, 1.05, 6.30, 139),
    "Te": (2.1, 9.01, 1.97, 6.95, 138), "I": (2.66, 10.45, 3.06, 7.60, 139), "Cs": (0.79, 3.89, 0.47, 2.20, 244),
}
KE2 = 8.9875517923e9 * 1.602176634e-19 ** 2

mull = {s: (d[0], (d[1] + d[2]) / 2) for s, d in DATA.items()}
force = {s: (d[0], KE2 * d[3] / (d[4] * 1e-12) ** 2 * 1e9) for s, d in DATA.items()}


def fit(points):
    """Least squares y = a + b x, without hydrogen."""
    p = [v for s, v in points.items() if s != "H"]
    mx, my = sum(v[0] for v in p) / len(p), sum(v[1] for v in p) / len(p)
    b = sum((v[0] - mx) * (v[1] - my) for v in p) / sum((v[0] - mx) ** 2 for v in p)
    return my - b * mx, b


fig = Svg(660, 372)


def panel(points, x0, top, ticks, title, color, labels):
    def x(v):
        return x0 + (v - 0.5) * 71

    def y(v):
        return 318 - 262 * v / top
    for t in ticks:
        fig.line(x(0.5), y(t), x(4.2), y(t), "#ddd6ca", 0.8)
        fig.text(x0 - 6, y(t) + 4.5, str(t), 13, anchor="end")
    for t in (1, 2, 3, 4):
        fig.line(x(t), 318, x(t), 323)
        fig.text(x(t), 337, str(t), 13)
    fig.line(x(0.5), 318, x(4.2), 318)
    fig.line(x(0.5), 318, x(0.5), 56)
    a, b = fit(points)
    lo = max(0.7, (0 - a) / b)
    fig.line(x(lo), y(a + b * lo), x(4.1), y(a + b * 4.1), color, 1.4, "6 4")
    for s, (p, v) in points.items():
        fig.circle(x(p), y(v), 3.4, "none" if s == "H" else color, color)
    for s, dx, dy in labels:
        fig.text(x(points[s][0]) + dx, y(points[s][1]) + dy, s, 13)
    fig.text(x0 - 26, 28, title, 14, color, anchor="start", weight="bold")
    fig.text(x(2.35), 358, "Pauling electronegativity", 13)


panel(mull, 40, 12, (0, 2, 4, 6, 8, 10, 12), "Mulliken: (I + A)/2, in eV", BLUE,
      [("H", 0, -9), ("F", -12, 2), ("Cl", -12, 0), ("O", 11, 13), ("Br", 2, 19), ("I", -9, -6), ("C", -10, -4),
       ("B", 8, 15), ("Al", -4, 18), ("Li", 11, -3), ("Cs", -4, 18)])
panel(force, 384, 400, (0, 100, 200, 300, 400), "Allred-Rochow: force, in nN", RED,
      [("H", 0, -9), ("F", -12, 2), ("Cl", 12, 13), ("O", -11, 0), ("C", -10, -4), ("Al", 2, 18),
       ("Li", 0, -9), ("I", 6, 17)])
if __name__ == "__main__":
    print("fits (intercept, slope):", fit(mull), fit(force))
    fig.save(__file__)
