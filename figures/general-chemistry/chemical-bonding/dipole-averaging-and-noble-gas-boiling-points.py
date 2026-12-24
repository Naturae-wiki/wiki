"""Left: energy of two HCl molecules (dipole 1.08 D) against distance: fixed head to tail, exact thermal
average over orientations at 298 K, and the high-temperature (Keesom) formula. Right: boiling points of the
noble gases against polarisability volume (values from the mendeleev data package).
Used by content/general-chemistry/chemical-bonding/intermolecular-forces.md"""
import sys
from math import cos, exp, pi, sqrt
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN

K_E, KT, NA = 8.9875518e9, 1.380649e-23 * 298.15, 6.02214076e23
MU = 1.08 * 3.33564e-30


def u0(r):
    """mu^2/(4 pi eps0 r^3) in units of kT, r in pm."""
    return K_E * MU ** 2 / (r * 1e-12) ** 3 / KT


N = 16
CS = [-1 + (2 * i + 1) / N for i in range(N)]
G = [sqrt((1 - a * a) * (1 - b * b)) * cos(2 * pi * (k + 0.5) / N) - 2 * a * b
     for a in CS for b in CS for k in range(N // 2)]


def average(x):
    w = [exp(-x * g) for g in G]
    return x * sum(a * g for a, g in zip(w, G)) / sum(w)


UNIT = KT * NA / 1e3
fig = Svg(660, 330, font=13)
X = lambda r: 60 + (r - 300) / 500 * 245
Y = lambda e: 50 - e * 42
fig.text(182, 20, "Two polar molecules (HCl)", weight="bold")
for r in range(300, 801, 100):
    fig.line(X(r), 280, X(r), 285)
    fig.text(X(r), 300, str(r))
for e in range(0, -6, -1):
    fig.line(55, Y(e), 60, Y(e))
    fig.text(50, Y(e) + 4.5, str(e).replace("-", "−"), anchor="end")
fig.line(60, 40, 60, 280)
fig.line(60, 280, 305, 280)
fig.line(60, Y(0), 305, Y(0), width=0.8, dash="2 3")
fig.text(182, 320, "distance / pm")
fig.raw('<text x="18" y="160" font-size="13" text-anchor="middle" fill="#2b2724" transform="rotate(-90 18 160)">energy / (kJ/mol)</text>')
rs = [300 + 500 * i / 70 for i in range(71)]
fig.path([(X(r), Y(-2 * u0(r) * UNIT)) for r in rs], BLUE)
fig.path([(X(r), Y(average(u0(r)) * UNIT)) for r in rs], RED)
fig.path([(X(r), Y(-2 / 3 * u0(r) ** 2 * UNIT)) for r in rs], INK, 1.5, dash="5 4")
fig.text(128, 190, "fixed head to tail, 1/r^3", color=BLUE, anchor="start")
fig.line(98, 186, 124, 186, BLUE, 2)
fig.text(128, 212, "tumbling at 298 K, exact", color=RED, anchor="start")
fig.line(98, 208, 124, 208, RED, 2)
fig.text(128, 234, "tumbling, 1/r^6 formula", anchor="start")
fig.line(98, 230, 124, 230, INK, 1.5, dash="5 4")

GAS = [("He", 1.384, 4.2), ("Ne", 2.661, 27.1), ("Ar", 11.08, 87.3), ("Kr", 16.78, 119.7), ("Xe", 27.32, 165.1)]
A0 = 0.529177 ** 3
P = lambda a: 400 + a * 50
Q = lambda t: 280 - t * 1.3
fig.text(520, 20, "Noble gases", weight="bold")
fig.line(400, 40, 400, 280)
fig.line(400, 280, 640, 280)
for a in range(5):
    fig.line(P(a), 280, P(a), 285)
    fig.text(P(a), 300, str(a))
for t in range(0, 181, 60):
    fig.line(395, Q(t), 400, Q(t))
    fig.text(390, Q(t) + 4.5, str(t), anchor="end")
fig.text(520, 320, "polarisability volume / 10^{−30} m^3")
fig.raw('<text x="352" y="160" font-size="13" text-anchor="middle" fill="#2b2724" transform="rotate(-90 352 160)">boiling point / K</text>')
fig.path([(P(a * A0), Q(t)) for _, a, t in GAS], GREEN, 1.2, dash="3 3")
for s, a, t in GAS:
    fig.circle(P(a * A0), Q(t), 4.5, fill=GREEN, stroke=INK, width=1)
    fig.text(P(a * A0) + 9, Q(t) + 14 if s != "He" else Q(t) - 2, s, anchor="start")
fig.save(__file__)
if __name__ == "__main__":
    for r in (300, 400, 500):
        print(r, -2 * u0(r) * UNIT, average(u0(r)) * UNIT, -2 / 3 * u0(r) ** 2 * UNIT, file=sys.stderr)
