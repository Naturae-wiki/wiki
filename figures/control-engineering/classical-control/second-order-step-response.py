"""Unit-step responses of the standard second-order system, with the time-domain measures."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, save


def step(z, t):
    if z < 1:
        w = np.sqrt(1 - z * z)
        return 1 - np.exp(-z * t) * (np.cos(w * t) + z / w * np.sin(w * t))
    if z == 1:
        return 1 - np.exp(-t) * (1 + t)
    r = np.sqrt(z * z - 1); p, q = z - r, z + r
    return 1 - (q * np.exp(-p * t) - p * np.exp(-q * t)) / (q - p)


plt.rcParams["path.simplify_threshold"] = 0.4
fig, (a, b) = plt.subplots(2, 1, figsize=(7.2, 7.2), gridspec_kw=dict(hspace=0.32))
z = 0.4; w = np.sqrt(1 - z * z); t = np.linspace(0, 14, 180)
a.axhspan(0.98, 1.02, color=OCHRE, alpha=0.35, lw=0)
a.plot(t, 1 + np.exp(-z * t) / w, color=INK, lw=0.9, ls="--")
a.plot(t, 1 - np.exp(-z * t) / w, color=INK, lw=0.9, ls="--")
a.plot(t, step(z, t), color=RED)
tp = np.pi / w; M = np.exp(-np.pi * z / w)
fine = np.linspace(0, 40, 400001); y = step(z, fine)
t1, t9 = fine[np.argmax(y >= .1)], fine[np.argmax(y >= .9)]
ts = fine[np.nonzero(abs(y - 1) > .02)[0][-1]]
for x in (t1, t9):
    a.plot([x, x], [0, step(z, np.array([x]))[0]], color=BLUE, lw=0.9)
a.annotate("", (t1, 0.05), (t9, 0.05), arrowprops=dict(arrowstyle="<->", color=BLUE, shrinkA=0, shrinkB=0))
a.text(t9 + 0.15, 0.05, "$t_r$", color=BLUE, va="center")
a.plot([tp, tp], [0, 1 + M], color=INK, lw=0.9, ls=":")
a.text(tp + 0.12, 0.35, "$t_p$")
a.annotate("", (tp, 1), (tp, 1 + M), arrowprops=dict(arrowstyle="<->", color=INK, shrinkA=0, shrinkB=0))
a.text(tp + 0.18, 1.1, "$M_p$", va="center")
a.plot([ts, ts], [0, 0.98], color=INK, lw=0.9, ls=":")
a.text(ts + 0.12, 0.35, "$t_s$")
a.text(1.75, 1.62, "envelope")
a.text(11.6, 1.07, "\u00b12% band")
a.set(xlim=(0, 14), ylim=(0, 1.8), ylabel="$y/K$", xlabel=r"$\omega_n t$   (here $\zeta = 0.4$)")
for z_, c, ls in ((0.2, RED, "-"), (0.5, BLUE, "--"), (1.0, INK, "-"), (2.0, GREEN, "-.")):
    b.plot(t, step(z_, t), color=c, ls=ls, label=rf"$\zeta = {z_}$")
b.axhline(1, color=INK, lw=0.6)
b.set_yticks([0, 0.5, 1, 1.5])
b.legend(loc="lower right", ncol=2)
b.set(xlim=(0, 14), ylim=(0, 1.7), ylabel="$y/K$", xlabel=r"$\omega_n t$")
if __name__ == "__main__":
    save(fig)
    print("fig z=.4", t1, t9, tp, M, ts)
    f = np.linspace(0, 60, 600001)
    for Z in (.2, .3, .4, .5, .591, .6, .7, .78, .8, .9, 1., 2., 5.):
        y = step(Z, f); s = f[np.nonzero(abs(y - 1) > .02)[0][-1]]
        print(Z, "PO", 100 * (y.max() - 1), "tr", f[np.argmax(y >= .9)] - f[np.argmax(y >= .1)], "ts", s, "env ln50/z", np.log(50) / Z, "4/z", 4 / Z)
