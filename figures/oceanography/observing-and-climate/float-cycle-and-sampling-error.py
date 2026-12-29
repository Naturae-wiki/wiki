"""One Argo cycle (schematic) and the standard error of a mean of N profiles."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, (a, b) = plt.subplots(1, 2, figsize=(8.2, 3.5))
a.plot([0, 0.3, 9.4, 9.7], [0, 1000, 1000, 2000], color=BLUE, lw=2)
a.plot([9.7, 10.0], [2000, 0], color=RED, lw=3.5)
a.plot([10.0, 10.3, 11.5], [0, 1000, 1000], color=BLUE, lw=2)
a.text(4.8, 920, "drift with the current", ha="center", va="bottom")
a.text(9.2, 1700, "ascent:\nT, S, p", ha="right", va="center", color=RED)
a.text(8.9, 180, "satellite link", ha="right", va="center")
arrow(a, (9.0, 180), (0.85, -140), lw=1.2)
a.set_ylim(2150, -60)
a.set_xlim(-0.3, 11.6)
a.set_xlabel("time (days)")
a.set_ylabel("depth (m)")
a.text(0.02, 1.03, "(a)", transform=a.transAxes)

N = np.logspace(1, 5.3, 40)
b.loglog(N, 0.3 / np.sqrt(N), color=INK)
warming = 9.3e21 / (3.617e14 * 1025 * 3990 * 2000)
b.axhline(warming, color=RED, ls=":")
b.text(12, warming * 0.86, "warming in one year", color=RED, va="top")
for n, s, dx, ha in ((4000, "one cycle", 1.35, "left"), (4000 * 36.5, "one year", 0.75, "right")):
    b.plot(n, 0.3 / np.sqrt(n), "o", color=BLUE)
b.text(5200, 0.0056, "one cycle", color=BLUE, ha="left")
b.text(1.1e5, 0.00068, "one year", color=BLUE, ha="right")
b.set_xlabel("number of profiles N")
b.set_ylabel("standard error (K)")
b.set_ylim(4e-4, 0.15)
b.text(0.02, 1.03, "(b)", transform=b.transAxes)
fig.tight_layout()
save(fig)
