"""Left: gas volume fraction of rising silicic magma. Right: the volcanic explosivity index."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, OCHRE, save

RHO, T, R, S, G = 2300, 1123, 461.5, 4.1e-6, 9.81
z = np.logspace(0.7, 4, 28)


def phi(z, n0):
    p = 1e5 + RHO * G * z
    n = np.maximum(n0 - S * np.sqrt(p), 0)
    v = n / (1 - n) * RHO * R * T / p
    return v / (1 + v)


fig, (ax, bx) = plt.subplots(1, 2, figsize=(8.6, 4.4), layout="constrained")
for n0, c, ls, xy in ((0.005, BLUE, ":", (0.25, 14)), (0.02, OCHRE, "--", (0.13, 330)), (0.04, RED, "-", (0.5, 1700))):
    ax.plot(phi(z, n0), z, color=c, ls=ls, lw=2)
    ax.text(*xy, f"{100 * n0:g} %", color=c, fontsize=10, ha="center")
ax.axvline(0.75, color=INK, lw=1)
ax.text(0.73, 5000, "break-up", fontsize=9.5, ha="right", va="center")
ax.set_yscale("log")
ax.set(xlim=(0, 1), ylim=(1e4, 5), xlabel="Gas, share of volume", ylabel="Depth (m)", xticks=[0, 0.5, 1])
ax.set_yticks([10, 100, 1000, 10000], ["10", "100", "1000", "10 000"])
ax.minorticks_off()

vei = np.arange(1, 9)
v = np.array([1e-5, 1e-3, 1e-2, 1e-1, 1, 10, 100, 1000])
bx.bar(vei, v - 1e-6, bottom=1e-6, width=0.7, color="#c9bfae", edgecolor=INK, lw=0.8)
bx.set_yscale("log")
bx.set(ylim=(1e-6, 1e4), xlabel="VEI", ylabel="Smallest volume (km³)", xticks=vei)
bx.set_yticks([1e-5, 1e-3, 1e-1, 10, 1000], ["10⁻⁵", "0.001", "0.1", "10", "1000"])
bx.minorticks_off()
for x, s in ((5, "St Helens"), (6, "Pinatubo"), (7, "Tambora"), (8, "Toba")):
    bx.text(x, v[x - 1] / 2, s, rotation=90, fontsize=9, ha="center", va="top")
save(fig)
