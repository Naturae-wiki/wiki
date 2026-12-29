import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, (a, b) = plt.subplots(1, 2, figsize=(8.6, 3.7), constrained_layout=True)
half = 4 * np.tan(np.radians(60))
for th in np.linspace(-60, 60, 13):
    a.plot([0, 4 * np.tan(np.radians(th))], [0, 4], color=BLUE, lw=.8, alpha=.7)
a.axhline(0, color=BLUE, lw=1.2)
a.axhline(4, color=INK, lw=1.8)
a.fill_between([-9, 9], 4, 4.4, color=OCHRE, alpha=.35, lw=0)
a.plot(0, 0, marker="v", ms=10, color=INK, clip_on=False)
a.annotate("", xy=(-half, 4.8), xytext=(half, 4.8), arrowprops=dict(arrowstyle="<->", color=RED))
a.text(0, 5.5, "swath 13.9 km", color=RED, ha="center", va="center", fontsize=9)
a.set(xlim=(-9, 9), ylim=(6, -.6), xlabel="distance across track (km)", ylabel="depth (km)")
a.set_aspect("equal")
a.set_yticks([0, 2, 4])

lam = np.geomspace(3, 200, 150)
A = 2 * np.pi * 6.674e-11 * 1770 * 1000 * 1e5
for d, c, ls in ((2.5, RED, "--"), (4, BLUE, "-")):
    b.plot(lam, A * np.exp(-2 * np.pi * d / lam), color=c, ls=ls, label=f"depth {d:g} km")
b.axhline(A, color=INK, lw=1, ls=":")
b.text(3.2, A + 1, "no attenuation", fontsize=9, va="bottom")
b.set(xscale="log", xlim=(3, 200), ylim=(0, 84), xlabel="wavelength of the relief (km)", ylabel="gravity amplitude (mGal)")
b.set_xticks([3, 10, 30, 100], ["3", "10", "30", "100"])
b.legend(frameon=False, fontsize=9, loc="center left")
save(fig)
