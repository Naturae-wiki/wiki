import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, arrow, bare, save

# Rectangular loop 12 m x 8 m, 40 steps of 1 m; pose graph solved by Gauss-Newton
wrap = lambda t: (t + np.pi) % (2 * np.pi) - np.pi
n = 40
turn = np.zeros(n); turn[[11, 19, 31, 39]] = np.pi / 2
rng = np.random.default_rng(11)
sg = np.array([0.03, 0.03, np.radians(2.0)])        # step noise: forward, left, heading
sl = np.array([0.05, 0.05, np.radians(1.0)])        # loop closure noise
rot = lambda t: np.array([[np.cos(t), -np.sin(t)], [np.sin(t), np.cos(t)]])
def chain(z):
    p = [np.zeros(3)]
    for q in z: p.append(np.r_[p[-1][:2] + rot(p[-1][2]) @ q[:2], p[-1][2] + q[2]])
    return np.array(p)
ztrue = np.c_[np.ones(n), np.zeros(n), turn]
z = ztrue + rng.normal(size=(n, 3)) * sg
true, odo = chain(ztrue), chain(z)
edges = [(i, i + 1, z[i], sg) for i in range(n)]
loop = (0, n, rng.normal(size=3) * sl, sl)
def system(p, E):
    H, g, cost = np.zeros((3 * n + 3,) * 2), np.zeros(3 * n + 3), 0
    for i, j, m, s in E:
        R, d = rot(p[i, 2]), p[j, :2] - p[i, :2]
        e = np.r_[R.T @ d - m[:2], wrap(p[j, 2] - p[i, 2] - m[2])]
        A, B = np.zeros((3, 3)), np.zeros((3, 3))
        A[:2, :2] = -R.T; A[:2, 2] = np.array([[0, 1], [-1, 0]]) @ R.T @ d; A[2, 2] = -1
        B[:2, :2] = R.T; B[2, 2] = 1
        J = np.zeros((3, 3 * n + 3)); J[:, 3 * i:3 * i + 3] = A; J[:, 3 * j:3 * j + 3] = B
        W = np.diag(1 / s**2); H += J.T @ W @ J; g += J.T @ W @ e; cost += e @ W @ e
    return H[3:, 3:], g[3:], cost                    # pose 0 is held fixed
p = odo.copy()
for it in range(8):
    H, g, cost = system(p, edges + [loop]); dx = np.linalg.solve(H, -g)
    p[1:] += dx.reshape(-1, 3)
    print("iter", it, "cost", cost, "step", abs(dx).max())
def sigma(E):
    C = np.linalg.inv(system(true, E)[0]); v = np.diag(C).reshape(-1, 3)
    return np.r_[0, np.sqrt(v[:, 0] + v[:, 1])]
s0, s1 = sigma(edges), sigma(edges + [loop])
fig, (a, c) = plt.subplots(1, 2, figsize=(9.6, 4.2), gridspec_kw=dict(width_ratios=[1.25, 1]))
a.plot(true[:, 0], true[:, 1], color=INK, lw=1, ls=":", label="true path")
a.plot(odo[:, 0], odo[:, 1], color=RED, lw=1.5, ls="--", label="odometry")
a.plot(p[:, 0], p[:, 1], color=BLUE, lw=1.5, marker="o", ms=4, markevery=4, label="after closure")
a.plot(0, 0, "s", color=INK, ms=8); a.plot(*odo[-1, :2], "X", color=RED, ms=9)
a.set_aspect("equal"); a.set_xlabel("x (m)"); a.set_ylabel("y (m)")
a.legend(loc="center", frameon=False)
a.text(0, -0.45, "start", ha="center", va="top")
a.set_ylim(-1.3, 8.7); a.set_xticks([0, 4, 8, 12]); a.set_yticks([0, 4, 8])
k = np.arange(n + 1)
c.plot(k, s0, color=RED, ls="--", lw=1.6); c.plot(k, s1, color=BLUE, lw=1.6, marker="o", ms=4, markevery=4)
c.set_xlabel("pose number"); c.set_ylabel("position standard deviation (m)")
c.set_xlim(0, 41); c.set_ylim(0, 2.2); c.set_xticks([0, 10, 20, 30, 40]); c.set_yticks([0, 0.5, 1, 1.5, 2])
c.text(22, 1.5, "odometry", color=RED, ha="right"); c.text(20, 0.36, "after closure", color=BLUE, ha="center", va="top")
if __name__ == "__main__":
    e = lambda q: np.hypot(*(q - true)[:, :2].T)
    print("end gap odo", e(odo)[-1], "opt", e(p)[-1], "max", e(odo).max(), e(p).max(), "mean", e(odo).mean(), e(p).mean())
    print("sigma end", s0[-1], s1[-1], "peak", s1.argmax(), s1.max(), s0[s1.argmax()])
    print("nonzero blocks", sum(np.abs(H[3*i:3*i+3, 3*j:3*j+3]).max() > 1e-9 for i in range(n) for j in range(n)), "of", n * n)
    # 1D example
    u = np.array([5.2, 4.9, -4.8, -4.9]); q, r = .04, .0025
    J = np.array([[1, 0, 0, 0], [-1, 1, 0, 0], [0, -1, 1, 0], [0, 0, -1, 1], [0, 0, 0, 1.]])
    W = np.diag([1 / q] * 4 + [1 / r]); H1 = J.T @ W @ J
    x = np.linalg.solve(H1, J.T @ W @ np.r_[u, 0]); print("H", H1, "x", x, "corr", x - np.cumsum(u))
    print("sig after", np.sqrt(np.diag(np.linalg.inv(H1))), "before", np.sqrt(q * np.arange(1, 5)), "res", np.r_[u, 0] - J @ x, "chi", .4 / (4 * q + r)**.5, 10.1 / (2 * q + r)**.5)
    sx, sz = .3, .05; print("lm", (sx**2 + sz**2)**.5, sx**2 / (sx**2 + sz**2), 2**.5 * sz, (2 * (sx**2 + sz**2))**.5)
    C = np.array([[sx**2 + sz**2, sx**2], [sx**2] * 1 + [sx**2 + sz**2]]); y = .02
    G = C[:, 0] / (C[0, 0] + y**2); print("gain", G, "post sig", np.sqrt(np.diag(C - np.outer(G, C[0]))))
fig.tight_layout()
save(fig)
