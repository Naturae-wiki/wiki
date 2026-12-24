"""Shear stress in a solid and a hollow shaft under one torque; closed and slit thin tubes."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, arrow, bare, save

T = 30e3 / (2 * np.pi * 1500 / 60) * 1e3  # N mm


def ring(ax, cx, ri, ro, gap=0.0):
    a = np.linspace(gap, 2 * np.pi - gap, 49)
    if not gap:
        if ri:
            ax.add_patch(plt.matplotlib.patches.Annulus((cx, 0), ro, ro - ri, facecolor="#dcd6cc", edgecolor=INK, lw=1))
        else:
            ax.add_patch(plt.Circle((cx, 0), ro, facecolor="#dcd6cc", edgecolor=INK, lw=1))
        return
    x = np.r_[ro * np.cos(a), ri * np.cos(a[::-1])]
    y = np.r_[ro * np.sin(a), ri * np.sin(a[::-1])]
    ax.fill(cx + x, y, facecolor="#dcd6cc", edgecolor=INK, lw=1)


fig, (a1, a2) = plt.subplots(2, 1, figsize=(6.6, 6.6), height_ratios=[1, 1.05])
k = 1.3  # mm of drawing per MPa
for cx, di, do, name in [(0, 0, 40, "solid, 40 mm"), (80, 40, 50, "hollow, 50/40 mm")]:
    J = np.pi / 32 * (do**4 - di**4)
    ring(a1, cx, di / 2, do / 2)
    if di == 0:
        a1.plot([cx], [0], "o", color=INK, ms=3)
    lo = max(di / 2, 0)
    for s in (1, -1):
        a1.plot([cx, cx], [s * lo, s * do / 2], color=INK, lw=1)
        tau = T * np.array([lo, do / 2]) / J
        a1.plot(cx - s * k * tau, s * np.array([lo, do / 2]), color=RED, lw=1.8)
        for r in np.linspace(lo, do / 2, 4 if di == 0 else 3)[1 if di == 0 else 0:]:
            arrow(a1, (cx, s * r), (-s * k * T * r / J, 0), RED, lw=1.2)
    a1.text(cx, -35, f"{name}\nmax {T * do / 2 / J:.1f} MPa", ha="center", va="center")
a1.set_xlim(-32, 112); a1.set_ylim(-42, 28); bare(a1)
a1.set_title("Same torque, 191 N m")

ro, ri, rm = 25, 17, 21
ring(a2, 0, ri, ro); ring(a2, 80, ri, ro, 0.06)
for cx in (0, 80):
    for d in np.radians(range(60, 360, 60)):
        u, t = np.array([np.cos(d), np.sin(d)]), np.array([-np.sin(d), np.cos(d)])
        if cx == 0:
            arrow(a2, np.array([cx, 0]) + rm * u - 5 * t, 10 * t, BLUE, lw=1.6)
        else:
            arrow(a2, np.array([cx, 0]) + (rm + 2.1) * u - 4 * t, 8 * t, BLUE, lw=1.3)
            arrow(a2, np.array([cx, 0]) + (rm - 2.1) * u + 4 * t, -8 * t, RED, lw=1.3)
a2.annotate("slit", (80 + 22, 0), (112, 9), ha="center", arrowprops=dict(arrowstyle="-", color=INK, lw=0.8))
a2.text(0, 0, "closed", ha="center", va="center"); a2.text(80, 0, "open", ha="center", va="center")
a2.text(0, -34, "large lever arm", ha="center", va="center")
a2.text(80, -34, "tiny lever arm", ha="center", va="center")
a2.set_xlim(-32, 118); a2.set_ylim(-41, 28); bare(a2)
a2.set_title("Thin tubes (wall thickened)")
fig.tight_layout()
save(fig)
