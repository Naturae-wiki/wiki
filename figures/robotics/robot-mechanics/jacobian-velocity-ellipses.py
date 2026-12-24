import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, OCHRE, arrow, bare, save

a1, a2 = 0.50, 0.40  # m


def pose(q1, q2):
    E = a1 * np.array([np.cos(q1), np.sin(q1)])
    H = E + a2 * np.array([np.cos(q1 + q2), np.sin(q1 + q2)])
    J = np.array([[-H[1], -(H - E)[1]], [H[0], (H - E)[0]]])
    return E, H, J


def arm(ax, E, H):
    for p, q, c in ((np.zeros(2), E, BLUE), (E, H, OCHRE)):
        ax.plot([p[0], q[0]], [p[1], q[1]], color=c, lw=6, solid_capstyle="round", alpha=0.5)
    for p in (np.zeros(2), E):
        ax.plot(*p, "o", ms=9, mfc="white", mec=INK, mew=1.6, zorder=5)
    ax.plot(*H, "s", ms=6, color=INK, zorder=6)


fig, (s, t) = plt.subplots(1, 2, figsize=(9, 4.6), gridspec_kw=dict(width_ratios=[1, 1.15]))

# Left: the two columns of J, drawn at half scale (1 rad/s -> 0.5 m on paper per m/s)
E, H, J = pose(*np.radians([30, 60]))
arm(s, E, H)
s.plot([0, H[0]], [0, H[1]], ls="--", color=INK, lw=1)
arrow(s, H, 0.5 * J[:, 0], RED)
arrow(s, H, 0.5 * J[:, 1], INK)
s.text(H[0] - 0.33, H[1] + 0.21, "column 1", color=RED, ha="center", va="bottom")
s.text(H[0] - 0.21, H[1] - 0.03, "column 2", ha="center", va="top")
s.text(0.05, -0.05, "joint 1", va="center")
s.text(E[0] + 0.04, E[1] - 0.02, "joint 2", va="center")
s.text(H[0] + 0.03, H[1], "hand", va="center")
s.set_title("Columns of the Jacobian", fontsize=11)
s.set_xlim(-0.1, 0.7); s.set_ylim(-0.12, 0.98); bare(s)

# Right: image of the unit circle of joint speeds, at 0.2 m of paper per m/s
u = np.linspace(0, 2 * np.pi, 60)
for q1, q2, lab, off in ((60, 90, r"$90^\circ$", (-0.21, 0.04)), (0, 60, r"$60^\circ$", (0.12, 0.17)),
                         (-50, 10, r"$10^\circ$", (0.17, 0.19))):
    E, H, J = pose(*np.radians([q1, q2]))
    arm(t, E, H)
    e = H[:, None] + 0.2 * J @ np.array([np.cos(u), np.sin(u)])
    t.plot(*e, color=RED, lw=1.6)
    t.text(H[0] + off[0], H[1] + off[1], r"$\theta_2=$" + lab, ha="center", va="center")
t.set_title("Hand velocities for unit joint speed", fontsize=11)
t.set_xlim(-0.45, 1.05); t.set_ylim(-0.85, 0.9); bare(t)
save(fig)
