import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, OCHRE, arrow, bare, save

d1, a2, a3 = 0.40, 0.50, 0.40  # m
q1, q2, q3 = np.radians([30, 60, -45])

fig, (s, t) = plt.subplots(1, 2, figsize=(9, 4.9), gridspec_kw=dict(width_ratios=[1.25, 1]))

# Side view: the vertical plane that contains the arm
S = np.array([0, d1])
E = S + a2 * np.array([np.cos(q2), np.sin(q2)])
H = E + a3 * np.array([np.cos(q2 + q3), np.sin(q2 + q3)])
s.plot([-0.2, 0.75], [0, 0], color=INK, lw=1)
for p, q, c in ((np.zeros(2), S, INK), (S, E, BLUE), (E, H, OCHRE)):
    s.plot([p[0], q[0]], [p[1], q[1]], color=c, lw=6, solid_capstyle="round", alpha=0.55)
for p in (S, E):
    s.plot(*p, "o", ms=11, mfc="white", mec=INK, mew=1.8, zorder=5)
s.plot(*H, "s", ms=7, color=INK, zorder=5)
s.plot([0, 0.30], [d1, d1], ls="--", color=INK, lw=1)
ext = E + 0.30 * np.array([np.cos(q2), np.sin(q2)])
s.plot([E[0], ext[0]], [E[1], ext[1]], ls="--", color=INK, lw=1)
u = np.linspace(0, q2, 30)
s.plot(0.15 * np.cos(u), d1 + 0.15 * np.sin(u), color=INK, lw=1.2)
s.text(0.155, d1 + 0.07, r"$\theta_2=60^\circ$")
u = np.linspace(q2 + q3, q2, 30)
s.plot(E[0] + 0.17 * np.cos(u), E[1] + 0.17 * np.sin(u), color=INK, lw=1.2)
s.text(E[0] + 0.03, E[1] + 0.16, r"$\theta_3=-45^\circ$", ha="right")
arrow(s, H, 0.17 * np.array([np.cos(q2 + q3), np.sin(q2 + q3)]), RED)
arrow(s, H, 0.17 * np.array([-np.sin(q2 + q3), np.cos(q2 + q3)]), RED)
s.text(H[0] + 0.12, H[1] - 0.04, r"$x_3$", color=RED)
s.text(H[0] - 0.02, H[1] + 0.17, r"$y_3$", color=RED, ha="right")
s.text(-0.03, 0.17, r"$d_1$", ha="right")
s.text(0.09, 0.66, r"$a_2$", ha="right", color=BLUE)
s.text(0.46, 0.82, r"$a_3$", color=OCHRE)
s.plot([H[0], H[0]], [0, H[1] - 0.02], ls=":", color=INK, lw=1)
s.text(H[0] + 0.015, 0.25, r"$0.937$ m")
s.annotate("", (0, -0.06), (H[0], -0.06), arrowprops=dict(arrowstyle="<->", color=INK, lw=1))
s.text(H[0] / 2, -0.085, r"$r=0.636$ m", ha="center", va="top")
s.set_title("In the vertical plane of the arm")
s.set_xlim(-0.2, 0.86); s.set_ylim(-0.2, 1.17)
bare(s)

# Top view
r = H[0]
P = r * np.array([np.cos(q1), np.sin(q1)])
arrow(t, (0, 0), (0.72, 0)); arrow(t, (0, 0), (0, 0.55))
t.text(0.70, -0.07, r"$x_0$"); t.text(-0.08, 0.50, r"$y_0$")
t.plot([0, P[0]], [0, P[1]], color=OCHRE, lw=6, alpha=0.55, solid_capstyle="round")
e = E[0] * np.array([np.cos(q1), np.sin(q1)])
t.plot([0, e[0]], [0, e[1]], color=BLUE, lw=6, alpha=0.75, solid_capstyle="round")
t.plot(0, 0, "o", ms=11, mfc="white", mec=INK, mew=1.8, zorder=5)
t.plot(*P, "s", ms=7, color=INK, zorder=5)
t.plot([P[0], P[0]], [0, P[1]], ls=":", color=INK, lw=1)
t.plot([0, P[0]], [P[1], P[1]], ls=":", color=INK, lw=1)
u = np.linspace(0, q1, 20)
t.plot(0.2 * np.cos(u), 0.2 * np.sin(u), color=INK, lw=1.2)
t.text(0.215, 0.035, r"$\theta_1=30^\circ$")
t.text(P[0], -0.03, r"$0.551$ m", ha="center", va="top")
t.text(0.02, P[1] + 0.02, r"$0.318$ m")
t.set_title("From above")
t.set_xlim(-0.12, 0.78); t.set_ylim(-0.15, 0.62)
bare(t)
save(fig)
