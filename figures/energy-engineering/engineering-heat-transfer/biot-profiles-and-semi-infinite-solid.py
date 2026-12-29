import sys
from math import erf
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

fig, (a, b) = plt.subplots(1, 2, figsize=(9.2, 3.8))

# Late-time profile cos(z x/L) in a plate of half-thickness L, with z tan z = Bi (bisection)
x = np.linspace(-1, 1, 41)
for Bi, c, ls, y in [(0.1, INK, "-", 1.02), (1, BLUE, "--", 0.86), (10, RED, "-.", 0.2)]:
    lo, hi = 1e-9, np.pi / 2 - 1e-9
    for _ in range(60):
        z = (lo + hi) / 2
        lo, hi = (z, hi) if z * np.tan(z) < Bi else (lo, z)
    a.plot(x, np.cos(z * x), color=c, ls=ls, lw=2)
    a.text(0.98 if Bi < 10 else 0.76, y, f"Bi = {Bi:g}", color=c, ha="right")
a.set(xlim=(-1, 1), ylim=(0, 1.12), xlabel="position across plate, x/L", ylabel="excess / value at centre")
a.set_xticks([-1, 0, 1])
a.set_yticks([0, 0.5, 1])

# Soil at 15 C whose surface is held at -10 C
D = 0.5e-6
d = np.linspace(0, 4, 41)
for days, c, ls, at in [(5, INK, "-", (0.15, 9)), (20, BLUE, "--", (1.75, 8.3)), (60, RED, "-.", (2.45, 5))]:
    f = lambda s: -10 + 25 * erf(s / (2 * np.sqrt(D * days * 86400)))
    b.plot(d, [f(s) for s in d], color=c, ls=ls, lw=2)
    b.text(*at, f"{days} days", color=c)
b.axhline(0, color=INK, lw=0.7, ls=":")
b.set(xlim=(0, 4), ylim=(-10.5, 16.5), xlabel="depth (m)", ylabel="temperature (°C)")
b.set_xticks(range(5))
b.set_yticks([-10, 0, 15])
fig.tight_layout()
save(fig)
