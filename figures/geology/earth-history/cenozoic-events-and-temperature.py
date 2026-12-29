"""Cenozoic epochs, dated events and three estimates of global mean surface temperature.

Used by content/geology/earth-history/cenozoic-era.md. Temperatures: 66 per cent ranges quoted on the page.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, (a, b) = plt.subplots(2, 1, figsize=(6.4, 5.8), sharex=True, gridspec_kw=dict(height_ratios=[1, 1.15], hspace=0.08))
a.set_ylim(11, 37)
for t0, t1, lo, hi, name in ((57.8, 56.6, 22.3, 28.3, None), (56.3, 55.5, 27.2, 34.5, None), (53.3, 49.1, 23.2, 29.7, None)):
    a.fill_between([t1, t0], lo, hi, facecolor=RED, alpha=0.35, edgecolor=RED, lw=1.2)
a.plot([0.5], [15], "o", color=INK)
a.plot([51.2, 0.5], [26.45, 15], ls=":", color=INK, lw=1.2)
a.text(58.3, 21.2, "late\nPaleocene", ha="center", va="top", fontsize=10)
a.text(54.8, 33.2, "PETM", fontsize=10, va="center")
a.text(48.4, 28.6, "early Eocene", fontsize=10, va="center")
a.text(1.5, 17.6, "today", ha="right", fontsize=10, va="center")
a.text(30, 23.6, "mean trend", fontsize=10, ha="left")
a.set_yticks([15, 20, 25, 30, 35]); a.set_ylabel("global mean (°C)")
a.tick_params(axis="x", length=0)
ep = [(66, 56, "Paleocene"), (56, 33.9, "Eocene"), (33.9, 23.03, "Oligocene"), (23.03, 5.333, "Miocene"), (5.333, 0, "")]
b.set_ylim(0, 6.4); b.set_yticks([]); b.spines["left"].set_visible(False)
for i, (t0, t1, n) in enumerate(ep):
    b.fill_between([t1, t0], 0, 0.9, facecolor="#e6dfd2" if i % 2 else "#f6f1e7", edgecolor=INK, lw=0.8)
    b.text((t0 + t1) / 2, 0.45, n, ha="center", va="center", fontsize=9.5)
b.annotate("Pliocene,\nQuaternary", xy=(2.7, 0.9), xytext=(5.2, 1.95), ha="center", va="center", fontsize=9.5,
           arrowprops=dict(arrowstyle="-", lw=0.8, color=INK, shrinkB=0))
rows = ((55, 45, 5.7, BLUE, "India, Asia"), (35.6, 34.4, 4.7, BLUE, "Arabia, Eurasia"),
        (33.9, 0, 3.7, GREEN, None), (3.2, 2.4, 2.9, OCHRE, None))
for t0, t1, y, c, n in rows:
    b.barh(y, t0 - t1, left=t1, height=0.42, color=c, alpha=0.8, edgecolor=c)
    if n:
        b.text(t1 - 1, y, n, va="center", fontsize=10)
b.text(35, 3.7, "ice sheet on Antarctica", ha="right", va="center", fontsize=10)
b.text(4.4, 2.9, "Panama closes", ha="right", va="center", fontsize=10)
b.set_xlim(66, 0); b.set_xticks([60, 40, 20, 0]); b.set_xlabel("age (Ma)")
save(fig)
