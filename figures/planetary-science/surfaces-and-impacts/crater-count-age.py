"""Density of craters about 1 km across expected on the Moon against surface age if the impact rate had
always been today's (one such crater on the whole Moon every 200,000 years), with the maria (radiometric
ages 3.3 to 3.8 billion years) on the line and the highlands (about ten times the mare density, ages 4.1
to 4.4 billion years) far above it. Used by planetary-science/surfaces-and-impacts/crater-counting-and-surface-ages."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

plt.rcParams["svg.fonttype"] = "none"
A = 4 * np.pi * 1738.0**2              # lunar surface area, km^2
r = 1 / 2e5 * 1e9 / A * 1e6           # craters per 10^6 km^2 per Gyr
T = np.linspace(0.2, 4.6, 23)
fig, ax = plt.subplots(figsize=(6.0, 3.6))
ax.plot(T, r * T, color=INK, lw=1.8)
ax.text(1.2, r * 1.2 * 0.55, "constant present-day rate", fontsize=11)
nm = r * 3.55
ax.errorbar([3.55], [nm], xerr=[[0.25], [0.25]], fmt="o", color=BLUE, ms=6, capsize=3)
ax.text(3.15, nm * 1.5, "maria", fontsize=12, color=BLUE, ha="right")
ax.errorbar([4.25], [10 * nm], xerr=[[0.15], [0.15]], fmt="s", color=RED, ms=6, capsize=3)
ax.text(4.05, 10 * nm, "highlands", fontsize=12, color=RED, ha="right", va="center")
ax.set_yscale("log"); ax.set_xlim(0, 4.6); ax.set_ylim(20, 10000)
ax.set_xticks([0, 1, 2, 3, 4]); ax.set_yticks([100, 1000, 10000]); ax.set_yticklabels(["100", "1000", "10 000"]); ax.minorticks_off()
ax.set_xlabel("surface age (billion years)")
ax.set_ylabel("1 km craters per million km²")
fig.tight_layout()
save(fig)
