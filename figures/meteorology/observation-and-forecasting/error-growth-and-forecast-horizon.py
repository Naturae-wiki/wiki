"""Loss of predictability: two Lorenz runs from rounded data, and logistic error growth with a five-day doubling time."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, OCHRE, arrow, bare, save


def f(s):
    x, y, z = s
    return np.array([10 * (y - x), 28 * x - y - x * z, x * y - 8 / 3 * z])


def run(s, n, h=.005):
    out = [s]
    for _ in range(n):
        k1 = f(s); k2 = f(s + h / 2 * k1); k3 = f(s + h / 2 * k2); k4 = f(s + h * k3)
        s = s + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        out.append(s)
    return np.array(out)


s = run(np.array([1., 1, 20]), 6000)[-1]
A, B = run(s, 2600), run(np.round(s, 3), 2600)
t = np.arange(2601) * .005
fig, (a, b) = plt.subplots(1, 2, figsize=(9, 3.8), gridspec_kw=dict(width_ratios=[1.25, 1]))
a.plot(t[::14], A[::14, 0], color=INK, lw=1.5, label="full precision")
a.plot(t[::14], B[::14, 0], "--", color=RED, lw=1.5, label="rounded")
a.set(xlabel="time units", ylabel="x", xticks=[0, 5, 10], yticks=[-20, 0, 20], ylim=(-22, 31),
      title="Two Lorenz runs")
a.legend(fontsize=9, frameon=False, loc="upper left", ncol=2)
r = np.log(2) / 5
d = np.linspace(0, 40, 17)
for e0, st, col in ((.1, "-", RED), (.05, "--", BLUE), (.025, "-.", INK)):
    e = e0 / (e0 + (1 - e0) * np.exp(-r * d))
    b.plot(d, e, st, color=col, lw=1.7, label=f"start at {100 * e0:g}%")
b.axhline(.5, color=INK, lw=.9, ls=":")
b.set(xlabel="time (days)", ylabel="relative error", xticks=[0, 10, 20, 30, 40],
      yticks=[0, .5, 1], ylim=(0, 1.03), xlim=(0, 40), title="Error growth")
b.legend(fontsize=9, frameon=False, loc="lower right")
fig.tight_layout()
save(fig)
