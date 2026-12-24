import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, (a, b) = plt.subplots(1, 2, figsize=(7.2, 3.8))
x = np.linspace(0, 1, 80)
a.fill_between(x, x ** 2, x, color=BLUE, alpha=0.18, lw=0)
a.plot(x, x, color=BLUE)
a.plot(x, x ** 2, color=RED)
u = 0.6
a.fill_between([u - 0.025, u + 0.025], [u ** 2] * 2, [u] * 2, color=INK, alpha=0.6, lw=0)
a.text(0.42, 0.54, "$y=x$", color=BLUE, ha="right")
a.text(0.74, 0.42, "$y=x^2$", color=RED)
a.set(xlim=(0, 1.05), ylim=(0, 1.05), xticks=[0, 0.5, 1], yticks=[0, 0.5, 1], xlabel="$x$", ylabel="$y$")
t = np.linspace(0, 4, 100)
b.plot(t, t ** 1.5, color=RED)
v = np.array([0, 2, 4])
b.plot(v, v ** 1.5, color=BLUE, ls="--", marker="o", lw=1.6)
b.text(2.75, 3.6, "$y=x^{3/2}$", color=RED)
b.text(1.9, 3.6, "polygon", color=BLUE, ha="right")
b.set(xlim=(0, 4.2), ylim=(0, 8.4), xticks=[0, 2, 4], yticks=[0, 4, 8], xlabel="$x$")
fig.tight_layout()
save(fig)
