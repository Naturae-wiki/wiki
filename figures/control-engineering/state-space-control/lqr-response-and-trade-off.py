"""LQR for a 2 kg cart released 1 m from its target: responses for three weight ratios, and the error-effort trade-off."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

M = 2.0                                   # cart mass, kg
t = np.linspace(0, 5, 51)
fig, (ax, bx) = plt.subplots(1, 2, figsize=(9.2, 4.1))
for ratio, style, col in [(16, "--", RED), (256, "-", BLUE), (4096, ":", INK)]:
    w = np.sqrt(np.sqrt(ratio) / M)       # closed-loop natural frequency, rad/s; damping ratio is 1/sqrt(2)
    a = w / np.sqrt(2)
    ax.plot(t, np.exp(-a * t) * (np.cos(a * t) + np.sin(a * t)), style, color=col, lw=2,
            label=rf"$q/r={ratio}$")
ax.axhline(0, color=INK, lw=0.6)
ax.legend(frameon=False, loc="upper right")
ax.set(xlabel="time (s)", ylabel="position (m)", xlim=(0, 5), ylim=(-0.12, 1.05), title="Release",
       xticks=[0, 2, 4], yticks=[0, 0.5, 1])


def integrals(w, z):
    """Integral of x^2 (m^2 s) and of u^2 (N^2 s) for x'' + 2 z w x' + w^2 x = 0, x(0) = 1 m, at rest."""
    return (1 + 4 * z * z) / (4 * z * w), M**2 * w**3 / (4 * z)


w = np.linspace(1.2, 4.2, 28)
ex, eu = integrals(w, 1 / np.sqrt(2))
bx.plot(eu, ex, color=BLUE, lw=2)
x0, u0 = integrals(np.sqrt(8), 1 / np.sqrt(2))
bx.plot(u0, x0, "o", color=BLUE, ms=8)
bx.text(u0, x0 - 0.07, "256", color=BLUE, va="top", ha="right")
for z, m, name in [(0.3, "s", r"$\zeta=0.3$"), (1.5, "^", r"$\zeta=1.5$")]:
    x1, u1 = integrals(np.sqrt(8), z)
    bx.plot(u1, x1, m, color=RED, ms=8)
    bx.text(u1 + 3, x1, name, color=RED, va="center")
bx.set(xlabel=r"effort integral (N$^2$ s)", ylabel=r"error integral (m$^2$ s)", xlim=(0, 100), ylim=(0, 0.9),
       title="Trade-off",
       xticks=[0, 50, 100], yticks=[0, 0.4, 0.8])
fig.tight_layout()
save(fig)
