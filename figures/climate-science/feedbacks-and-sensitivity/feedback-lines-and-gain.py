import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, (a, b) = plt.subplots(1, 2, figsize=(8.4, 3.5), layout="constrained")
F = 3.93
for l, c in ((-3.3, BLUE), (-1.81, GREEN), (-1.16, RED)):
    T = np.array([0, -F / l])
    a.plot(T, F + l * T, color=c, label=rf"$\lambda={l:g}$")
    a.plot(T[1], 0, "o", color=c, ms=5, clip_on=False)
a.legend(loc="upper right")
a.text(.12, 4.05, r"$\Delta F$")
a.set(xlabel=r"warming $\Delta T$ (K)", ylabel="imbalance $N$ (W/m$^2$)", xlim=(0, 4), ylim=(0, 4.5))
f = np.linspace(-.2, .84, 120)
g = lambda f: F / 3.3 / (1 - f)
b.plot(f, g(f), color=INK)
for x in (.4, .5, .6, .7):
    b.plot([x, x, -.2], [0, g(x), g(x)], color=OCHRE, lw=.9, ls="--")
b.plot(0, g(0), "o", color=BLUE, ms=5)
b.annotate("Planck only", (0, g(0)), xytext=(-8, -18), textcoords="offset points", color=BLUE)
b.set(xlabel="feedback factor $f$", ylabel=r"$\Delta T$ for doubled CO$_2$ (K)", xlim=(-.2, .9), ylim=(0, 7))
save(fig)
