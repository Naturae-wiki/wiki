"""Lyapunov function of a pendulum: controlled motion on level curves, energy of the free pendulum."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, arrow, bare, save

I, mgl, b, k1, k2 = 0.25, 4.905, 0.05, 3.0, 2.0


def run(f, x, t_end, dt=0.002):
    """Runge-Kutta integration of dx/dt = f(x)."""
    x = np.array(x, float)
    out = [x]
    for _ in range(int(round(t_end / dt))):
        a = f(x)
        b2 = f(x + dt * a / 2)
        c = f(x + dt * b2 / 2)
        d = f(x + dt * c)
        x = x + dt * (a + 2 * b2 + 2 * c + d) / 6
        out.append(x)
    return np.array(out)


def loop(x):  # x = (error, speed), exact gravity compensation
    return np.array([x[1], (-k1 * np.tanh(x[0]) - k2 * np.tanh(x[1]) - b * x[1]) / I])


def free(x):  # x = (angle, speed)
    return np.array([x[1], (-mgl * np.sin(x[0]) - b * x[1]) / I])


fig, (p, q) = plt.subplots(1, 2, figsize=(8.6, 3.7))
e, w = np.meshgrid(np.linspace(-3.2, 3.2, 33), np.linspace(-6, 6, 33))
V = I * w**2 / 2 + k1 * np.log(np.cosh(e))
p.contour(np.degrees(e), w, V, levels=[1, 2, 3.5, 5.5], colors="0.6", linewidths=1)
for x0, col, ls in [((-np.pi / 2, 0), BLUE, "-"), ((0.3, 4.5), RED, "--"), ((2.6, -2.5), INK, "-.")]:
    x = run(loop, x0, 4)[::50]
    p.plot(np.degrees(x[:, 0]), x[:, 1], color=col, ls=ls, lw=2)
    p.plot(np.degrees(x0[0]), x0[1], "o", color=col, ms=6)
p.plot(0, 0, "o", color=INK, ms=5)
p.set(xlabel="error (degrees)", ylabel="speed (rad/s)", xticks=[-180, -90, 0, 90, 180], yticks=[-4, 0, 4],
      title="controlled")

x = run(free, (np.pi / 2, 0), 5)[::25]
t = np.arange(len(x)) * 0.05
E = I * x[:, 1]**2 / 2 + mgl * (1 - np.cos(x[:, 0]))
q.plot(t, E, color=BLUE)
turn = np.where(x[:-1, 1] * x[1:, 1] < 0)[0]
q.plot(t[turn], E[turn], "o", color=RED, ms=5)
q.annotate("speed zero", (t[turn[1]], E[turn[1]]), (2.2, 4.3),
           arrowprops=dict(arrowstyle="-", color=INK, lw=0.8))
q.set(xlabel="time (s)", ylabel="energy (J)", ylim=(0, 5.2), xlim=(0, 5), xticks=[0, 2, 4], yticks=[0, 2, 4], title="free")
fig.tight_layout()
save(fig)
