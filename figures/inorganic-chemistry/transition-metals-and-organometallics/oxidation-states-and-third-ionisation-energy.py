"""Oxidation states of the first d series (filled: main ones; open: others with a tabulated ionic radius)
above the third ionisation energy, compared with a + b*i and a + b*i + c*k, where k is the number of
parallel-spin partners lost by the electron removed from M2+ (3d^1 ... 3d^10).
Data: package mendeleev 1.4 (NIST ionisation energies, Shannon radii).
Used by content/inorganic-chemistry/transition-metals-and-organometallics/transition-metals.md"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

EL = "Sc Ti V Cr Mn Fe Co Ni Cu Zn".split()
MAIN = [[3], [4], [5], [3, 6], [2, 4, 7], [2, 3], [2, 3], [2], [2], [2]]
OTHER = [[], [2, 3], [2, 3, 4], [2, 4, 5], [3, 5, 6], [4, 6], [4], [3, 4], [1, 3], []]
I3 = [24.757, 27.492, 29.311, 30.959, 33.668, 30.651, 33.500, 35.187, 36.841, 39.723]
A, B, C = 24.960, 1.1886, 0.9501          # least-squares fit of the ten values

fig = Svg(660, 520)
X = lambda i: 95 + i * 58
Yo = lambda n: 210 - 24 * n
for n in range(1, 8):
    fig.line(68, Yo(n), 645, Yo(n), "#d8d0c0", 1)
    fig.text(58, Yo(n) + 5, f"+{n}", 13, anchor="end")
for i, s in enumerate(EL):
    fig.text(X(i), 232, s, 16, weight="bold")
    for n in MAIN[i]:
        fig.circle(X(i), Yo(n), 7, fill=BLUE, stroke=BLUE)
    for n in OTHER[i]:
        fig.circle(X(i), Yo(n), 6, fill="#fbf8f2", stroke=BLUE, width=1.6)
fig.text(330, 18, "Oxidation states: filled, main; open, others", 14)
Y = lambda e: 470 - (e - 24) * 12
fig.line(68, Y(24), 68, Y(41))
for e in range(24, 41, 4):
    fig.line(63, Y(e), 68, Y(e))
    fig.text(58, Y(e) + 5, str(e), 13, anchor="end")
fig.text(76, 268, "Third ionisation energy (eV)", 14, anchor="start")
fig.path([(X(i), Y(A + B * i)) for i in (0, 9)], INK, 1.5, "7 5")
fig.text(X(8) + 8, Y(A + B * 8) + 26, "charge alone", 13, INK)
for i in range(10):
    fig.line(X(i), Y(A + B * i), X(i), Y(I3[i]), RED, 1.4, "2 3")
fig.path([(X(i), Y(I3[i])) for i in range(10)], RED, 2.2)
for i in range(10):
    fig.circle(X(i), Y(I3[i]), 4.5, fill=RED, stroke=RED)
    fig.text(X(i), 490, f"d^{{{i + 1}}}", 14)
    fig.text(X(i), 511, str(i % 5), 14, RED)
fig.text(62, 490, "M^{2+}", 14, anchor="end")
fig.text(62, 511, "lost", 13, RED, "end")
fig.save(__file__)
