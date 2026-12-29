"""Left: density of carbon dioxide against depth. Right: sketch of a storage site with the four trapping mechanisms.

Densities: Span-Wagner equation of state (computed with CoolProp), hydrostatic pressure of brine
(1020 kg/m3), 10 degrees Celsius at the surface and 25 degrees per kilometre.
"""
import re
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, arrow, save

z = [0, 100, 200, 300, 400, 500, 600, 650, 655, 700, 800, 1000, 1500, 2000]
d = [2, 22, 44, 70, 101, 141, 200, 256, 690, 698, 708, 717, 724, 725]
fig, (ax, bx) = plt.subplots(1, 2, figsize=(9.2, 4.2), gridspec_kw=dict(width_ratios=[1, 1.5], left=0.09, right=0.99, top=0.96, bottom=0.15, wspace=0.08))
ax.axhspan(0.840, 2, color=BLUE, alpha=0.12, lw=0)
ax.plot(d, np.array(z) / 1000, color=RED, lw=2.4)
ax.axvline(1020, color=INK, lw=1.6, ls="--")
ax.set(xlim=(0, 1100), ylim=(2, 0), xlabel="density (kg/m³)", ylabel="depth (km)", xticks=[0, 500, 1000], yticks=[0, 0.5, 1, 1.5, 2])
ax.text(180, 0.3, "gas", fontsize=11)
ax.text(655, 0.745, "liquid", fontsize=11, ha="right", va="center")
ax.text(80, 1.4, "supercritical", fontsize=11)
ax.text(990, 0.3, "brine", fontsize=11, rotation=90, va="center", ha="right")

bx.set(xlim=(0, 12), ylim=(0, 8), xticks=[], yticks=[])
bx.grid(False)
for s in bx.spines.values():
    s.set_visible(False)
x = np.linspace(0, 12, 25)
top = 3.7 + 0.9 * np.exp(-((x - 6.6) / 2.6) ** 2)
bx.fill([0, 12, 12, 0], [0, 0, 7.4, 7.4], color="#e4dfd2", lw=0)
bx.fill(np.r_[x, x[::-1]], np.r_[top, 0.6 + 0 * x], color="#efe2bd", lw=0)
bx.fill(np.r_[x, x[::-1]], np.r_[top + 1.0, top[::-1]], color="#aaa59b", lw=0)
bx.plot([0, 12], [7.4, 7.4], color=INK, lw=1.4)
# plume under the seal, residual zone, sinking brine
c = 3.95
k = (x > 4.2) & (x < 9.0)
bx.fill(np.r_[x[k], 9.1, 4.1], np.r_[top[k], c, c], color="#c97b63", lw=0)
bx.fill([4.6, 8.4, 7.2, 6.2], [c, c, 1.5, 1.5], color="#ecd0a4", lw=0)
rng = np.random.default_rng(3)
u, v = rng.uniform(0, 1, 22), rng.uniform(0.04, 0.96, 22)
yy = 1.6 + v * 2.2
bx.plot(6.2 - 1.6 * v + u * (1.0 + 2.8 * v), yy, "o", color="#8C3B2E", ms=3)
bx.plot([6.7, 6.7], [7.4, 1.6], color=INK, lw=2.4)
arrow(bx, (6.7, 7.95), (0, -0.9), INK, 2)
for q in (4.0, 9.3):
    arrow(bx, (q, 3.7), (0, -1.7), BLUE, 2)
bx.plot([10.9, 11.6], [0.6, 7.4], color=INK, lw=1.6, ls="--")
bx.text(11.0, 6.4, "fault", ha="right", fontsize=10)
bx.text(1.5, 4.25, "seal", ha="center", va="center", fontsize=10.5)
bx.text(0.3, 0.8, "brine in sandstone", fontsize=10)
for px, py, t in ((5.75, 4.17, "1"), (7.35, 2.6, "2"), (3.5, 2.7, "3"), (9.9, 1.3, "4")):
    bx.text(px, py, t, ha="center", va="center", fontsize=12, bbox=dict(boxstyle="circle,pad=0.15", fc="white", ec=INK, lw=0.8))
bx.plot([9.0, 9.3, 9.15, 10.4, 10.2, 9.5], [1.0, 1.5, 0.8, 0.9, 1.7, 0.75], "s", color=INK, ms=4)
save(fig)

# no indentation inside the outlines: keeps the file small
svg = Path(__file__).with_suffix(".svg")
svg.write_text(re.sub(r"\n\s*(?=[LMQz<])", "\n", svg.read_text()))
