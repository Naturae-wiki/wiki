import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, (a, b) = plt.subplots(1, 2, figsize=(8.8, 3.7), gridspec_kw=dict(width_ratios=[1.35, 1]))

# Left: section through a karst plateau (sketch)
X = [0, 1.2, 1.9, 2.15, 2.4, 3.1, 4.6, 5.1, 5.6, 7.9, 8.6, 9.3, 10.6]
Y = [6, 6, 5.75, 5.0, 5.75, 6, 6, 5.0, 6, 6, 3.2, 1.75, 1.7]
a.fill_between(X, Y, 0.6, color=OCHRE, alpha=0.22, lw=0)
a.fill_between([0, 10.6], 0.6, 0, color=INK, alpha=0.45, lw=0)
a.plot(X, Y, color=INK, lw=1.6)
# upper, dry passage and lower, active passage
a.fill([3.0, 3.4, 6.6, 7.0, 6.6, 3.4], [3.85, 4.35, 4.35, 3.85, 3.4, 3.4], color="white", ec=INK, lw=1.2)
a.fill([2.0, 2.3, 8.95, 9.28, 9.2, 2.2], [2.2, 2.45, 2.3, 1.95, 1.75, 1.75], color="white", ec=INK, lw=1.2)
a.fill([2.05, 9.25, 9.2, 2.2], [1.98, 1.9, 1.75, 1.75], color=BLUE, alpha=0.7, lw=0)
a.plot([2.15, 2.15], [5.0, 2.4], color=BLUE, lw=2)
a.plot([0.2, 1.2, 2.1], [6.1, 6.08, 5.1], color=BLUE, lw=2)
a.plot([5.1, 5.05], [5.0, 4.35], color=INK, lw=2)
for q, h, k in ((4.0, 0.35, 0.2), (4.5, 0.25, 0.3), (6.0, 0.35, 0.3)):
    a.fill([q - .09, q + .09, q], [4.35, 4.35, 4.35 - h], color=INK)
    a.fill([q - .11, q + .11, q], [3.4, 3.4, 3.4 + k], color=INK)
a.plot([0, 9.3], [2.0, 1.85], color=BLUE, lw=1.1, ls="--")
a.plot([9.3, 10.6], [1.85, 1.8], color=BLUE, lw=2.5)
T = dict(fontsize=8.5)
a.text(0.1, 6.35, "sinking stream", **T); a.text(5.1, 6.25, "doline", ha="center", **T)
a.text(5.0, 3.05, "dry cave, speleothems", ha="center", va="center", **T)
a.text(5.4, 2.62, "active passage", ha="center", va="center", **T)
a.text(0.1, 1.35, "water table", color=BLUE, **T); a.text(9.35, 2.05, "spring", **T)
a.text(4.4, 1.15, "limestone", **T); a.text(4.2, 0.2, "insoluble rock", color="white", **T)
a.set_xlim(0, 10.9); a.set_ylim(0, 6.9); a.axis("off")

# Right: calcite equilibrium, ideal solution, 25 C
K = 3.3e-9 * 4.3e-7 * 0.034 / 4.7e-11
c = lambda q: (K * q / 4) ** (1 / 3) * 100.09e3
q = 0.035 * np.linspace(0, 1, 40) ** 2.5
b.plot(q * 1e3, c(q), color=BLUE, lw=2.2)
p1, p2 = 4.25e-4, 0.02
b.plot([p1 * 1e3, p2 * 1e3], [c(p1), c(p2)], color=INK, lw=1, ls="--")
b.plot([p1 * 1e3, p2 * 1e3], [c(p1), c(p2)], "o", color=RED, ms=6)
b.plot([(p1 + p2) / 2e-3], [(c(p1) + c(p2)) / 2], "s", color=INK, ms=6)
b.annotate("open air", (p1 * 1e3, c(p1)), (2.2, 34), fontsize=9)
b.annotate("soil air", (p2 * 1e3, c(p2)), (19.5, 184), fontsize=9, ha="right")
b.annotate("equal mixture", ((p1 + p2) / 2e-3, (c(p1) + c(p2)) / 2), (12.5, 100), fontsize=9, va="center")
b.text(1.2, 205, "deposits", fontsize=9); b.text(17, 45, "dissolves", fontsize=9)
b.set_xlabel(r"$p(\mathrm{CO_2})$ (mbar)"); b.set_ylabel(r"dissolved $\mathrm{CaCO_3}$ (mg/L)")
b.set_xlim(0, 35); b.set_ylim(0, 230); b.set_xticks([0, 10, 20, 30]); b.set_yticks([0, 100, 200])
fig.tight_layout()
save(fig)
