import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, ax = plt.subplots(figsize=(5.8, 3.2))
e = np.e
x = np.linspace(1, e, 80)
y = np.linspace(0, 1, 80)
ax.fill_between(x, np.log(x), color=BLUE, alpha=0.35, lw=0)
ax.fill_betweenx(y, 0, np.exp(y), color=OCHRE, alpha=0.35, lw=0)
ax.plot([0, e, e], [1, 1, 0], color=INK, lw=1)
ax.plot(x, np.log(x), color=INK, lw=2)
ax.text(0.75, 0.5, r"$\int_0^1 e^y\,dy=e-1$", ha="center", va="center", fontsize=12)
ax.text(2.14, 0.28, r"$\int_1^e \ln x\,dx=1$", ha="center", va="center", fontsize=11)
ax.set_xticks([0, 1, e], ["0", "1", "$e$"])
ax.set_yticks([0, 1])
ax.set_xlabel("$v=x$")
ax.set_ylabel(r"$u=\ln x$")
ax.set_xlim(0, 3)
ax.set_ylim(0, 1.15)
fig.tight_layout()
save(fig)
