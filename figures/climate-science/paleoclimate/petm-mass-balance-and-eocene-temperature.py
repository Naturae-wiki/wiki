import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

M0 = 38400 + 720
fig, (a, b) = plt.subplots(1, 2, figsize=(9.2, 3.8))
d = np.linspace(-65, -15, 80)
a.axhspan(2, 7, color=OCHRE, alpha=0.22, lw=0)
for s, c in ((2, BLUE), (3, RED)):
    a.plot(d, M0 * s / (-s - d) / 1000, color=c)
a.text(-23.5, 8.3, "3‰", color=RED, ha="right")
a.text(-20, 2.9, "2‰", color=BLUE)
a.text(-63, 6.2, "published range", color=INK, fontsize=10)
a.set(xlabel=r"$\delta^{13}$C of the source (‰)", ylabel="carbon added (thousand Gt)", xlim=(-65, -15), ylim=(0, 10))
a.text(0.0, 1.03, "a", transform=a.transAxes, weight="bold")
R = [("latest\nPaleocene", 22.3, 28.3, BLUE), ("PETM", 27.2, 34.5, RED), ("Early Eocene\nOptimum", 23.2, 29.7, OCHRE)]
for i, (n, lo, hi, c) in enumerate(R):
    b.bar(i, hi - lo, bottom=lo, width=0.45, color=c, alpha=0.85)
b.axhline(15, color=INK, ls="--", lw=1.2)
b.text(-0.4, 15.5, "present", fontsize=10)
b.set_xticks(range(3), [r[0] for r in R], fontsize=10)
b.set(ylabel="global mean temperature (°C)", ylim=(10, 37), xlim=(-0.5, 2.5))
b.text(0.0, 1.03, "b", transform=b.transAxes, weight="bold")
fig.tight_layout()
save(fig)
