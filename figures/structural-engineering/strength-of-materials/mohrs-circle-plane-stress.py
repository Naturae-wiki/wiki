"""Mohr's circle for sx = 80, sy = -20, txy = 40 MPa, with the element and the principal element."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, arrow, bare, save

sx, sy, txy = 80, -20, 40
C, R = (sx + sy) / 2, np.hypot((sx - sy) / 2, txy)
tp = 0.5 * np.arctan2(2 * txy, sx - sy)
fig = plt.figure(figsize=(8.4, 5.4))
g = fig.add_gridspec(2, 2, width_ratios=[1, 2.1])


def element(ax, th, s1, s2, t, labels):
    n, m = np.array([np.cos(th), np.sin(th)]), np.array([-np.sin(th), np.cos(th)])
    c = np.array([n + m, -n + m, -n - m, n - m, n + m])
    ax.fill(c[:, 0], c[:, 1], facecolor="#dcd6cc", edgecolor=INK, lw=1.2)
    for u, s, lab in ((n, s1, labels[0]), (m, s2, labels[1])):
        L = 0.45 + abs(s) / 100
        for q in (1, -1):
            if s > 0:
                arrow(ax, q * 1.3 * u, q * L * u, BLUE)
            else:
                arrow(ax, q * (1.3 + L) * u, -q * L * u, BLUE)
        ax.text(*((1.3 + L + 0.45) * u), lab, ha="center", va="center", color=BLUE)
    if t:
        for q in (1, -1):
            arrow(ax, q * (1.14 * n - 0.7 * m), q * 1.4 * m, RED)
            arrow(ax, q * (1.14 * m - 0.7 * n), q * 1.4 * n, RED)
        ax.text(1.4, 1.25, "40", color=RED, ha="center", va="center")
    ax.set_xlim(-3.1, 3.3); ax.set_ylim(-2.5, 2.7); bare(ax)


a = fig.add_subplot(g[0, 0]); element(a, 0, sx, sy, txy, ("80", "20")); a.set_title("Given (MPa)")
a = fig.add_subplot(g[1, 0]); element(a, tp, C + R, C - R, 0, (f"{C+R:.0f}", f"{R-C:.0f}"))
a.set_title(f"Principal, turned {np.degrees(tp):.1f}°")

ax = fig.add_subplot(g[:, 1])
p = np.linspace(0, 2 * np.pi, 73)
ax.plot(C + R * np.cos(p), R * np.sin(p), color=INK, lw=1.8)
ax.axhline(0, color=INK, lw=0.8); ax.axvline(0, color=INK, lw=0.8)
ax.plot([sx, sy], [txy, -txy], color=BLUE, lw=1.5)
th = np.radians(30)
sn = C + (sx - sy) / 2 * np.cos(2 * th) + txy * np.sin(2 * th)
tn = -(sx - sy) / 2 * np.sin(2 * th) + txy * np.cos(2 * th)
ax.plot([C, sn], [0, tn], color=RED, lw=1.5, ls="--")
ax.plot([sx, sy, C], [txy, -txy, 0], "o", color=BLUE); ax.plot(sn, tn, "s", color=RED)
ax.plot([C + R, C - R], [0, 0], "D", color=INK, ms=5)
q = np.linspace(2 * tp, 2 * tp - 2 * th, 16)
ax.plot(C + 24 * np.cos(q[:-2]), 24 * np.sin(q[:-2]), color=RED, lw=1.3)
ax.annotate("", (C + 24 * np.cos(q[-1]), 24 * np.sin(q[-1])), (C + 24 * np.cos(q[-4]), 24 * np.sin(q[-4])),
            arrowprops=dict(arrowstyle="-|>", color=RED, lw=1.3, shrinkA=0, shrinkB=0))
ax.text(C + 27, 9, "60°", color=RED)
ax.text(sx + 4, txy + 6, "X (80, 40)", va="center"); ax.text(sy - 5, -txy - 5, "Y (−20, −40)", ha="right", va="center")
ax.text(sn + 4, tn - 3, "N, plane at 30°", color=RED, va="center")
ax.text(C - 2, 8, "C (30, 0)", ha="right", va="center")
ax.text(C + R + 3, 6, f"{C+R:.0f}", va="center"); ax.text(C - R - 3, 6, f"−{R-C:.0f}", ha="right", va="center")
ax.set_xlim(-75, 140); ax.set_ylim(78, -78); ax.set_aspect("equal")
ax.set_xlabel("normal stress (MPa)"); ax.set_ylabel("shear stress (MPa), positive down")
fig.tight_layout()
save(fig)
