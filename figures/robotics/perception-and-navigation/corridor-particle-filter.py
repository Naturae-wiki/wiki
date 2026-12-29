import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, arrow, bare, save

doors, half, L, step, sm = np.array([3., 7., 14.]), 0.5, 20.0, 4.0, 0.3
N = 2000
rng = np.random.default_rng(4)
near = lambda x: np.min(np.abs(x[:, None] - doors), 1) < half
like = lambda x: np.where(near(x), 0.8, 0.1)      # P(sensor says "door" | x)

def resample(x, w):
    c = np.cumsum(w / w.sum())
    return x[np.minimum(np.searchsorted(c, (rng.random() + np.arange(len(x))) / len(x)), len(x) - 1)]

x = rng.uniform(0, L, N)
w = like(x); neff1 = w.sum()**2 / (w**2).sum()
x1 = resample(x, w)
x2 = x1 + step + rng.normal(0, sm, N)
w = np.where(x2 <= L, like(x2), 0); neff2 = w.sum()**2 / (w**2).sum()
x3 = resample(x2, w)

# exact solution on a fine grid
g = np.arange(0.005, 26, 0.01)
def nrm(p): return p / p.sum() / 0.01
p1 = nrm(np.where(g < L, like(g), 0))
ker = np.exp(-0.5 * (np.arange(-150, 151) * 0.01 / sm)**2); ker /= ker.sum()
sh = np.zeros_like(p1); sh[400:] = p1[:-400]
p2 = np.convolve(sh, ker, "same")
p3 = nrm(np.where(g < L, p2 * like(g), 0))

fig, ax = plt.subplots(3, 1, figsize=(8.2, 5.4), sharex=True)
bins = np.arange(0, 20.01, 0.5)
for a, xs, p, lab, ym in zip(ax, (x1, x2, x3), (p1, p2, p3),
                             ("1. first door", "2. move of 4 m", "3. second door"), (0.3, 0.3, 0.75)):
    h = np.histogram(xs, bins)[0] / N / 0.5
    a.stairs(h, bins, fill=True, color=BLUE, alpha=0.35)
    a.stairs([p[(g > u) & (g < u + .5)].mean() for u in bins[:-1]], bins, color=INK, lw=1.2, baseline=None)
    for d in doors: a.plot([d - half, d + half], [0, 0], color=RED, lw=7, solid_capstyle="butt", clip_on=False)
    a.set_ylim(0, ym); a.set_xlim(0, L); a.set_yticks([0, 0.2] if ym < 0.5 else [0, 0.5]); a.set_title(lab, loc="left", fontsize=11)
ax[1].set_ylabel("density (1/m)")
ax[2].set_xlabel("position x (m)")
ax[2].set_xticks([0, 3, 7, 14, 20])
if __name__ == "__main__":
    print("evidence", .15 * .8 + .85 * .1, "in doors", .12 / .205, "each", .04 / .205, "neff frac exact", .205**2 / (.15 * .64 + .85 * .01), "sim", neff1 / N, neff2 / N)
    print("density door/else", p1[(g > 3) & (g < 3.2)].mean(), p1[(g > 5) & (g < 5.2)].mean())
    for nm, xs, p in (("1", x1, p1), ("2", x2, p2), ("3", x3, p3)):
        print(nm, "off corridor", (xs > L).mean(), p[g > L].sum() * .01)
        for d in doors: print("  door", d, "sim", (abs(xs - d) < half).mean(), "exact", p[abs(g - d) < half].sum() * .01)
        for lo, hi in ((6, 8), (10, 12), (17, 19)): print("  ", lo, hi, (abs(xs - (lo + hi) / 2) < 1).mean(), p[(g > lo) & (g < hi)].sum() * .01)
    print("binomial se at .5", (.25 / N)**.5)
    wv = np.array([.05, .40, .10, .15, .30]); print("neff5", 1 / (wv**2).sum(), np.searchsorted(np.cumsum(wv), .08 + .2 * np.arange(5)) + 1)
    r = np.array([2.0, 2.2, 2.5]); l = np.exp(-(r - 2.1)**2 / 2 / .01); print("range lik", l / l.sum(), l)
fig.tight_layout()
save(fig)
