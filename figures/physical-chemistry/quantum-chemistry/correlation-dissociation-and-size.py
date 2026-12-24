"""Left: energy of H2 against distance in the 6-31G basis: Hartree-Fock, second-order perturbation
theory and full configuration interaction (own integral code; energies in hartree, distances in bohr).
Right: share of the correlation energy found by CI with double excitations for n distant H2 molecules
in the STO-3G basis, from E = D/2 - sqrt(D^2/4 + n K^2). Used by
physical-chemistry/quantum-chemistry/electron-correlation-methods.
"""
import sys
from math import sqrt
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN

# (R, Hartree-Fock, MP2, full CI)
DATA = [(0.8, -0.972, -0.9857, -0.9902), (0.9, -1.037, -1.0514, -1.0564), (1, -1.0785, -1.0935, -1.099), (1.1, -1.1041, -1.1197, -1.1256),
       (1.2, -1.1186, -1.1348, -1.1413), (1.3, -1.1254, -1.1422, -1.1492), (1.4, -1.1267, -1.1441, -1.1517), (1.5, -1.1242, -1.1422, -1.1504),
       (1.6, -1.1189, -1.1375, -1.1464), (1.8, -1.1032, -1.123, -1.1337), (2, -1.0838, -1.105, -1.1178), (2.25, -1.0576, -1.0809, -1.097),
       (2.5, -1.0313, -1.057, -1.0773), (2.75, -1.0058, -1.0344, -1.0597), (3, -0.9817, -1.0137, -1.0447), (3.5, -0.9379, -0.9784, -1.0226),
       (4, -0.9006, -0.9517, -1.0095), (4.5, -0.8692, -0.9335, -1.0026), (5, -0.8432, -0.9232, -0.9993), (5.5, -0.8219, -0.9198, -0.9978),
       (6, -0.8046, -0.9223, -0.9971), (6.5, -0.7907, -0.9297, -0.9967), (7, -0.7797, -0.9407, -0.9966), (7.5, -0.7711, -0.9543, -0.9965),
       (8, -0.7643, -0.9696, -0.9965), (8.5, -0.7589, -0.986, -0.9965), (9, -0.7546, -1.003, -0.9965), (9.5, -0.7511, -1.0203, -0.9965),
       (10, -0.7481, -1.0379, -0.9965), (11, -0.7432, -1.0735, -0.9965), (12, -0.7394, -1.1097, -0.9965)]
D, K = 1.57729, 0.18126

fig = Svg(660, 340)
X, Y = lambda r: 62 + 28 * r, lambda e: 50 + (-0.70 - e) / 0.5 * 240
fig.text(230, 22, "Stretching H_2", weight="bold")
fig.line(X(0), Y(-1.2), X(12), Y(-1.2))
fig.line(X(0), Y(-1.2), X(0), Y(-0.7))
for r in range(0, 13, 2):
    fig.line(X(r), Y(-1.2), X(r), Y(-1.2) + 5)
    fig.text(X(r), Y(-1.2) + 20, str(r), 13)
for k in range(6):
    e = -1.2 + 0.1 * k
    fig.line(X(0) - 5, Y(e), X(0), Y(e))
    fig.text(X(0) - 8, Y(e) + 5, f"{e:.1f}".replace("-", "−"), 13, anchor="end")
fig.text(230, 330, "distance in bohr; energy in hartree", 13)
fig.line(X(0), Y(-0.9965), X(12), Y(-0.9965), INK, 1, "2 5")
for j, col, dash in ((1, RED, "8 4"), (2, BLUE, "2 4"), (3, INK, None)):
    fig.path([(X(d[0]), Y(d[j])) for d in DATA if d[j] < -0.7], col, 2.2, dash)
fig.text(X(6.6), Y(-0.765), "Hartree-Fock", 13, RED, "end")
fig.text(X(9.3), Y(-0.90), "perturbation, 2nd order", 13, BLUE, "middle", box=True)
fig.text(X(5.2), Y(-1.06), "full CI", 13, INK, "start")

U, V = lambda n: 460 + 1.8 * n, lambda f: 290 - 220 * f
fig.text(550, 22, "n distant H_2 molecules", weight="bold")
fig.line(U(0), V(0), U(100), V(0))
fig.line(U(0), V(0), U(0), V(1.05))
for n in (1, 50, 100):
    fig.line(U(n), V(0), U(n), V(0) + 5)
    fig.text(U(n), V(0) + 20, str(n), 13)
for f in (0, 0.5, 1):
    fig.line(U(0) - 5, V(f), U(0), V(f))
    fig.text(U(0) - 8, V(f) + 5, f"{f:g}", 13, anchor="end")
e1 = D / 2 - sqrt(D * D / 4 + K * K)
fig.line(U(1), V(1), U(100), V(1), INK, 2.2)
fig.path([(U(n), V((D / 2 - sqrt(D * D / 4 + n * K * K)) / n / e1)) for n in range(1, 101, 3)], RED, 2.2, "8 4")
fig.text(U(52), V(1) - 9, "coupled cluster", 13)
fig.text(U(40), V(0.55), "CI, doubles only", 13, RED)
fig.text(550, 330, "n (vertical: share of E_c recovered)", 13)
fig.save(__file__)
