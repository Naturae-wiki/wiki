import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

f, tau = np.array([0.25, 0.35, 0.40]), np.array([1e12, 300.0, 20.0])


def R(t):
    """Share of a unit pulse still in (or missing from) the air after t years."""
    return (f * np.exp(-np.maximum(t, 0)[:, None] / tau)).sum(1) * (t >= 0)


fig, (a, b) = plt.subplots(1, 2, figsize=(8.4, 3.6), layout="constrained")
t = np.sort(np.concatenate([np.linspace(0, 200, 81), [39.999]]))
a.plot(t, -R(t), color=BLUE)
m = t >= 39.99
a.plot(t[m], (-R(t) + R(t - 40))[m], color=RED)
a.axhline(0, color=INK, lw=0.8, ls=":")
a.text(110, -0.63, "stored for good", color=BLUE)
a.text(75, 0.40, "leaked at year 40", color=RED)
print("R at 1, 10, 50, 100:", R(np.array([1.0, 10, 50, 100])).round(3), "after leak", (-R(np.array([60.])) + R(np.array([20.]))).round(3))
a.set(xlabel="years after removing 1 t", ylabel=r"change of CO$_2$ in air (t)", xlim=(0, 200), ylim=(-1.05, 0.65))
a.text(0.97, 0.97, "(a)", transform=a.transAxes, va="top", ha="right")
x = np.logspace(-4, 0, 60)
w = lambda x: 8.314 * 298.15 * np.log(1 / x) / 0.04401 / 3.6e3
b.semilogx(x, w(x), color=INK)
for xx, c, l in ((4.2e-4, BLUE, "air"), (0.1, RED, "10 %")):
    b.plot(xx, w(xx), "o", color=c)
    b.text(xx * 1.4, w(xx) + 3, l, color=c)
    print(l, w(xx))
b.set(xlabel=r"mole fraction of CO$_2$", ylabel="minimum work (kWh/t)", xlim=(1e-4, 1), ylim=(0, 160))
b.minorticks_off()
b.text(0.97, 0.97, "(b)", transform=b.transAxes, va="top", ha="right")
save(fig)
