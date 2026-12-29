"""Left: solar equilibrium temperature of a sphere against absorptivity/emissivity. Right: a light and a heavy satellite through eclipse."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, arrow, bare, save

SIG, S = 5.670e-8, 1361.0
fig, (ax, bx) = plt.subplots(1, 2, figsize=(10.4, 4.2))
x = np.geomspace(0.1, 3, 30)
ax.semilogx(x, (S * x / (4 * SIG))**0.25, color=INK)
for a, e, name, m, dx, dy, ha in [(0.2, 0.9, "white paint", "o", 1.1, -14, "left"), (0.95, 0.9, "black paint", "s", 1.1, -14, "left"),
                                  (0.1, 0.05, "bare metal", "^", 0.92, 8, "right")]:
    T = (S * a / e / (4 * SIG))**0.25
    ax.plot(a / e, T, m, color=RED, ms=8)
    ax.text(a / e * dx, T + dy, f"{name}, {T:.0f} K", ha=ha)
ax.set_xticks([0.1, 0.3, 1, 3], ["0.1", "0.3", "1", "3"])
ax.minorticks_off()
ax.set_xlim(0.1, 5)
ax.set_xlabel(r"$\alpha/\varepsilon$")
ax.set_ylabel("temperature, K")
ax.set_yticks([150, 250, 350])

mu, R, r = 398600e9, 6371e3, 6871e3
P = 2 * np.pi * np.sqrt(r**3 / mu)
A, Ac, Q, al, em = np.pi, np.pi / 4, 400.0, 0.2, 0.9
F = 0.5 * (1 - np.sqrt(1 - (R / r)**2))


def rate(t, T, m):
    c = np.cos(2 * np.pi * t / P)
    lit = not (c < 0 and np.sqrt(1 - c * c) < R / r)
    q = Q + em * 237 * A * F + al * 0.3 * S * A * F * max(0, c) + (al * S * Ac if lit else 0)
    return (q - em * SIG * A * T**4) / (900 * m)


dt, N = 10.0, int(60 * P / 10)
for m, col, ls in [(5, RED, "--"), (100, INK, "-")]:
    T, out = 260.0, []
    for i in range(N):
        T += dt * rate(i * dt, T, m)
        out.append(T)
    out = np.array(out)
    tt = (np.arange(N) + 1) * dt
    k = tt > 58 * P
    print(m, "kg: min", out[k].min() - 273.15, "max", out[k].max() - 273.15, "mean", out[k].mean() - 273.15)
    bx.plot((tt[k] / P - 58)[::16], out[k][::16] - 273.15, color=col, ls=ls, label=f"{m} kg")
half = np.arcsin(R / r) / (2 * np.pi)
for j in (0, 1):
    bx.axvspan(j + 0.5 - half, j + 0.5 + half, color=BLUE, alpha=0.15, lw=0)
    bx.text(j + 0.5, -34, "eclipse", ha="center")
bx.set_xlim(0, 2)
bx.set_ylim(-36, 12)
bx.set_xlabel("orbits")
bx.set_ylabel(r"temperature, $^\circ$C")
bx.legend(frameon=False, loc="upper center", ncol=2)
bx.set_xticks([0, 1, 2])
bx.set_yticks([-30, -20, -10, 0, 10])
fig.tight_layout()
save(fig)
