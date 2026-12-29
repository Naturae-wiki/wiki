"""The same section at true scale and with fourfold vertical exaggeration. Dip 10 degrees."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

d = np.radians(10)
x = np.linspace(0, 2000, 41)
top = 60 + 70 * np.exp(-((x - 700) / 330) ** 2) + 25 * np.exp(-((x - 1650) / 250) ** 2)
fig, (a, b) = plt.subplots(2, 1, figsize=(7.4, 6.9), gridspec_kw=dict(height_ratios=[1, 3.3]))
tops = [130, 230, 290, 420]                # elevation of four contacts at x = 0
col = ["#c9c3ba", "#ecd9a6", "#dfe5e8", "#ecd9a6", "#f4efe6"]
base = -400
for ax, V in ((a, 1), (b, 4)):
    e = np.array([0, 2000.0])
    ax.fill(np.r_[e, e[::-1]], [base, base, 190, 190], fc=col[4], lw=0)
    for i in (3, 2, 1, 0):                         # paint each unit over the younger ones
        z = tops[i] - np.tan(d) * e
        ax.fill(np.r_[e, e[::-1]], [base, base, z[1], z[0]], fc=col[i], lw=0)
        ax.plot(e, z, color=INK, lw=1.2)
    ax.fill(np.r_[x, 2000, 0], np.r_[top, 460, 460], fc="white", lw=0, zorder=3)   # the air
    ax.plot(x, top, color=GREEN, lw=2.4, zorder=4)
    hb = np.interp(1400, x, top)
    ax.plot([1400, 1400], [hb, -250], color=RED, lw=2.6, zorder=5)
    ax.set_aspect(V); ax.set_xlim(0, 2000); ax.set_ylim(base, 190)
    ax.set_yticks([-400, -200, 0]); ax.set_ylabel("elevation (m)")
    for s in ("top", "right"): ax.spines[s].set_visible(False)
a.set_xticks([]); b.set_xticks([0, 500, 1000, 1500, 2000]); b.set_xlabel("distance along the section (m)")
a.set_title("True scale: beds drawn at 10°"); b.set_title("Vertical exaggeration 4: the same beds drawn at 35°")
b.text(1420, 95, "borehole", color=RED, weight="bold", zorder=6)
fig.tight_layout()
save(fig)
