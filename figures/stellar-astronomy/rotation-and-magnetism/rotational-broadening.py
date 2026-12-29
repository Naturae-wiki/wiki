"""Rotational broadening of a narrow absorption line at 500 nm: an intrinsic Gaussian line of
0.01 nm width convolved with the classical rotation kernel (linear limb darkening, epsilon = 0.6)
for v sin i = 2, 20 and 100 km/s, all with the same equivalent width.
Used by content/stellar-astronomy/rotation-and-magnetism/stellar-rotation.md."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, OCHRE, save

lam0, c, eps = 500.0, 2.998e5, 0.6
x = np.linspace(-0.25, 0.25, 501)                     # nm
dx = x[1] - x[0]
intr = np.exp(-0.5 * (x / 0.01) ** 2)
intr /= intr.sum() * dx                               # unit area
fig, ax = plt.subplots(figsize=(6.4, 3.6))
for v, col, ls in [(2, INK, "-"), (20, OCHRE, "--"), (100, BLUE, ":")]:
    dl = lam0 * v / c                                  # maximum Doppler shift in nm
    u = np.clip(x / dl, -1, 1)
    G = np.where(np.abs(x) < dl, 2 * (1 - eps) * np.sqrt(1 - u**2) + np.pi * eps / 2 * (1 - u**2), 0)
    if G.sum() == 0:
        G = np.zeros_like(x); G[len(x) // 2] = 1
    G /= G.sum() * dx
    prof = np.convolve(intr, G, mode="same") * dx
    ax.plot(x, 1 - 0.008 * prof, color=col, ls=ls, lw=2, label=f"v sin i = {v} km/s")
ax.set_xlim(-0.25, 0.25)
ax.set_ylim(0.6, 1.12)
ax.set_xticks([-0.2, -0.1, 0, 0.1, 0.2])
ax.set_yticks([0.6, 0.8, 1.0])
ax.set_xlabel("distance from line centre at 500 nm (nm)")
ax.set_ylabel("relative flux")
ax.legend(loc="lower right", fontsize=11, frameon=False)
save(fig)
