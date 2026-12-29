import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, ax = plt.subplots(figsize=(6, 3.8))
a = np.linspace(0, np.sqrt(0.5), 80) ** 2
b = np.linspace(0.5, 1, 40)
ax.plot(a, np.sqrt(a) / 2, color=BLUE)
ax.plot(b, np.sqrt(b) / 2 + 0.5, color=BLUE)
lo = np.sqrt(0.5) / 2
ax.plot([0.5, 0.5], [lo, lo + 0.5], color=RED, ls="--")
ax.plot([0.5], [lo], "o", mfc="white", color=BLUE)
ax.plot([0.5], [lo + 0.5], "o", color=BLUE)
ax.text(0.52, 0.58, "jump $1/2$", color=RED)
ax.text(0.17, 0.12, "slope $1/(4\\sqrt{t})$", color=BLUE)
ax.set_xlim(0, 1.03)
ax.set_ylim(0, 1.05)
ax.set_xlabel("$t$")
ax.set_ylabel("$F(t)$")
fig.tight_layout()
save(fig)
