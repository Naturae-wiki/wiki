import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

v, a, n, rho, t, M = 43.8, 10.0, 0.25, 1.7, 10.0, 1000.0   # m/yr, m, -, kg/L, yr, g/m2
x = np.linspace(0, 750, 151)


def c(Kd, half):
    R = 1 + rho * Kd / n
    lam = np.log(2) / half if half else 0
    s2 = 2 * a * v * t / R
    y = M / (n * R) * np.exp(-lam * t) * np.exp(-(x - v * t / R)**2 / (2 * s2)) / np.sqrt(2 * np.pi * s2)
    print(R, v * t / R, np.sqrt(s2), y.max(), np.trapezoid(y, x) * n * R)
    return y


fig, ax = plt.subplots(figsize=(6.2, 3.6))
for Kd, half, col, lab in ((0, 0, BLUE, "not sorbed"), (0.3, 0, OCHRE, "sorbed, $R$ = 3.04"),
                           (0.3, 5, RED, "sorbed and decaying")):
    ax.plot(x, c(Kd, half), color=col, label=lab)
ax.set_xlabel("distance from the source (m)")
ax.set_ylabel(r"concentration (g/m$^3$)")
ax.set_xlim(0, 750)
ax.set_ylim(0, 20)
ax.text(438, 17.4, "not sorbed", color=BLUE, ha="center")
ax.text(144, 10.2, "sorbed, $R$ = 3.04", color=OCHRE, ha="center")
ax.text(144, 1.0, "decaying", color=RED, ha="center", va="center", fontsize=9)
save(fig)
