import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

# Left: load line of a PZT stack (100 layers of 0.1 mm, 1 cm2, 150 V). Right: NiTi wire at 0 and 200 MPa.
F0, u0 = 2992, 5.625
fig, (p, q) = plt.subplots(1, 2, figsize=(9, 4.2))
p.plot([0, F0], [u0, 0], color=BLUE)
p.plot([0, F0 / 2], [F0 / 2 / 532] * 2, color=RED, ls=":")
p.plot([0, F0], [0, F0 / 532], color=RED, ls="--")
p.plot(F0 / 2, u0 / 2, "o", color=INK)
p.text(500, 5.0, "stack, 150 V", color=BLUE)
p.text(1980, 4.55, "spring", color=RED, ha="center")
p.set(xlabel="compressive force (N)", ylabel=r"stroke ($\mathrm{\mu m}$)", xlim=(0, 3200), ylim=(0, 6.2), xticks=[0, 1000, 2000, 3000], yticks=[0, 2, 4, 6])


def frac(T, a, b):                         # smooth passage from 1 at a to 0 at b
    u = np.clip((T - a) / (b - a), 0, 1)
    return (1 + np.cos(np.pi * u)) / 2


T = np.linspace(10, 110, 101)
sh = 200 / 6.71875
q.plot(T, 4 * frac(T, 50 + sh, 65 + sh), color=RED)
q.plot(T, 4 * frac(T, 20 + sh, 35 + sh), color=BLUE, ls="--")
q.annotate("", (93, 1.4), (90, 2.3), arrowprops=dict(arrowstyle="-|>", color=RED, lw=2))
q.annotate("", (52, 2.9), (55, 2.0), arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=2))
q.text(93, 2.4, "heating", color=RED)
q.text(54, 1.3, "cooling", color=BLUE, ha="right")
q.set(xlabel="temperature (°C)", ylabel="strain at 200 MPa (%)", xlim=(20, 115), ylim=(0, 4.5), xticks=[20, 40, 60, 80, 100], yticks=[0, 1, 2, 3, 4])
fig.tight_layout()
save(fig)
