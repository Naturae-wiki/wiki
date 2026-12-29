import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, arrow, bare, save

# Left: strain energy and complementary energy of a stiffening bar, P = d + 1.2 d^3 (arbitrary units).
# Right: terms N n L / (EA) of the unit-load sum for joint C of the four-panel truss, EA = 210 MN.
fig, (a, b) = plt.subplots(1, 2, figsize=(9.2, 3.9), gridspec_kw=dict(width_ratios=[1, 1.35], wspace=.72))
d = np.linspace(0, 1, 25)
P = d + 1.2 * d**3
a.fill_between(d, 0, P, color=BLUE, alpha=.22, lw=0)
a.fill_between(d, P, P[-1], facecolor="none", edgecolor=RED, hatch="//", lw=0, alpha=.6)
a.plot(d, P, color=INK, lw=2)
a.plot([0, 1, 1], [P[-1], P[-1], 0], color=INK, lw=.8, ls=":")
box = dict(fc="white", ec="none", pad=1.5)
a.text(.7, .4, "$U$", ha="center", va="center", fontsize=14, bbox=box)
a.text(.33, 1.5, "$U^*$", ha="center", va="center", fontsize=14, bbox=box)
a.set(xlim=(0, 1.12), ylim=(0, 2.4), xticks=[], yticks=[], xlabel="displacement", ylabel="load")

rows = [("bottom chord (4 bars)", 45, .375, 3, 4), ("top chord (2 bars)", -60, -.75, 3, 2),
        ("end diagonals (2)", -75, -.625, 5, 2), ("inner diagonals (2)", 25, .625, 5, 2), ("verticals (3)", 40, 0, 4, 3)]
tot = 0
for i, (name, N, n, L, k) in enumerate(rows):
    v = k * N * n * L / 210
    tot += v
    b.barh(-i, v, color=BLUE if N > 0 else RED, height=.6, hatch="" if N > 0 else "//", edgecolor="white")
    b.text(v + .06, -i, f"{v:.2f}", va="center")
print(tot)
b.set(yticks=[-i for i in range(5)], yticklabels=[r[0] for r in rows], xlim=(0, 2.75), xticks=[0, 1, 2],
      xlabel="contribution to deflection of C (mm)")
save(fig)
