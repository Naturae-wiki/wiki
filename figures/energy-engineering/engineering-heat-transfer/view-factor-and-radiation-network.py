import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

fig, (a, b) = plt.subplots(1, 2, figsize=(9.6, 3.8), gridspec_kw=dict(width_ratios=[1, 1.35]))

# View factor between equal coaxial parallel discs of radius r at distance L
s = np.linspace(0, 5, 41)
X = 2 + s**2
a.plot(s, (X - np.sqrt(X**2 - 4)) / 2, color=INK, lw=2.2)
u = np.linspace(1, 5, 30)
a.plot(u, 1 / u**2, color=BLUE, ls="--", lw=1.8)
a.text(1.75, 0.42, "far limit (r/L)²", color=BLUE)
a.text(0.3, 0.3, "exact", color=INK)
a.plot([1], [(3 - 5**0.5) / 2], "o", color=RED)
a.set(xlim=(0, 5), ylim=(0, 1.05), xlabel="distance / radius, L/r", ylabel="view factor")
a.set_xticks(range(6))
a.set_yticks([0, 0.5, 1])

# Network for two grey surfaces
b.set(xlim=(-0.6, 9.6), ylim=(-2.2, 2.2))
b.axis("off")
for x0, c, lab in [(0, RED, r"$\frac{1-e_1}{A_1e_1}$"), (3, INK, r"$\frac{1}{A_1F_{12}}$"), (6, BLUE, r"$\frac{1-e_2}{A_2e_2}$")]:
    zx = x0 + np.array([0, .75, .875, 1.125, 1.375, 1.625, 1.875, 2.125, 2.25, 3])
    zy = [0, 0, .3, -.3, .3, -.3, .3, -.3, 0, 0]
    b.plot(zx, zy, color=c, lw=1.8)
    b.text(x0 + 1.5, 0.95, lab, color=c, ha="center", va="center", fontsize=17)
for x0, lab in [(0, r"$\sigma T_1^4$"), (3, r"$J_1$"), (6, r"$J_2$"), (9, r"$\sigma T_2^4$")]:
    b.plot([x0], [0], "o", color=INK, ms=6)
    b.text(x0, -0.75, lab, ha="center", va="center", fontsize=13)
for x0, t in [(1.5, "surface 1"), (4.5, "space"), (7.5, "surface 2")]:
    b.text(x0, -1.5, t, ha="center", va="center")
fig.tight_layout()
save(fig)
