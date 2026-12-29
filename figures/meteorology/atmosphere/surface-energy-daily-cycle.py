"""Idealised daily cycle of the surface energy balance over moist grassland on a clear day:
net radiation and its split into latent, sensible and ground heat fluxes (illustrative model,
peak net radiation 500 W/m2, ground flux 10 % of net radiation, daytime Bowen ratio 0.3).
Used by the page meteorology/atmosphere/surface-energy-balance."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, save

t = np.linspace(0, 24, 49)
day = np.clip(np.sin(np.pi * (t - 6) / 12), 0, None)
Rn = 560 * day - 60                      # W/m2; -60 at night
G = 0.1 * Rn
beta = np.where(Rn > 0, 0.3, 0.0)
LE = np.where(Rn > 0, (Rn - G) / (1 + beta), 0.0)
H = Rn - G - LE
fig, ax = plt.subplots(figsize=(6.4, 3.6))
ax.axhline(0, color=INK, lw=0.8)
ax.plot(t, Rn, color=INK, lw=2.2)
ax.plot(t, LE, color=BLUE, lw=2, ls="--")
ax.plot(t, H, color=RED, lw=2, ls="-.")
ax.plot(t, G, color=OCHRE, lw=2, ls=":")
ax.text(12, 525, "net radiation R_n", ha="center", fontsize=12)
ax.text(15.2, 330, "latent LE", fontsize=12, color=BLUE)
ax.annotate("sensible H", xy=(15.5, 70), xytext=(17.2, 190), fontsize=12, color=RED, arrowprops=dict(arrowstyle="-", color=RED, lw=1))
ax.annotate("ground G", xy=(8.5, 30), xytext=(1.0, 130), fontsize=12, color=OCHRE, arrowprops=dict(arrowstyle="-", color=OCHRE, lw=1))
ax.text(1, -110, "night: R_n < 0, air and soil give heat to the surface", fontsize=12)
ax.set_xlim(0, 24); ax.set_ylim(-150, 580)
ax.set_xticks([0, 6, 12, 18, 24]); ax.set_yticks([0, 200, 400])
ax.set_xlabel("local solar time (h)"); ax.set_ylabel("flux (W/m²)")
fig.tight_layout()
save(fig)
