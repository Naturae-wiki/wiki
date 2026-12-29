"""Mesozoic timeline to scale, and sea-level rise from faster spreading."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, OCHRE, save

fig, (a, b) = plt.subplots(2, 1, figsize=(8, 6.2), gridspec_kw=dict(height_ratios=[1.75, 1], hspace=0.42))
per = [("Triassic", 251.9, 201.4), ("Jurassic", 201.4, 143.1), ("Cretaceous", 143.1, 66.0)]
for i, (n, s, e) in enumerate(per):
    a.fill_between([s, e], 6.1, 7, color=[OCHRE, BLUE, OCHRE][i], alpha=0.3, lw=0)
    a.text((s + e) / 2, 6.55, n, ha="center", va="center", fontsize=11)
for x in (251.9, 201.4, 143.1, 66.0): a.plot([x, x], [5.8, 7], color=INK, lw=0.9)
ev = [(5, 230, 230, "first rifts", "l"), (4, 201, 201, "Atlantic lavas", "l"),
      (3, 175, 175, "Atlantic opens", "l"),
      (2, 150, 140, "Gondwana splits", "l"),
      (1, 100, 90, "India leaves Madagascar", "r"), (0, 66, 66, "impact", "r")]
for y, s, e, t, side in ev:
    a.plot([s, e], [y, y], color=RED, lw=5, solid_capstyle="butt")
    if s == e: a.plot(s, y, "o", color=RED, ms=7)
    a.text(e - 4 if side == "l" else s + 4, y, t, ha="left" if side == "l" else "right", va="center", fontsize=10)
a.set_xlim(256, 55); a.set_ylim(-0.6, 7.1); a.set_yticks([]); a.spines["left"].set_visible(False)
a.set_xticks([250, 200, 150, 100, 66]); a.set_xlabel("age (Ma)")
k = 0.5333 * 359 * (1 - 1030 / 3300);  # last factor: mean water load is unchanged
f = np.linspace(1, 1.3, 13)
b.axhspan(100, 170, color=OCHRE, alpha=0.3, lw=0); b.text(0.4, 135, "estimates", va="center", fontsize=10)
b.plot(100 * (f - 1), k * (np.sqrt(180) - np.sqrt(180 / f)), color=BLUE)
b.text(21, 135, "model", color=BLUE, fontsize=10)
b.set_xlim(0, 30); b.set_ylim(0, 250); b.set_yticks([0, 100, 200]); b.set_xticks([0, 10, 20, 30])
b.set_xlabel("extra ocean floor per year (%)"); b.set_ylabel("sea level (m)")
save(fig)
