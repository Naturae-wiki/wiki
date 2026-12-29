import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

from math import erfc
# (a) diffusion into a half space, surface warmed by 1 K; (b) two-layer model, two efficacies
yr = 3.156e7
fig, (a, b) = plt.subplots(1, 2, figsize=(8.4, 3.7))
z = np.linspace(0, 2000, 30)
for t, c, lab in ((10, OCHRE, "10 years"), (50, RED, "50 years"), (200, BLUE, "200 years")):
    a.plot([erfc(s / (2 * np.sqrt(1e-4 * t * yr))) for s in z], z, color=c, label=lab)
a.axhline(700, color=INK, lw=0.8, ls=":")
a.text(0.98, 680, "700 m", ha="right", va="bottom", fontsize=9)
a.set(xlim=(0, 1), ylim=(2000, 0), xlabel="warming / surface warming", ylabel="depth (m)")
a.legend(loc="lower right", fontsize=9)
a.text(0.3, 0.05, "(a)", transform=a.transAxes)
F, lam, gam, C, Cd = 3.71, 1.2, 0.7, 2.0e8, 3.2e9
for eff, c in ((1.0, BLUE), (1.3, RED)):
    x = y = 0.0
    dt = 0.05 * yr
    T, N = [0.0], [F]
    marks = np.unique(np.round(np.geomspace(1, 40000, 25)).astype(int))
    for i in range(1, 40001):
        q = gam * (x - y)
        x, y = x + dt * (F - lam * x - eff * q) / C, y + dt * q / Cd
        if i in marks:
            T.append(x)
            N.append(F - lam * x - (eff - 1) * gam * (x - y))
    b.plot(T, N, color=c, label=rf"$\varepsilon={eff}$")
b.set(xlim=(0, 3.3), ylim=(0, 4), xlabel="surface warming $T$ (K)", ylabel=r"heat uptake $N$ (W/m$^2$)")
b.legend(loc="upper right", fontsize=9)
b.text(0.03, 0.03, "(b)", transform=b.transAxes)
fig.tight_layout()
save(fig)
