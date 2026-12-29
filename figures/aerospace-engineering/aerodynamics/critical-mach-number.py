import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, arrow, bare, save

G = 1.4


def sonic(m):
    return 2 / (G * m**2) * (((1 + 0.2 * m**2) / 1.2)**3.5 - 1)


fig, ax = plt.subplots(figsize=(6.4, 4.2), layout="constrained")
m = np.linspace(0.45, 1, 40)
ax.plot(m, -sonic(m), color=INK, lw=2.4)
ax.text(0.58, 1.85, "local speed reaches\nsound speed", ha="left")
for c0, color, ls, name in ((0.4, BLUE, "--", "thin section"), (0.6, RED, "-", ""), (1.2, RED, "-.", "")):
    a, b = 0.1, 0.99
    for _ in range(50):
        c = (a + b) / 2
        a, b = (c, b) if c0 / np.sqrt(1 - c * c) < -sonic(c) else (a, c)
    x = np.linspace(0, a, 25)
    ax.plot(x, c0 / np.sqrt(1 - x**2), color=color, ls=ls)
    ax.plot(a, -sonic(a), "o", color=color, ms=6)
    ax.plot([a, a], [0, -sonic(a)], color=color, lw=0.8, ls=":")
    ax.text(a + (0.008 if c0 == 0.4 else -0.008), 0.05, f"{a:.2f}", color=color, ha="left" if c0 == 0.4 else "right")
    ax.text(0.03, c0 + 0.05, rf"$-c_{{p0}} = {c0}$", color=color)
ax.set(xlim=(0, 1), ylim=(0, 2.5), xticks=[0, 0.25, 0.5, 0.75, 1], yticks=[0, 1, 2], xlabel=r"free-stream Mach number $M$", ylabel=r"suction peak $-c_p$")
save(fig)
