import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, ax = plt.subplots(figsize=(7.2, 4.6))
# moist path: 10 C at 0.5 km, 9.8 K/km to 1 km, 6 K/km to 2.5 km, 9.8 K/km down
T = [10, 5.1, -3.9, 15.7]
z = [0.5, 1.0, 2.5, 0.5]
ax.plot(T, z, "-", color=BLUE)
ax.plot(T, z, "o", color=BLUE, ms=5)
# draw-down: surroundings at 6.5 K/km, air taken from 2.5 km
ax.plot([10, -3], [0.5, 2.5], ":", color=INK)
ax.plot([-3, 16.6], [2.5, 0.5], "--", color=RED)
ax.plot([-3, 16.6], [2.5, 0.5], "s", color=RED, ms=5)
def mid(p, q, w=0.5):
    return (p[0] + w * (q[0] - p[0]), p[1] + w * (q[1] - p[1]))
m = mid((5.1, 1.0), (-3.9, 2.5), 0.75)
ax.text(-9.6, 1.65, "ascent in cloud,\nrain falls out", color=BLUE)
ax.text(8.6, 1.65, "descent of air already\nat ridge height", color=RED)
ax.annotate("cloud base", (5.1, 1.0), (-4.0, 0.93), color=BLUE, va="center",
            arrowprops=dict(arrowstyle="-", color=BLUE, lw=0.7))
ax.text(-2.6, 2.62, "ridge, 2.5 km", ha="center")
ax.text(9.6, 0.33, "upwind valley\n10.0 °C", ha="center", va="center")
ax.text(16.3, 0.33, "lee valley\n15.7 and 16.6 °C", ha="center", va="center")
ax.set(xlabel="temperature (°C)", ylabel="height (km)", xlim=(-10, 20), ylim=(0.1, 2.85),
       xticks=[-10, 0, 10, 20], yticks=[0.5, 1, 1.5, 2, 2.5])
fig.tight_layout()
save(fig)
