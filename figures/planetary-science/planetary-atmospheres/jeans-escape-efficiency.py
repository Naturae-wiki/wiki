"""Jeans escape efficiency against exobase temperature, for hydrogen, deuterium and helium at Earth.

Computed from the Jeans formula: escaping flux divided by n v0 equals (1 + lambda) exp(-lambda) / (2 sqrt(pi)),
with lambda = G M m / (k T r) at an exobase 500 km above Earth's equatorial radius. Small changes in
temperature or mass change the flux by orders of magnitude.
Used by content/planetary-science/planetary-atmospheres/atmospheric-escape.md.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, save

G, k, u = 6.674e-11, 1.381e-23, 1.661e-27
M, r = 5.974e24, 6878e3
T = np.linspace(500, 2000, 16)
fig, ax = plt.subplots(figsize=(6.4, 3.8))
for name, A, col, ls, ty in (("hydrogen", 1, RED, "-", 12), ("deuterium", 2, BLUE, "--", 1 / 300),
                             ("helium", 4, GREEN, ":", 1 / 3000)):
    lam = G * M * A * u / (k * T * r)
    ax.plot(T, (1 + lam) * np.exp(-lam) / (2 * np.sqrt(np.pi)), ls, color=col, lw=2.2)
    xt = 1000 if A == 2 else 1500
    lam1 = G * M * A * u / (k * xt * r)
    ax.text(xt, (1 + lam1) * np.exp(-lam1) / (2 * np.sqrt(np.pi)) * ty, name, color=col, fontsize=12)
ax.set_yscale("log"); ax.minorticks_off()
ax.set_yticks([1e-25, 1e-20, 1e-15, 1e-10, 1e-5, 1])
ax.set_ylim(1e-27, 1)
ax.set_xlabel("exobase temperature (K)")
ax.set_ylabel("escape flux / (n v0)")
save(fig)
