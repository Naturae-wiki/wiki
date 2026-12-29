import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

# Left: section through an arc with back-arc basin, vertical and horizontal scales equal.
# The slab top is an arc of a circle (radius 150 km) joined to a straight 50 degree segment.
fig, (ax, bx) = plt.subplots(1, 2, figsize=(10, 4.0), gridspec_kw=dict(width_ratios=[1.75, 1]))
dip, R = np.radians(50), 150.0
th = np.linspace(0, dip, 25)
xs, zs = R * np.sin(th), R * (1 - np.cos(th))
Lm = (250 - zs[-1]) / np.sin(dip)
X = np.concatenate([[-130], xs, [xs[-1] + Lm * np.cos(dip)]])
Z = np.concatenate([[0], zs, [250]]) + 6
ang = np.concatenate([[0], th, [dip]])
Tk = 80
Xb, Zb = X - Tk * np.sin(ang), Z + Tk * np.cos(ang)
xa = np.interp(120, Z, X)
# overriding plate: arc lithosphere, thinned at the back-arc centre
xc = xa + 150
top = np.array([[12, 6], [60, 2], [xa - 25, 0], [xa + 30, 0], [xc - 45, 4], [xc + 60, 4], [470, 0]])
bot = np.array([[470, 70], [xc + 90, 55], [xc + 12, 12], [xc - 12, 12], [xa + 35, 45], [xa - 30, 55]])
s = np.interp(55, Z, X)
ax.fill([-130, 470, 470, -130], [0, 0, 260, 260], fc="#f6eee2", ec="none")
ax.fill(np.r_[X, Xb[::-1]], np.r_[Z, Zb[::-1]], fc="#9aa7ad", ec=INK, lw=1)
m = (Z > 6) & (Z < 55)
ax.fill(np.r_[top[:, 0], bot[:, 0], [s], X[m][::-1]], np.r_[top[:, 1], bot[:, 1], [55], Z[m][::-1]], fc="#d9b98a", ec=INK, lw=1)
ax.fill([xa - 16, xa, xa + 16], [0, -14, 0], fc=RED, ec=INK, lw=0.8)
ax.plot([-130, 5], [0, 0], color=BLUE, lw=1)
ax.plot([xa, xa], [0, 120], color=RED, lw=1.4, ls="--")
for d in (84, 98, 112):
    x0 = np.interp(d, Z, X)
    arrow(ax, (x0 + 5, d - 3), (4, -20), color=BLUE, lw=1.2)
arrow(ax, (xc + 5, 95), (0, -65), color=RED)
arrow(ax, (-110, 45), (70, 0)); arrow(ax, (-5, -22), (-55, 0), color=RED)
arrow(ax, (xc - 18, -9), (-36, 0)); arrow(ax, (xc + 18, -9), (36, 0))
ax.text(xa, -20, "arc", ha="center", color=RED); ax.text(xc, -20, "back-arc basin", ha="center")
ax.text(6, -20, "trench", ha="left"); ax.text(-62, -20, "rollback", ha="right", color=RED)
ax.text(xa + 5, 74, "120 km", color=RED); ax.text(330, 165, "mantle wedge", ha="center")
ax.text(np.interp(190, Z, X) - 32, 200, "slab", ha="center")
ax.set_xlim(-130, 470); ax.set_ylim(262, -36); bare(ax)
d = np.linspace(20, 75, 40)
for h, c, ls in ((173, INK, ":"), (120, RED, "-"), (60, BLUE, "--")):
    bx.plot(d, h / np.tan(np.radians(d)), color=c, ls=ls, lw=2)
bx.text(38, 235, "slab 173 km\nbelow arc"); bx.text(28, 126, "120 km", color=RED); bx.text(21, 82, "60 km", color=BLUE)
bx.scatter([30, 45, 60], [208, 120, 69], color=RED, zorder=3)
bx.set_xlim(20, 75); bx.set_ylim(0, 400)
bx.set_xticks([20, 30, 45, 60, 75]); bx.set_yticks([0, 100, 200, 300, 400])
bx.set_xlabel("dip of the slab (degrees)"); bx.set_ylabel("trench to arc (km)")
fig.tight_layout()
save(fig)
