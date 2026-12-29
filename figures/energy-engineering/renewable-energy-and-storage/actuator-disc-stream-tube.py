import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

# Actuator disc at the Betz point, a = 1/3: speeds v, 2v/3, v/3; tube areas scale as 1/speed
fig, (a1, a2) = plt.subplots(2, 1, figsize=(7.6, 5.6), height_ratios=[1.35, 1], sharex=True)
x = np.linspace(-3, 3, 61)
u = 1 - (1 / 3) * (1 + x / np.sqrt(1 + x**2))
r = np.sqrt((2 / 3) / u)
a1.plot(x, r, color=INK)
a1.plot(x, -r, color=INK)
a1.fill_between(x, -r, r, color=BLUE, alpha=0.10, lw=0)
a1.plot([0, 0], [-1, 1], color=RED, lw=4)
a1.text(0.1, 0.55, "rotor disc", color=RED, fontsize=10)
for xs, sp, t in ((-2.9, 1.0, "$v$"), (-0.75, 0.667, "$v(1-a)$"), (1.7, 0.333, "$v(1-2a)$")):
    arrow(a1, (xs, 0), (sp, 0), color=BLUE)
    a1.text(xs + sp / 2, 0.14, t, ha="center", fontsize=11, color=BLUE)
a1.set(ylim=(-1.6, 1.6), yticks=[])
a1.axis("off")
a2.plot(x, u, color=BLUE, label="axial speed / $v$")
# pressure excess over the dynamic pressure, Bernoulli on each side
up, dn = x <= 0, x >= 0
a2.plot(x[up], 1 - u[up] ** 2, color=RED, ls="--", label=r"$(p - p_0)/\frac{1}{2}\rho v^2$")
a2.plot(x[dn], (1 / 9) - u[dn] ** 2, color=RED, ls="--")
a2.plot([0, 0], [1 - 4 / 9, 1 / 9 - 4 / 9], color=RED, lw=0.9, ls=":")
a2.axhline(0, color=INK, lw=0.7)
a2.set(xlim=(-3, 3), ylim=(-0.45, 1.1), yticks=[-1 / 3, 0, 1 / 3, 2 / 3, 1], xticks=[-3, -2, -1, 0, 1, 2, 3], xlabel="axial distance / rotor radius")
a2.set_yticklabels(["−1/3", "0", "1/3", "2/3", "1"])
a2.legend(loc="upper right", fontsize=10, frameon=False)
fig.tight_layout()
save(fig)
