"""Saturation vapour pressure (Bolton's formula) and two ways for air to reach it:
cooling at constant vapour pressure (radiation or advection fog) and mixing (steam fog).
Used by content/meteorology/clouds-and-precipitation/fog.md."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, OCHRE, arrow, save

es = lambda t: 6.112 * np.exp(17.67 * t / (t + 243.5))
fig, ax = plt.subplots(figsize=(6.8, 4.5))
T = np.linspace(-14, 14, 29)
ax.plot(T, es(T), color=INK)
ax.fill_between(T, es(T), 16, color="#e6eaee", lw=0)
ax.text(-12.5, 11.5, "more vapour than saturation:\ndroplets form", fontsize=10)
ax.text(7.2, 3.2, "unsaturated air", fontsize=10)
# cooling
e = 0.8 * es(10)
td = 243.5 * np.log(e / 6.112) / (17.67 - np.log(e / 6.112))
ax.plot(10, e, "o", color=RED)
arrow(ax, (10, e), (td - 10, 0), RED)
ax.plot([td, td], [0, e], color=RED, lw=1, ls=":")
ax.text(10.4, e - 0.35, "A", color=RED, fontsize=12, va="center")
ax.text(td - 0.3, 0.45, "dew point 6.7 °C", color=RED, fontsize=9.5, ha="right")
# mixing
c, w = (-10, 0.8 * es(-10)), (10, es(10))
ax.plot([c[0], w[0]], [c[1], w[1]], color=BLUE, ls="--")
ax.plot(*c, "s", color=BLUE)
ax.plot(*w, "s", color=BLUE)
ax.text(c[0], c[1] - 0.95, "B  cold air", color=BLUE, ha="center")
ax.text(w[0] - 0.6, w[1] + 0.35, "C  air touching the water", color=BLUE, ha="right")
ax.text(-5.6, 6.0, "mixtures", color=BLUE, ha="center")
ax.set(xlim=(-14, 14), ylim=(0, 15), xlabel="air temperature (°C)", ylabel="vapour pressure (hPa)",
       xticks=(-10, -5, 0, 5, 10), yticks=(0, 5, 10, 15))
save(fig)
