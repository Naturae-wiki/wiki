"""First ionisation energy (eV) and covalent radius (pm) of the elements H to Ba against proton number.

Data: Python package mendeleev 1.4 (measured ionisation energies; covalent radii of Cordero et al.).
Used by general-chemistry/atoms-and-amounts/periodic-trends.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

I1 = [13.6, 24.59, 5.39, 9.32, 8.3, 11.26, 14.53, 13.62, 17.42, 21.56, 5.14, 7.65, 5.99, 8.15, 10.49, 10.36, 12.97,
      15.76, 4.34, 6.11, 6.56, 6.83, 6.75, 6.77, 7.43, 7.9, 7.88, 7.64, 7.73, 9.39, 6.0, 7.9, 9.79, 9.75, 11.81, 14.0,
      4.18, 5.69, 6.22, 6.63, 6.76, 7.09, 7.12, 7.36, 7.46, 8.34, 7.58, 8.99, 5.79, 7.34, 8.61, 9.01, 10.45, 12.13,
      3.89, 5.21]
R = [31, 28, 128, 96, 84, 73, 71, 66, 57, 58, 166, 141, 121, 111, 107, 105, 102, 106, 203, 176, 170, 160, 153, 139,
     150, 142, 138, 124, 132, 122, 122, 120, 119, 120, 120, 116, 220, 195, 190, 175, 164, 154, 147, 146, 142, 139, 145,
     144, 142, 139, 139, 138, 139, 140, 244, 215]
NOBLE = (2, 10, 18, 36, 54)

fig = Svg(660, 500)


def x(z):
    return 58 + (z - 1) * 10.6


def panel(data, y0, height, top, ticks, title, color, labels):
    def y(v):
        return y0 - height * v / top
    for t in ticks:
        fig.line(x(0.3), y(t), x(56.6), y(t), "#ddd6ca", 0.8)
        fig.text(46, y(t) + 4.5, str(t), 13, anchor="end")
    for z in NOBLE:
        fig.line(x(z + 0.5), y0, x(z + 0.5), y0 - height, "#8d857a", 1, "3 4")
    fig.line(x(0.3), y0, x(56.6), y0, INK, 1.4)
    fig.path([(x(i + 1), y(v)) for i, v in enumerate(data)], color, 1.6)
    dots = "".join(f"M{x(i + 1):.1f} {y(v):.1f}h0" for i, v in enumerate(data))
    fig.raw(f'<path d="{dots}" stroke="{color}" stroke-width="5" stroke-linecap="round"/>')
    for s, z, dx, dy in labels:
        fig.text(x(z) + dx, y(data[z - 1]) + dy, s, 13)
    fig.text(x(0.3), y0 - height - 10, title, 14, color, anchor="start", weight="bold")


panel(I1, 235, 195, 26, (0, 5, 10, 15, 20, 25), "First ionisation energy (eV)", BLUE,
      [("He", 2, 14, 4), ("Ne", 10, -5, -8), ("Ar", 18, -4, -8), ("Kr", 36, -4, -8), ("Xe", 54, -5, -8), ("H", 1, 3, 18),
       ("Li", 3, 5, 17), ("Na", 11, 8, 17), ("K", 19, 6, 17), ("Rb", 37, 8, 17), ("Cs", 55, 9, 17),
       ("Be", 4, -5, -8), ("B", 5, 5, 16), ("N", 7, -4, -8), ("O", 8, 6, 16), ("Zn", 30, 0, -8), ("Ga", 31, 6, 17)])
panel(R, 460, 180, 260, (0, 50, 100, 150, 200, 250), "Covalent radius (pm)", RED,
      [("Li", 3, 5, -8), ("Na", 11, 8, -8), ("K", 19, 6, -8), ("Rb", 37, 8, -8), ("Cs", 55, 10, -8), ("H", 1, 1, 17),
       ("F", 9, -2, 17), ("Cl", 17, 0, 17), ("Br", 35, 0, 17), ("I", 53, 0, 17), ("Al", 13, -4, 17), ("Ga", 31, 0, 17)])
for z in (1, 10, 20, 30, 40, 50):
    fig.text(x(z), 476, str(z), 13)
fig.text(x(28), 494, "Proton number Z (dashed lines: end of a period)", 13)
fig.save(__file__)
