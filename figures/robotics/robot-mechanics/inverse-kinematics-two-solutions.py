import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, OCHRE, bare, save

a1, a2 = 0.50, 0.40  # m
P = np.array([0.60, 0.40])


def fk(q):
    return np.array([a1 * np.cos(q[0]) + a2 * np.cos(q.sum()), a1 * np.sin(q[0]) + a2 * np.sin(q.sum())])


def jac(q):
    x, y = fk(q)
    return np.array([[-y, -a2 * np.sin(q.sum())], [x, a2 * np.cos(q.sum())]])


fig, (s, t) = plt.subplots(1, 2, figsize=(9, 4.4), gridspec_kw=dict(width_ratios=[1.15, 1]))

u = np.linspace(-0.45, 1.75, 30)
for r in (a1 - a2, a1 + a2):
    s.plot(r * np.cos(u), r * np.sin(u), ls=":", color=INK, lw=1.2)
s.text(0.74, 0.62, "reach limit", ha="left")
c2 = (P @ P - a1**2 - a2**2) / (2 * a1 * a2)
for sgn, c, ls, lab, off in ((1, BLUE, "-", r"$\theta_2=+74.0^\circ$", (0.02, -0.07)),
                             (-1, OCHRE, "--", r"$\theta_2=-74.0^\circ$", (-0.10, 0.07))):
    q2 = np.arctan2(sgn * np.sqrt(1 - c2**2), c2)
    q1 = np.arctan2(P[1], P[0]) - np.arctan2(a2 * np.sin(q2), a1 + a2 * np.cos(q2))
    E = a1 * np.array([np.cos(q1), np.sin(q1)])
    s.plot([0, E[0], P[0]], [0, E[1], P[1]], color=c, lw=4, ls=ls)
    s.plot(*E, "o", ms=9, mfc="white", mec=INK, mew=1.6, zorder=5)
    s.text(E[0] + off[0], E[1] + off[1], lab, ha="center", color=c)
s.plot([0, P[0]], [0, P[1]], color=INK, lw=1)
s.plot(0, 0, "o", ms=9, mfc="white", mec=INK, mew=1.6, zorder=5)
s.plot(*P, "s", ms=7, color=RED, zorder=6)
s.text(P[0] + 0.03, P[1] - 0.06, "target", color=RED)
s.set_xlim(-0.2, 1.0); s.set_ylim(-0.3, 0.95); bare(s)
s.set_title("One target, two postures", fontsize=11)

for lam, c, m, lab, n in ((0, BLUE, "o-", "Newton", 4), (0.1, RED, "s--", "damped, 0.1 m", 7)):
    q, L = np.radians([20.0, 30.0]), []
    for k in range(n + 1):
        e = P - fk(q)
        L.append(np.linalg.norm(e))
        J = jac(q)
        q = q + J.T @ np.linalg.solve(J @ J.T + lam**2 * np.eye(2), e)
    t.semilogy(range(n + 1), L, m, color=c, ms=5, label=lab)
t.minorticks_off()
t.set_xlabel("iteration"); t.set_ylabel("position error (m)")
t.set_title("Numerical iteration", fontsize=11)
t.legend(frameon=False)
fig.tight_layout()
save(fig)
