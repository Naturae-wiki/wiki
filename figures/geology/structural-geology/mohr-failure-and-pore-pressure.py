import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, OCHRE, arrow, bare, save

T0, MU = 10.0, 0.6
S1, S3 = 105.9, 65.0
fig, (a, b) = plt.subplots(1, 2, figsize=(9.6, 4.1), gridspec_kw=dict(width_ratios=[1.55, 1]))

tau = np.linspace(0, 52, 30)
a.plot(tau**2 / (4 * T0) - T0, tau, color=RED, lw=2)
a.text(28, 42.5, "Griffith", color=RED, ha="right", fontsize=9)
s = np.array([0, 95])
a.plot(s, MU * s, color=INK, lw=1.8, ls="--")
a.text(88, 45, r"sliding", ha="left", fontsize=9)
th = np.linspace(0, np.pi, 33)
c0, r = (S1 + S3) / 2, (S1 - S3) / 2
for p, col, ls, lab in ((0, INK, ":", "A"), (45.7, BLUE, "-", "B"), (75, OCHRE, "-", "C")):
    a.plot(c0 - p + r * np.cos(th), r * np.sin(th), color=col, ls=ls, lw=1.8)
    a.text(c0 - p, 9 if p == 75 else 5, lab, color=col, ha="center", fontsize=11)
arrow(a, (70, 13), (-14, 0), color=INK, lw=1.4)
a.axvline(0, color=INK, lw=0.8)
a.set(xlim=(-15, 110), ylim=(0, 55), xlabel=r"effective normal stress $\sigma_n'$ (MPa)", ylabel=r"shear stress $\tau$ (MPa)",
      xticks=[0, 25, 50, 75, 100], yticks=[0, 20, 40])
a.set_aspect("equal")

z = np.array([0, 10])
N = (np.sqrt(1 + MU**2) + MU)**2
for lam, ls, lab, x in ((0, ":", "dry", 100), (1000 / 2700, "-", "hydrostatic", 62), (0.8, "--", r"$\lambda$ = 0.8", 21)):
    b.plot(26.487 * z * (1 - lam) * (1 - 1 / N), z, color=INK if lam == 0 else BLUE if lam < .5 else RED, ls=ls, lw=2)
b.text(150, 7.2, "dry", fontsize=9); b.text(65, 8.4, "water", color=BLUE, fontsize=9)
b.text(42, 9.5, r"$\lambda$ = 0.8", color=RED, fontsize=9)
b.set(xlim=(0, 185), ylim=(10, 0), xlabel=r"$\sigma_1-\sigma_3$ at sliding (MPa)", ylabel="depth (km)", xticks=[0, 50, 100, 150], yticks=[0, 5, 10])
fig.tight_layout()
save(fig)
