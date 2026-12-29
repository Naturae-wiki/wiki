"""Invented data: two sections correlated by gamma-ray logs and tie points (left), and the same
tie points on a graphic-correlation plot (right). Section B accumulates half as fast and lacks 16 m of A."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, OCHRE, arrow, bare, save

b_of_a = lambda h: np.where(h < 52, (h - 2) / 2, np.where(h < 68, 25, (h - 18) / 2))
kx = np.arange(0, 86, 4)
rng = np.random.default_rng(5)
val = np.where(rng.random(len(kx)) > 0.5, 105, 45) + rng.uniform(-14, 14, len(kx))
log = lambda h: np.interp(h, kx, val)
ties = [("ash X", 12, "s"), ("first appearance", 30, "o"), ("isotope peak", 48, "^"), ("ash Y", 72, "s")]
fig, (ax, gx) = plt.subplots(1, 2, figsize=(9.6, 4.8), width_ratios=[1.25, 1])
ha = np.arange(2, 84.1, 2)
hb1, hb2 = np.arange(2, 52.1, 2), np.arange(68, 84.1, 2)
ax.plot(log(ha) / 150, ha, color=INK, lw=1.2)
ax.plot(2 + np.r_[log(hb1), log(hb2)] / 150, np.r_[b_of_a(hb1), (hb2 - 18) / 2], color=INK, lw=1.2)
for x0, top, nm in ((0, 84, "A"), (2, 33, "B")):
    ax.plot([x0, x0, x0 + 1, x0 + 1], [top, 0, 0, top], color=INK, lw=0.8)
    ax.text(x0 + 0.5, top + 2, nm, ha="center", fontsize=11)
for nm, h, mk in ties:
    y = float(b_of_a(np.array(h)))
    ax.plot([1, 2], [h, y], "--", color=RED, lw=1); ax.plot([1, 2], [h, y], mk, color=RED, ms=5)
    gx.plot(h, y, mk, color=RED, ms=7, zorder=3)
    gx.text(h + 2, y - 0.6, nm, fontsize=9, va="top")
ax.plot([1, 2, 1], [52, 25, 68], color=BLUE, lw=1); ax.fill([1, 2, 1], [52, 25, 68], color=BLUE, alpha=0.15, lw=0)
ax.text(1.33, 62, "missing in B", color=BLUE, fontsize=9, va="center")
ax.set(xlim=(-0.05, 3.1), ylim=(-1, 92), ylabel="height (m)"); ax.set_xticks([]); ax.spines["bottom"].set_visible(False)
ax.set_yticks([0, 40, 80])
a = np.array([2, 52, 68, 84])
gx.plot(a, [0, 25, 25, 33], color=BLUE)
gx.set(xlim=(0, 95), ylim=(0, 36), xlabel="height in A (m)", ylabel="height in B (m)")
gx.set_xticks([0, 40, 80]); gx.set_yticks([0, 10, 20, 30])
fig.tight_layout(); save(fig)
