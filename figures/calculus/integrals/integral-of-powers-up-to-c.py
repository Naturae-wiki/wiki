import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, ax = plt.subplots()
c = np.linspace(1, 20, 150)
ax.plot(c, np.log(c), color=RED)
ax.plot(c, 2 * (1 - c ** -0.5), color=OCHRE)
ax.plot(c, 1 - 1 / c, color=BLUE)
ax.axhline(2, color=OCHRE, lw=1, ls="--")
ax.axhline(1, color=BLUE, lw=1, ls="--")
ax.text(15, 2.85, "$p=1$", color=RED, ha="right")
ax.text(17, 1.42, "$p=3/2$", color=OCHRE, va="top", ha="center")
ax.text(17, 0.84, "$p=2$", color=BLUE, va="top", ha="center")
ax.set(xlim=(1, 20), ylim=(0, 3.2), xlabel="$c$", ylabel=r"integral of $x^{-p}$ from 1 to $c$", xticks=[1, 5, 10, 15, 20], yticks=[0, 1, 2, 3])
save(fig)
