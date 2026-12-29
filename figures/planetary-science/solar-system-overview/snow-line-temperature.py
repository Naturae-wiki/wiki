"""Temperature of a dark, fast-rotating grain against distance from the present Sun (278.7 K at 1 AU,
falling as the inverse square root of distance), with the frost point of water ice computed from the
Clausius-Clapeyron equation for two water vapour partial pressures. The crossings mark the snow line.
Used by planetary-science/solar-system-overview/snow-line-and-composition-gradient."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

plt.rcParams["svg.fonttype"] = "none"
R, H, p0, T0 = 8.314, 50.1e3, 613.3, 273.15


def frost(p):
    return 1 / (1 / T0 - R / H * np.log(p / p0))


r = np.geomspace(0.3, 40, 40)
T = 278.7 / np.sqrt(r)
fig, ax = plt.subplots(figsize=(6.4, 4.0))
ax.plot(r, T, color=INK, lw=2)
ax.text(0.45, 470, "grain temperature", fontsize=11, color=INK)
for p, ls, lab in [(1e-1, "--", "frost point, water vapour at 0.1 Pa"), (1e-4, ":", "frost point at 0.0001 Pa")]:
    tf = frost(p)
    ax.axhline(tf, color=BLUE, ls=ls, lw=1.5)
    rs = (278.7 / tf) ** 2
    ax.plot(rs, tf, "o", color=RED, ms=6)
    ax.text(5.5, tf * (1.06 if p > 1e-2 else 0.86), lab, fontsize=11, color=BLUE)
ax.axvspan(0.3, 2.0, color="#ecd9d4", alpha=0.6, lw=0)
ax.axvspan(3.1, 40, color="#d5e1ea", alpha=0.6, lw=0)
ax.text(0.33, 70, "rock and metal only", fontsize=11, color=INK)
ax.text(6, 400, "rock, metal and ice", fontsize=11, color=INK)
ax.set_xscale("log")
ax.set_xlim(0.3, 40); ax.set_ylim(40, 560)
ax.set_xticks([0.5, 1, 2, 5, 10, 20]); ax.set_xticklabels(["0.5", "1", "2", "5", "10", "20"])
ax.set_xlabel("distance from the Sun (AU)"); ax.set_ylabel("temperature (K)")
save(fig)
