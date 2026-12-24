import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, arrow, bare, save

L1, L2 = 0.40, 0.30
fig, (ax, bx) = plt.subplots(1, 2, figsize=(9, 4.6), gridspec_kw=dict(width_ratios=[1.25, 1]))
t = np.linspace(0, 2 * np.pi, 90)
R, r = L1 + L2, L1 - L2
ax.fill(np.r_[R * np.cos(t), r * np.cos(t[::-1])], np.r_[R * np.sin(t), r * np.sin(t[::-1])],
        color=BLUE, alpha=0.12, lw=0)
ax.plot(R * np.cos(t), R * np.sin(t), color=BLUE, lw=1.3)
ax.plot(r * np.cos(t), r * np.sin(t), color=BLUE, lw=1.3, ls="--")
a, b = np.radians(30), np.radians(60)
E = np.array([L1 * np.cos(a), L1 * np.sin(a)])
P = E + L2 * np.array([np.cos(a + b), np.sin(a + b)])
# the other posture that reaches the same tip: reflect the elbow in the line OP
u = P / np.hypot(*P)
E2 = 2 * (E @ u) * u - E
ax.plot([0, E2[0], P[0]], [0, E2[1], P[1]], color=INK, lw=1.4, ls=":", marker="o", ms=4)
ax.plot([0, E[0], P[0]], [0, E[1], P[1]], color=RED, lw=4, solid_capstyle="round")
ax.plot([0, E[0]], [0, E[1]], "o", color="white", mec=INK, ms=9, mew=1.5)
ax.plot(*P, "o", color=INK, ms=6)
ax.plot([E[0], E[0] * 1.45], [E[1], E[1] * 1.45], color=INK, lw=0.8, ls="--")
ax.plot([0, 0.28], [0, 0], color=INK, lw=0.8, ls="--")
s = np.linspace(0, a, 12); ax.plot(0.2 * np.cos(s), 0.2 * np.sin(s), color=INK, lw=1)
s = np.linspace(a, a + b, 12); ax.plot(E[0] + 0.09 * np.cos(s), E[1] + 0.09 * np.sin(s), color=INK, lw=1)
ax.text(0.22, 0.035, r"$\theta_1$"); ax.text(E[0] + 0.065, E[1] + 0.1, r"$\theta_2$")
ax.text(0.2, 0.17, r"$l_1$", color=RED, ha="right"); ax.text(E[0] + 0.02, 0.38, r"$l_2$", color=RED)
ax.text(P[0] - 0.03, P[1] + 0.02, "tip", ha="right")
ax.text(0, -0.40, "reachable", ha="center", color=BLUE)
ax.text(0, -0.8, r"outer radius $l_1+l_2=0.70$ m, inner $l_1-l_2=0.10$ m", ha="center", fontsize=9)
bare(ax); ax.set_xlim(-0.8, 0.8); ax.set_ylim(-0.86, 0.76)

Q = np.array([[.82, .55], [.78, .61], [.85, .60], [.80, .52], [.75, .57]])
m = Q.mean(0); d = np.hypot(*(Q - m).T); rp = d.mean() + 3 * d.std(ddof=1)
bx.plot(0, 0, "+", color=INK, ms=16, mew=2); bx.text(0.0, -0.13, "commanded", ha="center")
arrow(bx, (0, 0), m, color=BLUE, lw=1.6)
bx.text(0.36, 0.40, f"accuracy {np.hypot(*m):.2f} mm", color=BLUE, ha="right")
bx.plot(*Q.T, "o", color=RED, ms=3.5)
bx.plot(m[0] + rp * np.cos(t), m[1] + rp * np.sin(t), color=RED, lw=1.2, ls="--")
bx.text(m[0], m[1] + 0.12, f"repeatability {rp:.2f} mm", color=RED, ha="center")
bx.plot([0.6, 0.8], [-0.02, -0.02], color=INK, lw=2); bx.text(0.7, -0.10, "0.2 mm", ha="center", fontsize=9)
bare(bx); bx.set_xlim(-0.35, 1.25); bx.set_ylim(-0.3, 0.95)
save(fig)
