"""Saturation vapour pressure of water against temperature: tabulated values (OpenStax Chemistry 2e,
converted from torr) and the Clausius-Clapeyron curve with L = 2.50e6 J/kg from 0 °C. The page's
example (30 °C, relative humidity 50 %) is marked with its dew point.
Used by the page meteorology/atmosphere/atmospheric-humidity-variables."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, save

Tt = np.array([-10, 0, 10, 20, 25, 30, 35, 40])
et = np.array([1.95, 4.6, 9.2, 17.5, 23.8, 31.8, 42.2, 55.3]) * 101.325 / 760   # kPa
T = np.linspace(-10, 40, 26)
es = 0.613 * np.exp(2.50e6 / 461.5 * (1 / 273.15 - 1 / (T + 273.15)))
fig, ax = plt.subplots(figsize=(6.4, 3.8))
ax.plot(T, es, color=BLUE, lw=2)
ax.plot(Tt, et, "o", color=INK, ms=5)
e = 0.5 * 31.8 * 101.325 / 760
ax.plot([18.4, 30], [e, e], color=RED, lw=1.5, ls="--")
ax.plot([30, 30], [e, 31.8 * 101.325 / 760], color=RED, lw=1.5, ls=":")
ax.plot([30], [e], "s", color=RED, ms=7)
ax.plot([18.4], [e], "^", color=RED, ms=7)
ax.text(36, 1.4, "air: 30 °C, e = 2.12 kPa", ha="right", fontsize=12, color=RED)
ax.text(17.5, 2.6, "dew point 18.4 °C", ha="right", fontsize=12, color=RED)
ax.text(31, 3.2, "e_s = 4.24 kPa", fontsize=12, color=RED)
ax.text(-8, 6.4, "line: Clausius-Clapeyron, L constant", fontsize=12, color=BLUE)
ax.text(-8, 5.8, "dots: tabulated values", fontsize=12, color=INK)
ax.set_xlim(-10, 42); ax.set_ylim(0, 8.2)
ax.set_xticks([-10, 0, 10, 20, 30, 40]); ax.set_yticks([0, 2, 4, 6])
ax.set_xlabel("temperature (°C)"); ax.set_ylabel("saturation vapour pressure (kPa)")
fig.tight_layout()
save(fig)
