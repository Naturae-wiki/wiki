"""Z-scheme of oxygenic photosynthesis: potentials at pH 7 of the main carriers; the potentials of
the excited reaction centres are computed as E(ground) - hc/(lambda e) for 680 and 700 nm.

Used by content/biochemistry/metabolism/photosynthesis.md
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, OCHRE

HC_E = 6.62607015e-34 * 299792458 / 1.602176634e-19  # V m


def ex(e, nm):
    return e - HC_E / (nm * 1e-9)


E680, E700 = 1.2, 0.45
S680, S700 = ex(E680, 680), ex(E700, 700)
print(f"P680* {S680:.2f} V, P700* {S700:.2f} V")
fig = Svg(660, 452)


def y(e):
    return 60 + (e + 1.5) * 125


fig.text(20, 24, "E°′ / V (pH 7), more positive downwards", 14, anchor="start")
fig.line(62, y(-1.5), 62, y(1.4))
for e in (-1.5, -1, -0.5, 0, 0.5, 1):
    fig.line(57, y(e), 62, y(e))
    fig.text(53, y(e) + 5, (f"{e:+.1f}" if e else "0").replace("-", "−"), 13, anchor="end")


def level(x, w, e, name, above=False, color=BLUE):
    fig.line(x, y(e), x + w, y(e), color, 3)
    fig.text(x + w / 2, y(e) + (-8 if above else 18), name, 14, color, weight="bold")


level(80, 60, 0.815, "H_2O/O_2", True)
level(170, 60, E680, "P680")
level(170, 60, S680, "P680*", True, RED)
level(255, 60, 0.1, "PQ")
level(345, 50, 0.37, "PC")
level(420, 60, E700, "P700")
level(420, 60, S700, "P700*", True, RED)
level(505, 40, -0.42, "Fd")
level(575, 70, -0.32, "NADPH")
for x, a, b, t in ((200, E680, S680, "680 nm"), (450, E700, S700, "700 nm")):
    fig.arrow(x, y(a) - 3, x, y(b) + 4, OCHRE, 3, "7 4")
    fig.text(x - 7, y((a + b) / 2) + 40, t, 13, OCHRE, "end")
    fig.text(x - 7, y((a + b) / 2) + 24, "photon", 13, OCHRE, "end")
fig.arrow(142, y(0.815) + 3, 168, y(E680) - 4, INK)
fig.arrow(232, y(S680) + 2, 270, y(0.1) - 5, INK)
fig.arrow(317, y(0.1) + 1, 346, y(0.37) - 5, INK)
fig.text(334, y(0.1) - 12, "cytochrome b_6f", 13, INK, "start")
fig.arrow(397, y(0.37) + 1, 418, y(E700) - 1, INK)
fig.arrow(482, y(S700) + 2, 516, y(-0.42) - 5, INK)
fig.arrow(547, y(-0.42) + 1, 573, y(-0.32) - 1, INK)
fig.text(200, 438, "photosystem II", 14)
fig.text(450, 340, "photosystem I", 14)
fig.save(__file__)
