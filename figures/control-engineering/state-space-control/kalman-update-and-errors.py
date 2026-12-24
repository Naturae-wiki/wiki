"""Kalman filter for a cart with noisy position readings: first update as a product of Gaussians, then 25 steps."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

F = np.array([[1, 1], [0, 1.0]])          # time step 1 s; state = position (m), velocity (m/s)
Q = 0.2**2 * np.array([[0.25, 0.5], [0.5, 1]])
C = np.array([[1, 0.0]])
R = 1.0                                   # m^2


def step(x, P, y):
    xm, Pm = F @ x, F @ P @ F.T + Q
    S = (C @ Pm @ C.T)[0, 0] + R
    L = Pm @ C.T / S
    return xm, Pm, L, xm + L[:, 0] * (y - xm[0]), (np.eye(2) - L @ C) @ Pm


def simulate(seed=6, n=25):
    rng = np.random.default_rng(seed)
    P = np.diag([4.0, 1.0])
    est = np.array([0, 1.0])
    x = est + rng.normal(size=2) * [2, 1]
    rows = []
    for _ in range(n):
        x = F @ x + 0.2 * rng.normal() * np.array([0.5, 1])
        y = x[0] + rng.normal()
        est, P = step(est, P, y)[3:]
        rows.append([x[0], y, est[0], np.sqrt(P[0, 0]), x[1], est[1], np.sqrt(P[1, 1])])
    return np.array(rows).T


if __name__ == "__main__":
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(9.2, 4.1))
    xm, Pm, L, x, P = step(np.array([0, 1.0]), np.diag([4.0, 1.0]), 2.2)
    s = np.linspace(-6, 8, 57)
    for mu, var, st, c, name, at in [(xm[0], Pm[0, 0], "--", INK, "prediction", (-5.7, 0.09)),
                                     (2.2, R, ":", RED, "reading", (3.6, 0.25)), (x[0], P[0, 0], "-", BLUE, "estimate", (2.7, 0.41))]:
        ax.plot(s, np.exp(-(s - mu)**2 / 2 / var) / np.sqrt(2 * np.pi * var), st, color=c, lw=2)
        ax.text(*at, name, color=c)
    ax.set(xlabel="position (m)", ylabel="density (1/m)", ylim=(0, 0.48), xlim=(-6, 8), title="First update",
           xticks=[-5, 0, 5], yticks=[0, 0.2, 0.4])
    true, y, est, sd = simulate()[:4]
    k = np.arange(1, 26)
    bx.fill_between(k, -2 * sd, 2 * sd, color=BLUE, alpha=0.15, lw=0)
    bx.plot(k, y - true, "x", color=RED, ms=6, label="reading")
    bx.plot(k, est - true, "o-", color=BLUE, ms=4, lw=1.5, label="estimate")
    bx.axhline(0, color=INK, lw=0.8)
    bx.legend(frameon=False, loc="upper right", ncol=2)
    bx.set(xlabel="time (s)", ylabel="position error (m)", xlim=(0, 26), ylim=(-3.2, 3.9), title="Errors over 25 steps",
           xticks=[0, 10, 20], yticks=[-2, 0, 2])
    fig.tight_layout()
    save(fig)
