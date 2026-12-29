"""Gaussian cold and warm rings: sea surface, base of the light layer, geostrophic and gradient swirl speed."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

G, GP, H, L, E0 = 9.81, .020, 500., 60e3, .5
f = 2 * 7.2921e-5 * np.sin(np.radians(35))
fig = plt.figure(figsize=(8, 3.6))
gs = fig.add_gridspec(2, 2, height_ratios=[1, 1.8], width_ratios=[1.25, 1])
top, low, sp = fig.add_subplot(gs[0, 0]), fig.add_subplot(gs[1, 0]), fig.add_subplot(gs[:, 1])
x = np.linspace(-200, 200, 81)
for s, c, n in ((-1, BLUE, "cold"), (1, RED, "warm")):
    eta = s * E0 * np.exp(-(x * 1e3)**2 / (2 * L**2))
    top.plot(x, eta, color=c)
    low.plot(x, -(H + G / GP * eta), color=c, label=n)
top.set(ylabel="surface (m)", xlim=(-200, 200), ylim=(-.6, .6), yticks=[-.5, 0, .5])
top.tick_params(labelbottom=False)
low.set(xlabel="distance from the centre (km)", ylabel="layer base (m)", xlim=(-200, 200), ylim=(-800, -200))
low.legend(loc="lower left", fontsize=9, frameon=False)
r = np.linspace(1, 200, 80) * 1e3
vg = G * E0 / (f * L**2) * r * np.exp(-r**2 / (2 * L**2))
cyc = r / 2 * (-f + np.sqrt(f**2 + 4 * f * vg / r))
anti = r / 2 * (f - np.sqrt(f**2 - 4 * f * vg / r))
sp.plot(r / 1e3, cyc, color=BLUE)
sp.plot(r / 1e3, anti, color=RED)
sp.plot(r / 1e3, vg, color=INK, ls="--", lw=1.2)
sp.set(xlabel="distance from the centre (km)", ylabel="swirl speed (m/s)", xlim=(0, 200), ylim=(0, .8))
fig.tight_layout()
print(cyc.max(), anti.max(), vg.max(), (f**2 - 4 * f * vg / r).min() > 0)
save(fig)
