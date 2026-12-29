"""Abundances in the solar photosphere against CI chondrites, page
solar-physics/solar-atmosphere/solar-chemical-abundances.

Values A = 12 + log10(N/N_H) from Table 1 of Bergemann, Lodders and Palme (2025),
arXiv 2503.05402 (CC BY 4.0).
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

# element: (photosphere, CI chondrites)
A = {"Li": (1.04, 3.30), "C": (8.51, 7.47), "N": (7.94, 6.12), "O": (8.76, 8.44), "Na": (6.29, 6.31),
     "Mg": (7.58, 7.57), "Al": (6.43, 6.47), "Si": (7.56, 7.55), "P": (5.44, 5.48), "S": (7.16, 7.18),
     "K": (5.09, 5.12), "Ca": (6.35, 6.33), "Sc": (3.13, 3.08), "Ti": (4.97, 4.94), "V": (3.89, 3.99),
     "Cr": (5.74, 5.67), "Mn": (5.52, 5.52), "Fe": (7.51, 7.49), "Co": (4.95, 4.91), "Ni": (6.24, 6.25),
     "Cu": (4.24, 4.29), "Zn": (4.55, 4.65), "Sr": (2.93, 2.93), "Zr": (2.68, 2.57), "Ba": (2.27, 2.22),
     "La": (1.10, 1.22), "Eu": (0.57, 0.57)}
out = ("Li", "C", "N", "O")
fig, ax = plt.subplots(figsize=(5.6, 5.0))
ax.plot([0, 9.3], [0, 9.3], "--", color=INK, lw=1.2)
for k, (s, m) in A.items():
    ax.plot(m, s, "s" if k in out else "o", color=RED if k in out else BLUE, ms=6, mfc=RED if k in out else "white", mew=1.4)
for k, dx, dy, ha in [("Li", 9, -4, "left"), ("C", -9, -3, "right"), ("N", -9, -3, "right"), ("O", -8, 3, "right"),
                      ("Fe", 9, -8, "left"), ("Ca", 9, -8, "left"), ("Ti", 9, -8, "left"), ("Sr", 9, -8, "left"),
                      ("Eu", 9, -8, "left")]:
    ax.annotate(k, (A[k][1], A[k][0]), (dx, dy), textcoords="offset points", fontsize=11, ha=ha)
ax.text(5.6, 1.6, "circles: retained\nin the meteorites\nsquares: depleted in the\nmeteorites (C, N, O)\nor in the Sun (Li)", fontsize=11, va="center")
ax.set(xlim=(0, 9.3), ylim=(0, 9.3), xlabel="A in CI chondrites", ylabel="A in the solar photosphere", xticks=[0, 3, 6, 9], yticks=[0, 3, 6, 9])
d = [abs(s - m) for k, (s, m) in A.items() if k not in out]
print(len(d), max(d), np.mean(d))
save(fig)
