"""Hodographs at 850 and 500 hPa: warm advection (veering) and cold advection (backing)."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, arrow, bare, save


def vec(direction, speed):
    a = np.radians(direction)
    return np.array([-speed * np.sin(a), -speed * np.cos(a)])


fig, axes = plt.subplots(1, 2, figsize=(9.2, 4.3))
V2 = vec(250, 22)
for ax, d1, title in ((axes[0], 200, "Veering: warm advection"), (axes[1], 290, "Backing: cold advection")):
    V1 = vec(d1, 10)
    VT = V2 - V1
    t = VT / np.hypot(*VT)
    n = np.array([-t[1], t[0]])            # to the left of the thermal wind: cold side
    s0 = (V1 @ n)
    for k in (-8, -4, 0, 4, 8):            # isotherms, parallel to the thermal wind
        c = 9 * t + (s0 + k) * n + ((V1 @ t)) * t
        p, q = c - 40 * t, c + 40 * t
        ax.plot([p[0], q[0]], [p[1], q[1]], color=INK, lw=0.7, ls=":")
    arrow(ax, (0, 0), V1, BLUE, lw=2)
    arrow(ax, (0, 0), V2, INK, lw=2)
    arrow(ax, V1, VT, RED, lw=2.6)
    ax.set(xlim=(-3, 24), ylim=(-8, 15), xticks=[0, 10, 20], yticks=[0, 10], xlabel="towards east (m/s)")
    ax.set_aspect("equal")
    ax.set_title(title, fontsize=11)
box = dict(facecolor="white", edgecolor="none", pad=1.5, alpha=0.9)
L, R = axes
L.set_ylabel("towards north (m/s)")
kw = dict(fontsize=10, bbox=box, ha="center", va="center")
L.text(0.0, 6.0, "850 hPa", color=BLUE, **kw); L.text(12, 2.6, "500 hPa", **kw)
L.text(13, 10.2, "thermal wind", color=RED, **kw)
L.text(19, 13, "COLD", **kw); L.text(19, -4, "WARM", **kw)
R.text(3.6, -3.6, "850 hPa", color=BLUE, **kw); R.text(8, 5.0, "500 hPa", **kw)
R.text(17.6, 0.6, "thermal wind", color=RED, **kw)
R.text(3, 11, "COLD", **kw); R.text(20.5, -5, "WARM", **kw)
fig.tight_layout()
save(fig)
