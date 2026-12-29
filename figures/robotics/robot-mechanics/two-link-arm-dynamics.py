"""Two-link arm with its inertial parameters, and the torque terms during a one-second move."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, arrow, bare, save

A1, A2, L1, L2, M1, M2, G = 0.5, 0.4, 0.25, 0.2, 4.0, 3.0, 9.81
I1, I2 = M1 * A1**2 / 12, M2 * A2**2 / 12
fig = plt.figure(figsize=(8.6, 4.2))
gs = fig.add_gridspec(2, 2, width_ratios=[1, 1.35])
ax, p, q = fig.add_subplot(gs[:, 0]), fig.add_subplot(gs[0, 1]), fig.add_subplot(gs[1, 1])

t1, t2 = np.radians([30, 60])
u1 = np.array([np.cos(t1), np.sin(t1)])
u2 = np.array([np.cos(t1 + t2), np.sin(t1 + t2)])
el, hand = A1 * u1, A1 * u1 + A2 * u2
ax.plot([0, 0.35], [0, 0], color="0.6", lw=1, ls="--")
ax.plot(*np.array([el, el + 0.2 * u1]).T, color="0.6", lw=1, ls="--")
ax.plot(*np.array([[0, 0], el]).T, color=INK, lw=6, solid_capstyle="round")
ax.plot(*np.array([el, hand]).T, color=BLUE, lw=6, solid_capstyle="round")
for c in ((0, 0), el):
    ax.plot(*c, "o", color="white", mec=INK, ms=11, mew=2, zorder=5)
for c, m in ((L1 * u1, "$m_1g_0$"), (el + L2 * u2, "$m_2g_0$")):
    ax.plot(*c, "o", color="white", mec=INK, ms=5, zorder=6)
    arrow(ax, c, (0, -0.15), RED)
    ax.text(c[0] + (0.02 if m == "$m_1g_0$" else -0.02), c[1] - 0.14, m, color=RED, fontsize=11,
            ha="left" if m == "$m_1g_0$" else "right")
a = np.linspace(0, t1, 15)
ax.plot(0.13 * np.cos(a), 0.13 * np.sin(a), color=INK, lw=1)
ax.text(0.145, 0.025, "$\\theta_1$", fontsize=12)
a = np.linspace(t1, t1 + t2, 15)
ax.plot(el[0] + 0.1 * np.cos(a), el[1] + 0.1 * np.sin(a), color=INK, lw=1)
ax.text(el[0] + 0.065, el[1] + 0.1, "$\\theta_2$", fontsize=12)
ax.text(0.10, 0.17, "$a_1$", fontsize=12)
ax.text(hand[0] - 0.075, hand[1] - 0.07, "$a_2$", fontsize=12)
ax.set(xlim=(-0.06, 0.66), ylim=(-0.1, 0.7))
bare(ax)

s = np.linspace(0, 1, 31)
pos, vel, acc = 10*s**3 - 15*s**4 + 6*s**5, 30*s**2 - 60*s**3 + 30*s**4, 60*s - 180*s**2 + 120*s**3
D = np.radians([90, -60])
th1, th2 = np.radians(-30) + D[0] * pos, np.radians(90) + D[1] * pos
d1, d2, dd1, dd2 = D[0] * vel, D[1] * vel, D[0] * acc, D[1] * acc
c2, h = np.cos(th2), M2 * A1 * L2 * np.sin(th2)
m11 = M1 * L1**2 + I1 + I2 + M2 * (A1**2 + L2**2 + 2 * A1 * L2 * c2)
m12, m22 = I2 + M2 * (L2**2 + A1 * L2 * c2), I2 + M2 * L2**2
g2 = M2 * L2 * G * np.cos(th1 + th2)
g1 = (M1 * L1 + M2 * A1) * G * np.cos(th1) + g2
for b, terms, name in ((p, (m11 * dd1 + m12 * dd2, -h * (2 * d1 * d2 + d2**2), g1), "joint 1 (N m)"),
                       (q, (m12 * dd1 + m22 * dd2, h * d1**2, g2), "joint 2 (N m)")):
    b.axhline(0, color="0.8", lw=0.8)
    b.plot(s, sum(terms), color=INK, lw=2.6, label="total")
    for y, col, ls, lab in zip(terms, (BLUE, RED, "0.45"), ("--", "-", ":"), ("inertia", "velocity", "gravity")):
        b.plot(s, y, color=col, ls=ls, lw=1.6, label=lab)
    b.set(xlim=(0, 1), xticks=[0, 0.5, 1], ylabel=name)
p.legend(ncol=4, fontsize=8, frameon=False, loc="lower left", bbox_to_anchor=(-0.03, 1.0), columnspacing=1, handlelength=1.8)
p.set_yticks([0, 20, 40])
q.set_yticks([-2, 0, 2, 4])
q.set_xlabel("time (s)")
fig.tight_layout()
save(fig)
