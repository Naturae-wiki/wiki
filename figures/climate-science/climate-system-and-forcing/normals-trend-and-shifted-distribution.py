import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, (a, b) = plt.subplots(1, 2, figsize=(9, 3.6), layout="constrained")
rng = np.random.default_rng(4)
t = np.arange(1961, 2021)
x = 0.019 * (t - 1961) + rng.normal(0, 0.1, t.size)
x -= x[:30].mean()
a.plot(t, x, color=INK, lw=1)
for s, c in zip((1961, 1971, 1981, 1991), (BLUE, GREEN, OCHRE, RED)):
    m = x[(t >= s) & (t < s + 30)].mean()
    a.plot([s, s + 29], [m, m], color=c, lw=2.5)
    a.text(s + 29.8, m, f"{s}–{s + 29}", color=c, va="center", fontsize=8)
a.set(xlim=(1959, 2033), xlabel="simulated year", ylabel="anomaly (K)")
a.set_xticks([1960, 1980, 2000, 2020])
z = np.linspace(-4, 5, 91)
g = lambda m: np.exp(-(z - m)**2 / 2) / np.sqrt(2 * np.pi)
for m, c, ls in ((0, BLUE, "-"), (1, RED, "--")):
    b.plot(z, g(m), color=c, ls=ls)
q = z >= 2
b.fill_between(z[q], g(1)[q], color=RED, alpha=0.3, lw=0)
b.fill_between(z[q], g(0)[q], color=BLUE, alpha=0.6, lw=0)
b.axvline(2, color=INK, lw=0.8, ls=":")
b.text(2.1, 0.40, "threshold", fontsize=9)
b.text(-1.2, 0.30, "before", color=BLUE, ha="right")
b.text(2.15, 0.27, "after", color=RED)
b.text(3.0, 0.10, "2.3% → 15.9%", fontsize=9)
b.set(xlabel=r"$(x-\mu)/\sigma$", ylabel="probability density", ylim=(0, 0.45), xlim=(-4, 5))
save(fig)
