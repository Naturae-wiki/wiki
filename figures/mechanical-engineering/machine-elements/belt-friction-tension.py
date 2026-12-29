import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

# Left: flat belt, wrap 165 deg, mu = 0.3; tension drawn as radial height. Right: ratio against wrap angle
mu, wrap = .3, np.radians(165)
T2 = 500 / (np.exp(mu * wrap) - 1)
fig, (a, b) = plt.subplots(1, 2, figsize=(8.6, 4.2), width_ratios=(1.15, 1))
c = np.linspace(0, 2 * np.pi, 50)
a.plot(np.cos(c), np.sin(c), color=INK, lw=1)
a.plot(0, 0, "+", color=INK)
t = np.linspace(0, wrap, 20)
s = np.pi / 2 - wrap / 2 + t          # polar angle, from the slack end to the tight end
ux, uy = np.cos(s), np.sin(s)
R = 1 + T2 * np.exp(mu * t) / 864.3
a.fill(np.concatenate([ux, (R * ux)[::-1]]), np.concatenate([uy, (R * uy)[::-1]]), color=BLUE, alpha=.22, lw=0)
a.plot(R * ux, R * uy, color=BLUE)
for i in (5, 10, 15):
    a.plot([ux[i], R[i] * ux[i]], [uy[i], R[i] * uy[i]], color=BLUE, lw=.8)
a.plot(ux, uy, color=RED, lw=3.5)
for i, sg, F in ((0, 1, 364.3), (-1, -1, 864.3)):
    d = np.array([uy[i], -ux[i]]) * sg   # leaving direction of the straight run
    L = 1.6 * F / 864.3
    arrow(a, (ux[i], uy[i]), tuple(L * d), color=RED)
a.text(1.12, -.75, "$T_2$ = 364 N", color=RED)
a.text(-1.1, -1.62, "$T_1$ = 864 N", color=RED, ha="right")
a.text(0, .35, "wrap 165°", ha="center")
a.set(xlim=(-2.6, 2.5), ylim=(-1.8, 1.9))
bare(a)
w = np.linspace(0, 360, 26)
r = np.radians(w)
b.semilogy(w, np.exp(.3 * r), color=BLUE)
b.semilogy(w, np.exp(.3 / np.sin(np.radians(19)) * r), color=RED, ls="--")
b.plot([165, 165], [np.exp(.3 * wrap), np.exp(.3 / np.sin(np.radians(19)) * wrap)], "o", color=INK)
b.text(250, 2.4, "flat", color=BLUE)
b.text(150, 28, "V-belt", color=RED, ha="right")
b.text(172, 1.75, "2.37", )
b.text(180, 11.5, "14.2")
b.set(xlim=(0, 360), ylim=(1, 400), xlabel="wrap angle (degrees)", ylabel="$T_1/T_2$ at slip", xticks=range(0, 361, 90))
b.set_yticks([1, 10, 100], ["1", "10", "100"])
b.minorticks_off()
b.grid(alpha=.3)
fig.tight_layout()
save(fig)
