import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

a = [0.0080, -0.1692, 25.3851, 14.0941, -7.0261, 2.7081]


def sp(R):
    return sum(c * R ** (i / 2) for i, c in enumerate(a))


R = np.linspace(0.08, 1.17, 120)
fig, ax = plt.subplots(figsize=(6.2, 4.2))
ax.plot([0, 1.17], [0, 35 * 1.17], "--", color=OCHRE, lw=1.4)
ax.plot(R, sp(R), color=BLUE, lw=2)
r = 38.0 / 42.914
ax.plot([r, 1], [sp(r), 35], "o", color=RED)
ax.text(1.02, 34, "R = 1, salinity 35", color=RED, va="top", fontsize=9)
ax.text(r + 0.02, sp(r) - 1, "example, 30.56", color=RED, va="top", fontsize=9)
ax.text(0.42, 19, "proportional", color=OCHRE, ha="right")
ax.text(0.56, 15.5, "PSS-78", color=BLUE)
ax.set_xlim(0, 1.4)
ax.set_ylim(0, 45)
ax.set_xlabel("conductivity ratio R")
ax.set_ylabel("practical salinity")
save(fig)
