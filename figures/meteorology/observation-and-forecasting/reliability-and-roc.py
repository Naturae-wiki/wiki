"""Reliability diagram and ROC curve of 200 invented rain forecasts."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, OCHRE, arrow, bare, save
p = np.array([.1, .3, .5, .7, .9])
n = np.array([80, 40, 30, 30, 20])
k = np.array([4, 8, 12, 18, 18])
m = k.sum() / n.sum()
fig, (a, b) = plt.subplots(1, 2, figsize=(8.6, 4.2))
a.plot([0, 1], [0, 1], "--", color=INK, lw=1)
a.axhline(m, color=INK, lw=1, ls=":")
a.plot(p, k / n, "o-", color=RED, lw=1.6)
for x, y, c in zip(p, k / n, n):
    a.annotate(str(c), (x, y), xytext=(7, -13) if c < 80 else (9, -2), textcoords="offset points", fontsize=9)
a.text(.02, m + .02, "base rate 0.30", fontsize=9)
a.text(.55, .66, "perfect", fontsize=9, ha="right")
a.set(xlim=(0, 1), ylim=(0, 1), xlabel="forecast probability", ylabel="observed frequency",
      xticks=[0, .5, 1], yticks=[0, .5, 1], aspect="equal", title="Reliability diagram")
H = [k[i:].sum() / k.sum() for i in range(5)] + [0]
F = [(n - k)[i:].sum() / (n - k).sum() for i in range(5)] + [0]
b.plot([0, 1], [0, 1], "--", color=INK, lw=1)
b.plot(F, H, "s-", color=BLUE, lw=1.6)
for i in range(1, 5):
    b.annotate(f"{p[i]:.1f}", (F[i], H[i]), xytext=(9, -9), textcoords="offset points", fontsize=9)
b.text(.62, .5, "no skill", fontsize=9)
b.text(.2, .04, "label: lowest probability\nwith a warning", fontsize=9)
b.set(xlim=(0, 1), ylim=(0, 1.03), xlabel="false alarm rate F", ylabel="hit rate H",
      xticks=[0, .5, 1], yticks=[0, .5, 1], aspect="equal", title="ROC curve")
fig.tight_layout()
save(fig)
