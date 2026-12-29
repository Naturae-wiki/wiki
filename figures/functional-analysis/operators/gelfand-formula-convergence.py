import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

a = np.array([[0.5, 10.0], [0.0, 0.5]])
n = np.unique(np.round(np.logspace(0, np.log10(300), 28)).astype(int))
y = [np.linalg.norm(np.linalg.matrix_power(a, k), 2) ** (1 / k) for k in n]
fig, ax = plt.subplots(figsize=(6, 3.4))
ax.loglog(n, y, "o", color=BLUE, ms=5)
ax.axhline(0.5, color=RED, lw=1.5)
ax.text(1, 0.54, r"$r(a)=1/2$", color=RED)
ax.text(4.2, 2.6, r"$\|a^n\|^{1/n}$", color=BLUE)
ax.set_xlabel(r"$n$")
ax.set_xticks([1, 10, 100], ["1", "10", "100"])
ax.set_yticks([0.5, 1, 2, 5, 10], ["0.5", "1", "2", "5", "10"])
ax.minorticks_off()
ax.set_ylim(0.42, 14)
save(fig)
