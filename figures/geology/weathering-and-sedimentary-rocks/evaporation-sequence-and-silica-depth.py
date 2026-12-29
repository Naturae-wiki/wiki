"""Left: salt left by a 1000 m column of seawater as it evaporates (idealised). Right: depth of the silica transitions for two temperature gradients."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, save

fig, (a, b) = plt.subplots(1, 2, figsize=(9.4, 4.4), gridspec_kw=dict(wspace=0.3))
v = np.geomspace(0.1, 0.02, 9)
v = np.unique(np.r_[v, 1, 0.2, 0.17, 0.14, 0.12, 0.098])[::-1]
gyp = 0.8 * np.clip(1 - v / 0.2, 0, None); hal = 13 * np.clip(1 - v / 0.1, 0, None)
a.fill_between(100 * v, 0, gyp, color=OCHRE, lw=0); a.fill_between(100 * v, gyp, gyp + hal, color="#d5dee4", lw=0)
a.plot(100 * v, gyp + hal, color=INK)
a.set_xscale("log"); a.set(xlim=(100, 2), ylim=(0, 13), xticks=[100, 50, 20, 10, 5, 2], yticks=[0, 5, 10], xlabel="Water left (%)", ylabel="Salt (m)")
a.set_xticklabels(["100", "50", "20", "10", "5", "2"]); a.minorticks_off()
a.text(3.0, 4.2, "NaCl", ha="center", fontsize=10.5); a.text(2.05, 0.28, "gypsum", ha="right", va="center", fontsize=9.5, color="white")
for x, y, t in ((50, 2.0, "carbonate"), (20, 4.6, "gypsum"), (10, 7.6, "halite")):
    a.annotate(t, (x, 0.05), (x, y), ha="center", fontsize=9.5, arrowprops=dict(arrowstyle="-|>", lw=1, color=INK))
z = np.array([0, 2.6])
for g, ls, c in ((50, "-", INK), (30, "--", BLUE)):
    b.plot(2 + g * z, z, ls=ls, color=c)
    for T, m in ((45, "o"), (80, "s")): b.plot(T, (T - 2) / g, m, color=c, ms=6)
b.set_ylim(2.75, 0); b.set_xlim(0, 110); b.set(xticks=[0, 45, 80], yticks=[0, 1, 2], xlabel="Temperature (°C)", ylabel="Depth (km)")
for T in (45, 80): b.axvline(T, color="#999", ls=":", lw=1)
for x, t in ((22, "opal-A"), (62.5, "opal-CT"), (95, "quartz")): b.text(x, 0.12, t, ha="center", va="top", fontsize=10.5)
b.text(88, 1.52, "50 °C/km", fontsize=9.5); b.text(40, 1.95, "30 °C/km", fontsize=9.5, color=BLUE, ha="right")
save(fig)
