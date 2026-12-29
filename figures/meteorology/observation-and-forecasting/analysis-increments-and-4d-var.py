import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, arrow, bare, save

rng = np.random.default_rng(4)
fig, (a, b) = plt.subplots(1, 2, figsize=(10, 4.2))

# Left: optimal interpolation of three temperature readings along a 2000 km line (invented data)
x = np.linspace(0, 2000, 41)
sb, so, L = 1.5, 1.0, 200.0
corr = lambda p, q: np.exp(-np.subtract.outer(p, q) ** 2 / (2 * L**2))
xb = 12 + 3 * np.sin(2 * np.pi * x / 2500)
xo = np.array([400.0, 600.0, 1450.0])
y = np.array([17.0, 16.6, 8.2])
BHt = sb**2 * corr(x, xo)
S = sb**2 * corr(xo, xo) + so**2 * np.eye(3)
xa = xb + BHt @ np.linalg.solve(S, y - np.interp(xo, x, xb))
sa = np.sqrt(sb**2 - np.einsum("ij,ji->i", BHt, np.linalg.solve(S, BHt.T)))
a.fill_between(x, xa - sa, xa + sa, color=RED, alpha=0.2, lw=0)
a.plot(x, xb, "--", color=BLUE, label="background")
a.plot(x, xa, color=RED, label="analysis")
a.errorbar(xo, y, yerr=so, fmt="o", color=INK, ms=5, lw=1.2, label="readings")
a.set(xlabel="distance (km)", ylabel="temperature (°C)", xticks=[0, 1000, 2000], yticks=[8, 12, 16], ylim=(5, 21.5))
a.legend(fontsize=9, loc="upper right")
print("OI sd at obs", sa[[8, 12, 29]].round(2), "far", sa[-1].round(2), "analysis", xa[[8, 12, 29]].round(2))


# Right: 4D-Var for the Lorenz system, only the first variable observed
def run(v, n, dt=0.01):
    f = lambda s: np.array([10 * (s[1] - s[0]), s[0] * (28 - s[2]) - s[1], s[0] * s[1] - 8 / 3 * s[2]])
    out = [v]
    for _ in range(n):
        k1 = f(v); k2 = f(v + dt / 2 * k1); k3 = f(v + dt / 2 * k2); k4 = f(v + dt * k3)
        v = v + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        out.append(v)
    return np.array(out)


truth0 = run(np.array([1.0, 1.0, 20.0]), 1000)[-1]
N, W = 240, 120                                      # total steps, assimilation window
truth = run(truth0, N)
back0 = truth0 + np.array([2.0, -2.0, 2.0])          # background error, standard deviation 2
idx = np.arange(10, W + 1, 10)
obs = truth[idx, 0] + rng.normal(0, 1, len(idx))
res = lambda v: np.r_[(v - back0) / 2.0, run(v, W)[idx, 0] - obs]
v = back0.copy()
for _ in range(12):                                  # Gauss-Newton iterations on J
    r = res(v)
    J = np.array([(res(v + 1e-5 * e) - r) / 1e-5 for e in np.eye(3)]).T
    step = np.linalg.lstsq(J, -r, rcond=None)[0]
    while (res(v + step) ** 2).sum() > (r**2).sum() and abs(step).max() > 1e-8:
        step /= 2
    v = v + step
print("J before, after", 0.5 * (res(back0) ** 2).sum(), 0.5 * (res(v) ** 2).sum(), "errors", v - truth0, back0 - truth0)
t = np.arange(N + 1) * 0.01
k = slice(None, None, 6)
bt, an = run(back0, N), run(v, N)
b.axvspan(0, W * 0.01, color=INK, alpha=0.08, lw=0)
b.plot(t[k], truth[k, 0], ":", color=INK, lw=2.4, label="truth")
b.plot(t[k], bt[k, 0], "--", color=BLUE, lw=1.7, label="background")
b.plot(t[k], an[k, 0], color=RED, lw=1.7, label="4D-Var")
b.plot(t[idx], obs, "o", color=INK, ms=4)
b.set(xlabel="time", ylabel="x", xticks=[0, 1, 2], yticks=[-20, 0, 20], ylim=(-22, 34))
b.text(0.6, -21, "window", ha="center", fontsize=9)
b.legend(fontsize=9, loc="upper right", ncol=3, handlelength=1.6, columnspacing=1)
rms = lambda q, s: np.sqrt(((q - truth)[s] ** 2).mean(0))
print("rms window bg/an", rms(bt, slice(0, W + 1)).round(2), rms(an, slice(0, W + 1)).round(2))
print("rms forecast bg/an", rms(bt, slice(W, N)).round(2), rms(an, slice(W, N)).round(2))
fig.tight_layout()
save(fig)
