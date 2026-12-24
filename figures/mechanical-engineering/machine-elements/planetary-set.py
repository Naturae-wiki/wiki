"""Planetary set with 24, 18 and 60 teeth, pitch circles to scale, ring held; velocities along one radius."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

zs, zp, zr = 24, 18, 60
rs, rp, rr = zs/2, zp/2, zr/2          # module 1: radii in modules
rc = rs + rp
fig, (ax, bx) = plt.subplots(1, 2, figsize=(8.6, 4.3), width_ratios=[1.35, 1], sharey=True)
t = np.linspace(0, 2*np.pi, 90)
ax.fill(rs*np.cos(t), rs*np.sin(t), color=BLUE, alpha=0.18, lw=0)
ax.plot(rs*np.cos(t), rs*np.sin(t), color=BLUE)
ax.plot(rr*np.cos(t), rr*np.sin(t), color=INK, lw=2.6)
for k in range(3):
    a = np.pi/2 + 2*np.pi*k/3
    c = rc*np.array([np.cos(a), np.sin(a)])
    ax.fill(c[0] + rp*np.cos(t), c[1] + rp*np.sin(t), color=RED, alpha=0.15, lw=0)
    ax.plot(c[0] + rp*np.cos(t), c[1] + rp*np.sin(t), color=RED)
    ax.plot([0, c[0]], [0, c[1]], color=GREEN, lw=4, solid_capstyle="round")
    ax.plot(*c, "o", color=GREEN, ms=7)
ax.plot(0, 0, "o", color=GREEN, ms=7)
ax.text(0, -8, "sun", ha="center", color=BLUE, fontsize=12)
ax.text(-rc*0.866, -16.5, "planet", ha="center", color=RED, fontsize=12)
ax.text(13.2, 1.5, "carrier", color=GREEN, fontsize=11)
ax.text(0, -28, "ring (held)", ha="center", va="bottom", fontsize=12)
bare(ax)
# speeds along the upper vertical radius, unit: pitch speed of the sun
vs = 1.0
vc = vs/2
bx.axvline(0, color=INK, lw=1)
bx.plot([0, vs], [0, rs], color=BLUE)
bx.plot([vs, 0], [rs, rr], color=RED)
bx.plot([0, vc], [0, rc], color=GREEN, ls="--")
arrow(bx, (0, rs), (vs, 0), color=BLUE)
arrow(bx, (0, rc), (vc, 0), color=GREEN)
bx.plot(0, rr, "o", color=INK)
bx.text(vs + 0.04, rs, "$v$", va="center", fontsize=13)
bx.text(vc + 0.08, rc, "$v/2$", va="center", fontsize=13)
bx.text(0.08, rr, "ring: 0", va="center", fontsize=12)
bx.text(0.62, 4.5, "sun", color=BLUE, fontsize=12)
bx.set_xlim(-0.1, 1.3)
bx.axis("off")
save(fig)
