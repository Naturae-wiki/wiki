"""Cart of 2 kg with a force limit of 8 N: clipped LQR against MPC, without and with a speed limit."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

from scipy.linalg import solve_discrete_are
from scipy.optimize import minimize

T, M, N = 0.1, 2.0, 20
A, B = np.array([[1, T], [0, 1]]), np.array([[T * T / 2 / M], [T / M]])
Q, R = np.diag([4.0, 0]) * T, np.array([[1 / 64]]) * T
P = solve_discrete_are(A, B, Q, R)
K = np.linalg.solve(R + B.T @ P @ B, B.T @ P @ A)[0]
PHI = np.vstack([np.linalg.matrix_power(A, i + 1) for i in range(N)])
G = np.zeros((2 * N, N))
for i in range(N):
    for j in range(i + 1):
        G[2 * i:2 * i + 2, j] = (np.linalg.matrix_power(A, i - j) @ B)[:, 0]
QB = np.kron(np.eye(N), Q)
QB[-2:, -2:] = P
HH, F = G.T @ QB @ G + R[0, 0] * np.eye(N), G.T @ QB @ PHI


def mpc(x, vmax=None):
    f, c = F @ x, []
    if vmax:
        gv, pv = G[1::2], PHI[1::2] @ x
        c = [dict(type="ineq", fun=lambda U: np.r_[vmax - pv - gv @ U, vmax + pv + gv @ U],
                  jac=lambda U: np.vstack([-gv, gv]))]
    return minimize(lambda U: U @ HH @ U + 2 * f @ U, np.zeros(N), jac=lambda U: 2 * (HH @ U + f), method="SLSQP",
                    bounds=[(-8, 8)] * N, constraints=c, options=dict(maxiter=300, ftol=1e-13)).x[0]


def run(x0, n, law):
    X, U = [np.array([x0, 0.0])], []
    for _ in range(n):
        U.append(law(X[-1]))
        X.append(A @ X[-1] + B[:, 0] * U[-1])
    return np.array(X), np.array(U)


def clipped(x):
    return float(np.clip(-K @ x, -8, 8))


fig, ax = plt.subplots(2, 2, figsize=(11, 6.4), sharex="col")
for col, x0, n, comp, law in ((0, 5.0, 40, 0, mpc), (1, 1.0, 30, 1, lambda x: mpc(x, 0.8))):
    t = np.arange(n + 1) * T
    for f, c, ls, lab in ((clipped, BLUE, "--", "LQR"), (law, RED, "-", "MPC")):
        X, U = run(x0, n, f)
        ax[0, col].plot(t, X[:, comp], color=c, ls=ls, label=lab)
        ax[1, col].step(t, np.r_[U, U[-1]], where="post", color=c, ls=ls)
    for y in (-8, 8):
        ax[1, col].axhline(y, color=INK, ls=":", lw=1.2)
    ax[1, col].set_xticks([0, n * T / 2, n * T])
    for r in (0, 1):
        ax[r, col].axhline(0, color=INK, lw=0.7)
    ax[1, col].set(xlabel="$t$ (s)", ylim=(-10, 10), xlim=(0, n * T))
    ax[1, col].set_yticks([-8, 0, 8])
ax[0, 0].set(ylabel="$x$ (m)", title="From 5 m")
ax[0, 1].set(ylabel="$v$ (m/s)", title="From 1 m")
ax[0, 1].axhline(-0.8, color=INK, ls=":", lw=1.2)
ax[0, 1].text(2.97, -0.92, "limit", ha="right")
ax[0, 0].set_yticks([0, 5])
ax[0, 1].set_yticks([-0.8, 0])
ax[1, 0].set_ylabel("$u$ (N)")
ax[0, 0].legend(loc="upper right")
fig.tight_layout()
save(fig)
