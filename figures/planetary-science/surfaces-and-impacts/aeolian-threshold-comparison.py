"""Threshold friction speed for lifting sand and the grain drag length (which sets the smallest dune
size) on Mars, Venus and Titan, relative to Earth for grains of the same diameter, computed from
surface pressure, temperature, gravity and grain density. Used by
planetary-science/surfaces-and-impacts/aeolian-processes-on-planets."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

plt.rcParams["svg.fonttype"] = "none"
R = 8.314
w = {"Earth": (1.013e5, 288, 0.029, 9.81, 2650), "Mars": (700, 210, 0.044, 3.73, 2650),
     "Venus": (9.0e6, 735, 0.044, 8.83, 2650), "Titan": (1.6e5, 94, 0.028, 1.35, 1000)}
names, u, L = [], [], []
for k, (p, T, M, g, rp) in w.items():
    ra = p * M / (R * T)
    names.append(k); u.append(np.sqrt((rp - ra) * g / ra)); L.append(rp / ra)
u = np.array(u) / u[0]; L = np.array(L) / L[0]
fig, axs = plt.subplots(1, 2, figsize=(6.6, 3.0), sharey=True)
y = np.arange(len(names))[::-1]
for ax, v, col, title in [(axs[0], u, BLUE, "threshold friction speed"), (axs[1], L, RED, "drag length, dune size")]:
    ax.barh(y, v, color=col, height=0.55, left=0)
    ax.set_xscale("log"); ax.set_xlim(0.01, 300)
    ax.axvline(1, color=INK, lw=0.8)
    ax.set_title(title, fontsize=12)
    ax.set_xlabel("relative to Earth")
    for yi, vi in zip(y, v):
        ax.text(vi * 1.3, yi, f"{vi:.2g}", va="center", fontsize=11)
axs[0].set_yticks(y); axs[0].set_yticklabels(names)
fig.tight_layout()
save(fig)
