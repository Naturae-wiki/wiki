"""Balanced pendulum stabilised from a measured angle: true state and observer estimate starting from zero."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

A = np.array([[0, 1], [19.62, 0]]); B = np.array([[0], [-2.0]]); C = np.array([[1.0, 0]])
K = np.array([[-22.31, -4.0]]); L = np.array([[24.0], [244.62]])
M = np.block([[A - B @ K, B @ K], [np.zeros((2, 2)), A - L @ C]])       # state (x, e), e = x - estimate
lam, V = np.linalg.eig(M)
c = np.linalg.solve(V, np.array([0.1, 0, 0.1, 0]))
t = 1.6 * np.linspace(0, 1, 70) ** 1.6
z = np.real((V * c) @ np.exp(np.outer(lam, t)))
x, est = z[:2], z[:2] - z[2:]
ideal = 0.1 * np.exp(-4 * t) * (np.cos(3 * t) + 4 / 3 * np.sin(3 * t))
fig, (ax, bx) = plt.subplots(1, 2, figsize=(9.2, 3.9))
for a, i in [(ax, 0), (bx, 1)]:
    a.plot(t, x[i], color=BLUE, lw=2, label="true")
    a.plot(t, est[i], "--", color=RED, lw=2, label="estimate")
    a.axhline(0, color=INK, lw=0.8)
    a.set(xlim=(0, 1.6), xticks=[0, 0.5, 1, 1.5], xlabel="time (s)")
ax.plot(t, ideal, ":", color=INK, lw=1.6, label="true, if the state were measured")
ax.legend(frameon=False, loc="upper right")
bx.legend(frameon=False, loc="upper right")
ax.set(ylim=(-0.045, 0.2), yticks=[0, 0.05, 0.1, 0.15], title="Tilt angle (rad)")
bx.set(title="Angular velocity (rad/s)")
fig.tight_layout()
save(fig)
