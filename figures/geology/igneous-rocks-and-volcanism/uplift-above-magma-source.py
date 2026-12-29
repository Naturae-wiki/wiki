"""Ground uplift above a small swelling magma body (Mogi model), for two depths and the same added volume."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

DV, NU = 1e7, 0.25
r = np.linspace(-15, 15, 61)
fig, (ax, bx) = plt.subplots(2, 1, figsize=(6.6, 5.2), sharex=True, layout="constrained",
                             gridspec_kw=dict(height_ratios=[1.35, 1]))
for d, c, ls, mk in ((4, RED, "-", "o"), (8, BLUE, "--", "s")):
    u = (1 - NU) * DV / np.pi * d * 1e3 / ((r * 1e3) ** 2 + (d * 1e3) ** 2) ** 1.5 * 100
    ax.plot(r, u, color=c, ls=ls, lw=2)
    bx.plot(0, d, mk, color=c, ms=13)
    bx.text(1.0, d, f"source at {d} km", color=c, fontsize=10, va="center")
ax.text(2.7, 10.5, "4 km deep", color=RED, fontsize=10)
ax.text(6.6, 2.7, "8 km deep", color=BLUE, fontsize=10)
ax.set(ylabel="Uplift (cm)", ylim=(0, 16), xlim=(-15, 15))
ax.set_yticks([0, 5, 10, 15])
bx.axhline(0, color=INK, lw=1.5)
bx.axhspan(0, 10, color="#d8d0c2", alpha=0.6, lw=0)
bx.set(ylim=(10, -0.6), ylabel="Depth (km)", xlabel="Horizontal distance (km)", xticks=[-10, 0, 10])
bx.set_yticks([0, 5, 10])
save(fig)
