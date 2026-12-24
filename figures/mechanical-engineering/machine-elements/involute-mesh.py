"""Involute teeth in mesh, 18 and 36 teeth, module 4 mm, pressure angle 20 degrees, to scale."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

m, z1, z2, al = 4.0, 18, 36, np.radians(20)
r1, r2 = m*z1/2, m*z2/2
rb1, rb2 = r1*np.cos(al), r2*np.cos(al)
inv = lambda a: np.tan(a) - a


def gear(z, r, rb):
    """Outline in polar form with one tooth centred on angle 0; addendum m, dedendum 1.25 m."""
    ra, rf = r + m, r - 1.25*m
    rad = max(rb, rf) + (ra - max(rb, rf))*np.linspace(0, 1, 8)**2
    half = np.pi/(2*z) + inv(al) - inv(np.arccos(np.clip(rb/rad, -1, 1)))
    R = np.r_[rf, rad, rad[::-1], rf]
    A = np.r_[-half[0], -half, half[::-1], half[0]]
    th = np.concatenate([A + 2*np.pi*i/z for i in range(z)])
    return np.tile(R, z), th


fig, ax = plt.subplots(figsize=(6.4, 5.2))
# pitch point at the origin, small gear below, large gear above; the pinion turns anticlockwise
for z, r, rb, cy, base, col in [(z1, r1, rb1, -r1, np.pi/2, BLUE), (z2, r2, rb2, r2, -np.pi/2, RED)]:
    R, th = gear(z, r, rb)
    # pinion: left flank of a tooth passes through P; wheel: the facing flank of the tooth to its left
    ang = th + base - np.pi/(2*z)
    x, y = R*np.cos(ang), cy + R*np.sin(ang)
    x, y = np.r_[x, x[0]], np.r_[y, y[0]]
    keep = (np.abs(x) < 36) & (np.abs(y) < 34)
    x, y = np.where(keep, x, np.nan), np.where(keep, y, np.nan)
    ax.plot(x, y, color=col, lw=1.8)
    for rad, ls in [(r, "-."), (rb, ":")]:
        t = np.linspace(-0.6, 0.6, 60) + base
        ax.plot(rad*np.cos(t), cy + rad*np.sin(t), color=col, lw=1.0, ls=ls)
# line of action: normal to the touching flanks, tangent to both base circles
u = np.array([-np.cos(al), np.sin(al)])
N1, N2 = -u*r1*np.sin(al), u*r2*np.sin(al)
ax.plot([N1[0], N2[0]], [N1[1], N2[1]], color=INK, lw=1.6)
ax.plot(*np.c_[N1, N2], "o", color=INK, ms=5)
ax.plot([0, 0], [-27, 27], color=INK, lw=0.8, ls="--")
ax.plot(0, 0, "o", color=INK, ms=6)
ax.text(1.5, -3.2, "$P$", fontsize=14)
ax.text(N1[0] + 1.2, N1[1] - 1.8, "$N_1$", fontsize=13)
ax.text(N2[0] - 4.4, N2[1] + 0.6, "$N_2$", fontsize=13)
ax.text(1.2, -26, "to $O_1$", fontsize=11)
ax.text(1.2, 24.5, "to $O_2$", fontsize=11)
ax.text(-27, 27.5, "wheel, 36 teeth", color=RED, fontsize=11)
ax.text(-27, -29, "pinion, 18 teeth", color=BLUE, fontsize=11)
ax.set_xlim(-30, 28)
ax.set_ylim(-30, 30)
bare(ax)
save(fig)
