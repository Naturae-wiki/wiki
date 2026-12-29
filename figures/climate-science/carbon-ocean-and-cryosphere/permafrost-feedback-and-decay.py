import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, (a, b) = plt.subplots(1, 2, figsize=(8.4, 3.5))
x = np.linspace(0, 4, 40)
lam = 1.65 / 3664  # degrees per Gt CO2
lo, hi = [x * lam * g / (1 - lam * g) for g in (14, 175)]
a.fill_between(x, lo, hi, color=BLUE, alpha=0.18, lw=0)
a.plot(x, hi, color=BLUE); a.plot(x, lo, color=BLUE)
a.text(1.55, 0.21, r"$\gamma=175$", color=BLUE); a.text(3.1, 0.045, r"$\gamma=14$", color=BLUE)
a.errorbar([2], [0.09], yerr=[[0.05], [0.07]], fmt="o", color=RED, capsize=3)
a.set_xlabel("warming from human emissions (°C)"); a.set_ylabel("extra warming (°C)")
a.set_xlim(0, 4); a.set_ylim(0, 0.36)
t = np.linspace(0, 200, 60)
for T, c in ((10, RED), (5, OCHRE), (0, BLUE)):
    y = 1 - np.exp(-t / 100 * 2 ** ((T - 5) / 10))
    b.plot(t, y, color=c); b.text(203, y[-1], f"{T} °C", color=c, va="center")
b.set_xlabel("years after thaw"); b.set_ylabel("fraction of pool released")
b.set_xlim(0, 235); b.set_ylim(0, 1.02)
for q, s in ((a, "(a)"), (b, "(b)")): q.text(0.03, 0.93, s, transform=q.transAxes)
fig.tight_layout()
save(fig)
