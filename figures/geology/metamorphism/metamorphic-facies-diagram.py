"""Approximate metamorphic facies fields in pressure-temperature space with three straight gradients."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

k = 2800 * 9.81 / 1e6                                   # GPa per km
F = [("zeolite", INK, [(100, 0.03), (250, 0.03), (250, 0.2), (200, 0.3), (100, 0.3)], (155, 0.245)),
     ("prehnite-\npumpellyite", OCHRE, [(200, 0.3), (250, 0.2), (320, 0.2), (320, 0.7), (270, 0.6), (160, 0.6), (160, 0.3)], (240, 0.42)),
     ("greenschist", GREEN, [(320, 0.2), (490, 0.2), (500, 0.95), (420, 0.85), (320, 0.7)], (408, 0.64)),
     ("amphibolite", BLUE, [(490, 0.2), (660, 0.2), (700, 0.7), (700, 1.2), (560, 1.1), (500, 0.95)], (598, 0.86)),
     ("granulite", RED, [(660, 0.2), (980, 0.2), (980, 1.5), (700, 1.2), (700, 0.7)], (860, 0.72)),
     ("blueschist", BLUE, [(160, 0.6), (270, 0.6), (320, 0.7), (420, 0.85), (500, 0.95), (500, 1.4), (400, 1.6), (200, 1.6)], (275, 1.3)),
     ("eclogite", GREEN, [(400, 1.6), (500, 1.4), (500, 0.95), (560, 1.1), (700, 1.2), (980, 1.5), (980, 2.0), (400, 2.0)], (690, 1.65)),
     ("hornfels", INK, [(260, 0.03), (980, 0.03), (980, 0.19), (260, 0.19)], (740, 0.105))]
fig, ax = plt.subplots(figsize=(7, 5.4))
for n, c, p, t in F:
    ax.fill(*zip(*p), color=c, alpha=0.16 if n in ("greenschist", "blueschist") else 0.1, lw=0)
    x, y = zip(*(p + [p[0]]))
    ax.plot(x, y, color=INK, lw=0.7, ls=":")
    ax.text(*t, n, ha="center", va="center", fontsize=11)
for G, z, lab, at in [(8, 72, "8 °C/km", (650, 1.86)), (25, 34, "25 °C/km", (800, 1.06)), (60, 14.5, "60 °C/km", (840, 0.47))]:
    ax.plot([10, 10 + G * z], [0, k * z], color=RED, lw=1.8, ls={8: "-", 25: "--", 60: "-."}[G])
    ax.text(*at, lab, color=RED, ha="center", va="center")
ax.set(xlim=(0, 1000), ylim=(2.0, 0), xlabel="temperature (°C)", ylabel="pressure (GPa)",
       xticks=[0, 200, 400, 600, 800, 1000], yticks=[0, 0.5, 1, 1.5, 2])
s = ax.secondary_yaxis("right", functions=(lambda p: p / k, lambda z: z * k))
s.set_ylabel("depth (km)")
s.set_yticks([0, 20, 40, 60])
fig.tight_layout()
save(fig)
