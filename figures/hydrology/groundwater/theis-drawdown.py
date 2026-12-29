import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

Q, T, S, r = 1500.0, 400.0, 2e-4, 50.0   # m3/d, m2/d, -, m


def W(u):
    """Exponential integral E1 by its series (fine for u < 5)."""
    term, total = np.ones_like(u), -np.euler_gamma - np.log(u)
    for n in range(1, 60):
        term = term * (-u) / n
        total = total - term / n
    return total


t = np.logspace(-4, 0, 17)               # days
s = Q / (4 * np.pi * T) * W(r**2 * S / (4 * T * t))
A = np.log(10) * Q / (4 * np.pi * T)
t0 = r**2 * S * np.exp(np.euler_gamma) / (4 * T)
m = 1440
fig, ax = plt.subplots(figsize=(6, 3.8))
line = np.array([t0, 1.6])
ax.plot(line * m, A * np.log10(line / t0), color=RED, label="straight line (small $u$)")
ax.plot(t * m, s, "o", color=BLUE, ms=5, label="Theis equation")
y1, y2 = A * np.log10(0.01 / t0), A * np.log10(0.1 / t0)
ax.plot([0.01 * m, 0.1 * m, 0.1 * m], [y1, y1, y2], color=INK, lw=1, ls="--")
ax.text(0.115 * m, (y1 + y2) / 2, r"$\Delta s$ = 0.69 m", va="center")
ax.text(0.032 * m, y1 - 0.08, "factor 10", ha="center", va="top")
ax.annotate("$t_0$ = 0.8 min", (t0 * m, 0), (3, 0.12), arrowprops=dict(arrowstyle="-", color=INK, lw=0.8))
ax.set_xscale("log")
ax.set_xlabel("time since pumping began (min)")
ax.set_ylabel("drawdown at 50 m (m)")
ax.set_ylim(-0.08, 2.6)
ax.legend(loc="upper left")
save(fig)
