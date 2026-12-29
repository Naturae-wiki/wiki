import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, (a, b) = plt.subplots(1, 2, figsize=(10, 4.4), width_ratios=[1.6, 1])
# sketch of the afternoon circulation
a.fill_between([-50, 0], -160, 0, color=BLUE, alpha=0.35, lw=0)
a.fill_between([0, 50], -160, 0, color=OCHRE, alpha=0.45, lw=0)
a.plot([-50, 50], [0, 0], color=INK)
a.text(-32, -85, "cool sea", ha="center", va="center")
a.text(25, -85, "warm land", ha="center", va="center")
for x, y, dx, dy in [(-38, 300, 22, 0), (-8, 300, 24, 0), (24, 1450, -24, 0), (-6, 1450, -24, 0),
                     (31, 350, 0, 800), (-43, 1300, 0, -750)]:
    arrow(a, (x, y), (dx, dy))
fx = np.array([-50, -20, 5, 18, 25, 28, 28.5, 27])
fy = np.array([620, 610, 600, 620, 600, 450, 200, 0])
a.plot(fx, fy, "--", color=BLUE)
a.text(-22, 440, "sea breeze", ha="center")
a.text(-12, 1530, "return flow aloft", ha="center")
a.text(33.5, 120, "front", color=BLUE)
th = np.linspace(0, 2 * np.pi, 24)
for x, y, r in [(26, 1500, 5), (31, 1640, 6.5), (36, 1500, 5)]:
    a.fill(x + r * np.cos(th), y + 24 * r * np.sin(th), color="#d9d4cc", lw=0)
a.text(31, 1535, "cumulus", ha="center", fontsize=9)
a.text(0, -230, "coast", ha="center", va="center")
a.plot([0, 0], [-160, 0], color=INK, lw=0.8)
a.set(xlim=(-50, 50), ylim=(-280, 1950), yticks=[0, 1000], yticklabels=["0", "1 km"], xticks=[-40, 0, 40],
      xlabel="distance from the coast (km)")

# pressure over land minus pressure over sea
z = np.array([0, 1, 2.0])
P = 1.2 * 9.81 * 1000 * 4 / 290 / 100
d = np.array([0, P, P])
b.plot(d, z, "--", color=RED)
b.plot(d - 0.75 * P, z, color=INK)
b.axvline(0, color=INK, lw=0.8)
b.text(0.85, 0.18, "before air\nhas moved", color=RED)
b.text(-1.7, 0.95, "after outflow\naloft", color=INK)
b.set(xlabel="pressure over land minus sea (hPa)", ylabel="height (km)", ylim=(0, 2), xlim=(-1.8, 1.8),
      xticks=[-1, 0, 1], yticks=[0, 1, 2])
fig.tight_layout()
save(fig)
