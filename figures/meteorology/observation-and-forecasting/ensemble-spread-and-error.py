import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, arrow, bare, save

rng = np.random.default_rng(7)
DT, EPS, N = 0.01, 0.5, 20                          # time step, analysis error, ensemble size


def step(v):
    f = lambda s: np.array([10 * (s[1] - s[0]), s[0] * (28 - s[2]) - s[1], s[0] * s[1] - 8 / 3 * s[2]])
    k1 = f(v); k2 = f(v + DT / 2 * k1); k3 = f(v + DT / 2 * k2); k4 = f(v + DT * k3)
    return v + DT / 6 * (k1 + 2 * k2 + 2 * k3 + k4)


C = 2000                                             # independent cases on the attractor
truth = rng.normal(0, 5, (3, C)) + np.array([0, 0, 25.0])[:, None]
for _ in range(2000):
    truth = step(truth)
clim = truth[0].std()
ana = truth + EPS * rng.normal(size=(3, C))          # analysis = truth + error
mem = ana[:, None, :] + EPS * rng.normal(size=(3, N, C))   # members = analysis + perturbations
T = 800
X, M = np.zeros((T + 1, C)), np.zeros((T + 1, N, C), dtype=np.float32)
X[0], M[0] = truth[0], mem[0]
for i in range(T):
    truth, mem = step(truth), step(mem)
    X[i + 1], M[i + 1] = truth[0], mem[0]
sd = M.std(1, ddof=1)
mean_err = np.sqrt(((M.mean(1) - X) ** 2).mean(1))
one_err = np.sqrt(((M[:, 0] - X) ** 2).mean(1))
spread = np.sqrt((sd**2).mean(1))
print("climate sd", clim, "sqrt2", clim * 2**0.5)
for i in (0, 100, 200, 300, 500, 800):
    print(i / 100, "mean err %.2f single %.2f spread %.2f" % (mean_err[i], one_err[i], spread[i]))
i = 150                                              # spread-skill at time 1.5
o = np.argsort(sd[i]); e = (M[i].mean(0) - X[i]) ** 2
for q in (o[: C // 4], o[-C // 4:]):
    print("quartile spread %.2f error %.2f" % (np.sqrt((sd[i][q] ** 2).mean()), np.sqrt(e[q].mean())))
fr = (M[i] > 0).mean(0); ev = X[i] > 0
for lo, hi in ((0, .05), (.2, .4), (.4, .6), (.6, .8), (.95, 1.01)):
    s = (fr >= lo) & (fr < hi); print("prob x>0 in", lo, hi, "n", s.sum(), "mean p %.2f freq %.2f" % (fr[s].mean(), ev[s].mean()))

fig, ax = plt.subplots(1, 3, figsize=(10, 3.7), gridspec_kw=dict(width_ratios=[1, 1, 1.15]))
s200 = sd[:201].max(0)
cases = (np.argsort(s200)[40], np.argsort(s200)[-700])
k = np.arange(0, 201, 8)
for a, c, t in zip(ax, cases, ("predictable start", "sensitive start")):
    a.plot(k * DT, M[k][:, :6, c], color=BLUE, lw=0.8)
    a.plot(k * DT, X[k, c], "--", color=RED, lw=2.2)
    a.set(title=t, xlabel="time", ylim=(-21, 21), xticks=[0, 1, 2], yticks=[-20, 0, 20])
ax[0].set_ylabel("x")
a = ax[2]
k = np.arange(0, T + 1, 40)
a.plot(k * DT, one_err[k], "-.", color=INK, lw=1.6)
a.plot(k * DT, mean_err[k], color=RED, lw=2.2)
a.plot(k[::2] * DT, spread[k[::2]], "o", color=BLUE, ms=4.5)
a.text(8, 12.1, "one member", ha="right", va="bottom", fontsize=9.5)
a.text(8, 7, "mean (line)\nand spread (dots)", ha="right", va="top", fontsize=9.5)
a.set(xlabel="lead time", ylabel="error", xticks=[0, 4, 8], yticks=[0, 5, 10], ylim=(0, 14))
fig.tight_layout()
save(fig)
