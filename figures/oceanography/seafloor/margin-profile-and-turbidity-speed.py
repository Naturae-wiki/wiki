import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, (a, b) = plt.subplots(1, 2, figsize=(8.8, 3.7), constrained_layout=True, width_ratios=[1.25, 1])
x = [-40, 0, 80, 144, 400, 520]
z = [-.35, 0, .14, 3.5, 4.8, 4.8]
xx = np.array([-40, 0, 80, 144, 400, 520.])
zz = np.interp(xx, x, z)
a.fill_between(xx, 0, zz, where=zz >= 0, color=BLUE, alpha=.13, lw=0)
a.fill_between(xx, zz, 6, color=OCHRE, alpha=.3, lw=0)
a.plot(x, z, color=INK, lw=1.8)
a.plot([0, 520], [0, 0], color=BLUE, lw=1.2)
a.plot(80, .14, "o", color=RED, ms=5)
a.annotate("shelf break", xy=(82, .17), xytext=(150, .95), color=RED, fontsize=9, arrowprops=dict(arrowstyle="-", color=RED, lw=.8))
a.text(40, .55, "shelf", ha="center", va="center", fontsize=9)
a.text(130, 1.9, "slope", ha="left", va="center", fontsize=9)
a.text(265, 3.65, "rise", ha="center", va="center", fontsize=9)
a.text(460, 4.45, "abyssal plain", ha="center", va="center", fontsize=9)
a.set(xlim=(-40, 520), ylim=(6, -.6), xlabel="distance from the coast (km)", ylabel="depth (km)")

beta = 8 * np.linspace(0, 1, 80)**2
for C, c, ls in ((.03, RED, "--"), (.01, BLUE, "-")):
    gp = 9.81 * (2650 - 1030) / 1030 * C
    b.plot(beta, np.sqrt(gp * 50 * np.sin(np.radians(beta)) / .005), color=c, ls=ls, label=f"{C:.0%} sediment")
b.plot(3, 9.0, "o", color=BLUE, ms=6)
b.text(3.2, 7.6, "example", color=BLUE, fontsize=9)
b.set(xlabel="inclination (degrees)", ylabel="speed (m/s)", xlim=(0, 8), ylim=(0, 28))
b.legend(frameon=False, fontsize=9, loc="upper left")
save(fig)
