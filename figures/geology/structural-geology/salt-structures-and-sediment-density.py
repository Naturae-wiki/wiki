import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, OCHRE, arrow, bare, save

fig, (a, b) = plt.subplots(1, 2, figsize=(10.2, 4.2), gridspec_kw=dict(width_ratios=[2.1, 1]))
x = np.linspace(0, 20, 71)
g = lambda x, c, w, h: h * np.exp(-((x - c) / w)**2)
step = lambda x, c: 0.5 * (1 + np.tanh((x - c) / 0.4))
SALT = "#d9d3c4"
top = 0.95 + g(x, 3, 1.3, 1.0) - 0.22 * step(x, 7.2) - 0.18 * step(x, 13.2)
a.fill_between(x, 0.5, top, color=SALT, lw=0)
a.plot(x, top, color=INK, lw=1.2)
a.plot([0, 20], [0.5, 0.5], color=INK, lw=1.2)
bed = lambda x, k: 2.45 + 0.85 * k + g(x, 3, 1.6, 0.75 - 0.22 * k) + g(x, 10.2, 1.35, 1.0)
for k in (0, 1, 2):                               # beds arched over the pillow, upturned at the diapir
    a.plot(x, bed(x, k), color=INK, lw=0.9, zorder=1)
for lo, hi, k, level in ((2.0, 4.0, 0, 3.0), (8.4, 12.0, 1, 3.75)):   # oil or gas under the arched seal
    q = np.linspace(lo, hi, 25)
    a.fill_between(q, level, np.maximum(bed(q, k), level), color=INK, lw=0, zorder=2)
body = dict(facecolor=SALT, edgecolor=INK, lw=1.4, zorder=3)
yy = np.linspace(0.73, 5.2, 13)                  # diapir, narrower in the middle
half = 0.85 + 0.35 * (yy < 1) + 0.25 * step(yy, 4.4)
a.fill(np.concatenate([10.2 - half, (10.2 + half)[::-1]]), np.concatenate([yy, yy[::-1]]), **body)
u = np.linspace(0, 2 * np.pi, 21)
for cx in (14.9, 17.4):                           # two feeders pinched off below
    a.fill([cx - 0.5, cx - 0.1, cx, cx + 0.1, cx + 0.5], [4.4, 3.1, 2.6, 3.1, 4.4], **body)
    a.plot([cx, cx], [0.55, 2.6], color=RED, lw=1.6, ls="--")
a.fill(16.15 + 3.1 * np.cos(u), 4.6 + 0.42 * np.sin(u), **body)
a.plot([0, 20], [5.2, 5.2], color=INK, lw=1)
for t, p in (("pillow", (3, 1.05)), ("diapir", (10.2, 2.0)), ("canopy", (16.15, 4.57))):
    a.text(*p, t, ha="center", va="center", fontsize=9.5, zorder=4)
a.text(16.15, 1.5, "salt welds", ha="center", color=RED, fontsize=9)
a.text(0.2, 5.35, "surface", fontsize=9)
a.set(xlim=(0, 20), ylim=(0.2, 5.9)); a.axis("off")

z = np.linspace(0.01, 5, 14)
f0, c = 0.394, 2.0
b.plot(2650 - 1650 * f0 * np.exp(-z / c), z, color=INK, lw=2)
b.plot(2650 - 1650 * f0 * c / z * (1 - np.exp(-z / c)), z, color=BLUE, lw=2, ls="--")
b.axvline(2160, color=RED, lw=2, ls=":")
b.text(2470, 2.2, "local", fontsize=9); b.text(2195, 4.4, "mean", color=BLUE, fontsize=9); b.text(2150, 3.2, "salt", color=RED, ha="right", fontsize=9)
b.set(xlim=(1980, 2650), ylim=(5, 0), xlabel="density (kg/m³)", ylabel="depth (km)", xticks=[2000, 2300, 2600], yticks=[0, 1, 2, 3, 4, 5])
fig.tight_layout()
save(fig)
