import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

# Left: Poisson kernel. Right: level lines of u = 1/2 + arctan(2y/(1-x^2-y^2))/pi,
# i.e. x^2 + (y + a)^2 = 1 + a^2 with a = 1/tan(pi (u - 1/2)).
fig, (a, b) = plt.subplots(1, 2, figsize=(7.8, 3.7))
p = np.linspace(-np.pi, np.pi, 181)
for r, c, ls in ((0.3, GREEN, ":"), (0.6, BLUE, "--"), (0.8, RED, "-")):
    a.plot(p, (1 - r * r) / (1 - 2 * r * np.cos(p) + r * r), color=c, ls=ls, label=f"$r={r}$")
a.set_xticks([-np.pi, 0, np.pi], [r"$-\pi$", "$0$", r"$\pi$"])
a.set_xlabel(r"$\psi$")
a.set_ylabel(r"$P_r(\psi)$")
a.set_ylim(0, 9.5)
a.legend(frameon=False, fontsize=9)
q = np.linspace(0, 2 * np.pi, 121)
b.plot(np.cos(q), np.sin(q), color=INK, lw=2.4)
x = np.linspace(-1, 1, 81)
for k in range(1, 10):
    u = k / 10
    if k == 5:
        y = 0 * x
    else:
        m = 1 / np.tan(np.pi * (u - 0.5))
        y = -m + np.sign(m) * np.sqrt(1 + m * m - x * x)
    b.plot(x, y, color=RED if k > 5 else BLUE if k < 5 else INK, lw=1.4)
    if k in (3, 5, 7):
        b.text(0, y[40], f"{u:g}", ha="center", va="center", fontsize=9,
               bbox=dict(fc="white", ec="none", pad=1))
b.plot([-1, 1], [0, 0], "o", color=INK, ms=5)
b.text(0, 1.06, "$g=1$", ha="center", va="bottom")
b.text(0, -1.06, "$g=0$", ha="center", va="top")
bare(b)
b.set_ylim(-1.3, 1.3)
save(fig)
