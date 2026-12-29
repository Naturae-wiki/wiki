"""Al2SiO5 stability fields computed from Clapeyron slopes, with two straight geotherms."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

a, b, c = 9.0 / 7.44, 2.9 / 1.63, 11.9 / 5.81          # slopes in MPa/K
T3 = (b * 800 + a * 190) / (a + b)
P3 = a * (T3 - 190)
k = 2800 * 9.81 / 1000                                  # MPa per km
fig, ax = plt.subplots(figsize=(6.6, 4.8))
ax.plot([190, T3], [0, P3], color=INK)
ax.plot([800, T3], [0, P3], color=INK)
ax.plot([T3, T3 + (1000 - P3) / c], [P3, 1000], color=INK)
ax.plot(T3, P3, "o", color=INK, ms=7)
for G, col, ls in [(30, BLUE, "--"), (40, RED, "-.")]:
    z = np.array([0, 29 if G == 30 else 20])
    ax.plot(10 + G * z, k * z, color=col, ls=ls)
ax.text(270, 640, "kyanite", ha="center", fontsize=13)
ax.text(490, 110, "andalusite", ha="center", fontsize=13)
ax.text(780, 330, "sillimanite", ha="center", fontsize=13)
ax.text(560, 640, "30 °C/km", color=BLUE, ha="center", va="center")
ax.text(790, 480, "40 °C/km", color=RED, ha="center", va="center")
ax.annotate("triple point", (T3, P3), (775, 215), va="center", ha="center", arrowprops=dict(arrowstyle="-", color=INK, lw=0.8, shrinkB=5))
ax.set(xlim=(0, 900), ylim=(1000, 0), xlabel="temperature (°C)", ylabel="pressure (MPa)",
       xticks=[0, 200, 400, 600, 800], yticks=[0, 250, 500, 750, 1000])
s = ax.secondary_yaxis("right", functions=(lambda p: p / k, lambda z: z * k))
s.set_ylabel("depth (km)")
s.set_yticks([0, 10, 20, 30])
fig.tight_layout()
save(fig)
