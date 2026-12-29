"""Zero-dimensional balance with albedo 0.62 below 250 K, 0.30 above 280 K, linear between;
S = 1361 W/m^2, effective emissivity 0.61. Equilibria found by interpolation."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

T = np.linspace(230, 300, 141)
ain = lambda T: 340.25 * (1 - np.interp(T, [250, 280], [0.62, 0.30]))
out = lambda T: 0.61 * 5.670374e-8 * T**4
t = np.linspace(230, 300, 70001)
f = ain(t) - out(t)
roots = t[:-1][f[:-1] * f[1:] < 0]
print(roots)
fig, ax = plt.subplots(figsize=(6, 4))
ax.plot(T, ain(T), color=RED)
ax.plot(T, out(T), color=BLUE)
for r, fc in zip(roots, (INK, "white", INK)):
    ax.plot(r, out(r), "o", ms=8, mfc=fc, mec=INK, zorder=5)
ax.text(268, 219, "absorbed", color=RED, ha="right")
ax.text(271, 177, "emitted", color=BLUE)
ax.text(240, 137, "frozen\n247 K", ha="center")
ax.text(257, 137, "unstable\n254 K", ha="left", va="center")
ax.text(290, 225, "temperate\n288 K", va="center", ha="left")
ax.set(xlabel="mean surface temperature (K)", ylabel="flux (W/m$^2$)", xlim=(230, 302), ylim=(90, 290))
fig.tight_layout()
save(fig)
