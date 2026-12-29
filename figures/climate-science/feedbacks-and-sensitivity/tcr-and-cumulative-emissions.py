import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

F2, LAM, GAM = 3.71, 1.2, 0.7
YR, DT = 3.15576e7, 0.05
C, D = (1025 * 3990 * h * 0.71 / YR for h in (70, 1100))
AIR = [(0.217, np.inf), (0.259, 172.9), (0.338, 18.51), (0.186, 1.186)]


def ocean(T, d, F):
    a = GAM * (T - d)
    return T + DT * (F - LAM * T - a) / C, d + DT * a / D


fig, (p, q) = plt.subplots(1, 2, figsize=(8.4, 3.6))
t = np.arange(0, 100, DT)
T = d = 0.0
warm = []
for y in t:
    warm.append(T)
    T, d = ocean(T, d, F2 * np.log2(1.01 ** y))
warm = np.array(warm)
p.plot(t[::20], warm[::20], color=RED)
p.plot([0, 100], [0, F2 * np.log2(1.01) * 100 / LAM], "--", color=INK)
p.plot([69.66], [np.interp(69.66, t, warm)], "o", color=RED)
p.text(72, 1.6, "TCR", color=RED)
p.text(52, 3.1, "equilibrium", ha="right", color=INK)
p.set_xlabel("year")
p.set_ylabel("warming (K)")
p.set_title("(a)", loc="left")
for rate, col, ls in ((20, RED, "-"), (10, OCHRE, "-"), (5, BLUE, "-")):
    x = np.zeros(4)
    T = d = 0.0
    out = [(0, 0)]
    n = round(2000 / rate / DT)
    for k in range(n):
        x = x + DT * np.array([a * rate - x[j] / tau for j, (a, tau) in enumerate(AIR)])
        T, d = ocean(T, d, F2 * np.log2(1 + x.sum() / 2.124 / 280))
        if (k + 1) % (n // 50) == 0:
            out.append(((k + 1) * DT * rate, T))
    q.plot(*np.array(out).T, color=col, ls=ls, label=str(rate))
q.plot([0, 2000], [0, 2.0], color="0.6", lw=1)
q.plot([0, 2000], [0, 4.6], color="0.6", lw=1)
q.legend(title="GtC per year", frameon=False, loc="upper left")
q.set_xlabel("cumulative emissions (GtC)")
q.set_ylabel("warming (K)")
q.set_title("(b)", loc="left")
fig.tight_layout()
save(fig)
