"""State plane and unit-step response of a mass-spring-damper with A = [[0, 1], [-2, -3]], B = [0, 2]."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

t = 7 * np.linspace(0, 1, 45) ** 2          # denser at the start, where the motion is fast
a, b = np.exp(-t), np.exp(-2 * t)


def free(p0, v0):
    return (2 * a - b) * p0 + (a - b) * v0, (2 * b - 2 * a) * p0 + (2 * b - a) * v0


fig, (ax, bx) = plt.subplots(1, 2, figsize=(9.2, 4.2))
for p0, v0 in [(1, 0), (-1, 0), (-0.2, 1.5), (0.2, -1.5), (1, 1), (-1, -1)]:
    p, v = free(p0, v0)
    ax.plot(p, v, color=BLUE, lw=1.6)
    ax.plot(p0, v0, "o", color=BLUE, ms=5)
    ax.annotate("", xy=(p[12], v[12]), xytext=(p[11], v[11]),
                arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=1.5))
q = np.array([-1.5, 1.5])
ax.plot(q, -q, "--", color=INK, lw=1.3)
ax.plot(q, -2 * q, ":", color=RED, lw=2)
ax.text(-1.45, 0.72, r"$\lambda=-1$", color=INK)
ax.text(-0.72, 1.62, r"$\lambda=-2$", color=RED)
ax.set(xlim=(-1.5, 1.5), ylim=(-1.9, 1.9), xlabel="position (m)", ylabel="velocity (m/s)", title="Free motion, state plane")

bx.plot(t, 1 - 2 * a + b, color=BLUE, lw=2)
bx.plot(t, 2 * a - 2 * b, "--", color=RED, lw=2)
bx.axhline(1, color=INK, lw=0.8, ls=":")
bx.text(3.1, 0.78, "position (m)", color=BLUE)
bx.text(1.9, 0.33, "velocity (m/s)", color=RED)
ax.set_xticks([-1, 0, 1]); ax.set_yticks([-1, 0, 1])
bx.set(xticks=[0, 2, 4, 6], yticks=[0, 0.5, 1], xlim=(0, 7), ylim=(0, 1.1), xlabel="time (s)", title="Response to a 1 N step")
fig.tight_layout()
save(fig)
