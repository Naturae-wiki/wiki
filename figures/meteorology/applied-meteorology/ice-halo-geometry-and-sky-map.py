import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

n = 1.31
rad, deg = np.radians, np.degrees
fig = plt.figure(figsize=(9.8, 4.0))
a, b, c = (fig.add_axes(r) for r in ([0.0, .1, .27, .8], [.335, .16, .235, .7], [.6, .02, .4, .92]))
# (a) hexagonal crystal seen along its axis, ray at minimum deviation
ang = rad(np.arange(0, 361, 60))
a.plot(np.cos(ang), np.sin(ang), color=INK)
s3 = np.sqrt(3) / 2
# side faces with outward normals at 150 and 30 degrees; the inner ray is horizontal
P, Q = np.array([-.75, s3 / 2]), np.array([.75, s3 / 2])
d = rad(21.84 / 2)
v = np.array([np.cos(d), np.sin(d)])
a.plot([P[0] - 1.1 * v[0], P[0]], [P[1] - 1.1 * v[1], P[1]], color=RED)
a.plot([P[0], Q[0]], [P[1], Q[1]], color=RED)
w = np.array([np.cos(d), -np.sin(d)])
arrow(a, Q, 1.1 * w, color=RED)
a.plot([P[0], P[0] + 2.65 * v[0]], [P[1], P[1] + 2.65 * v[1]], color=INK, lw=.8, ls=":")
for sx in (-1, 1):   # faces that form the prism, prolonged to its apex
    a.plot([sx * .5, 0], [s3, 2 * s3], color=INK, lw=.8, ls="--")
a.text(0, 1.28, "60°", ha="center", fontsize=9)
a.text(1.95, .5, "22°", ha="center", va="center", fontsize=9)
a.set(xlim=(-2, 2.3), ylim=(-1.1, 1.9)); bare(a)
a.set_title("(a) path in a crystal")
# (b) deviation curves
for A, ls, col in ((60, "-", RED), (90, "--", BLUE)):
    lo = deg(np.arcsin(min(1, n * np.sin(rad(A) - np.arcsin(1 / n)))))
    i = np.linspace(lo + 1e-6, 90, 60)
    b.plot(i, i + deg(np.arcsin(np.clip(n * np.sin(rad(A) - np.arcsin(np.sin(rad(i)) / n)), -1, 1))) - A, ls=ls, color=col)
b.text(36, 14, "60° prism", color=RED, fontsize=9)
b.text(40, 60, "90° prism", color=BLUE, fontsize=9)
b.set(xlim=(0, 90), ylim=(0, 65), xticks=[0, 41, 68, 90], yticks=[0, 22, 46],
      xlabel="angle of incidence (°)", ylabel="deviation (°)", title="(b) deviation")
# (c) sky, stereographic projection centred at altitude 40 deg, Sun at 20 deg
C = rad(40)
def proj(az, alt):
    az, alt = rad(np.asarray(az, float)), rad(np.asarray(alt, float))
    k = 2 / (1 + np.sin(C) * np.sin(alt) + np.cos(C) * np.cos(alt) * np.cos(az))
    return k * np.cos(alt) * np.sin(az), k * (np.cos(C) * np.sin(alt) - np.sin(C) * np.cos(alt) * np.cos(az))
H0 = 20
def ring(R):
    t = np.linspace(0, 2 * np.pi, 60)
    s, z, h, R = np.array([np.cos(rad(H0)), 0, np.sin(rad(H0))]), np.array([-np.sin(rad(H0)), 0, np.cos(rad(H0))]), np.array([0, 1, 0]), rad(R)
    p = np.cos(R) * s[:, None] + np.sin(R) * (np.outer(z, np.cos(t)) + np.outer(h, np.sin(t)))
    az, alt = deg(np.arctan2(p[1], p[0])), deg(np.arcsin(p[2]))
    alt = np.where(alt < 0, np.nan, alt)
    return proj(az, alt)
az = np.linspace(-75, 75, 50)
c.plot(*proj(az, 0 * az), color=INK, lw=1.5)
c.plot(*ring(21.84), color=RED)
c.plot(*ring(45.7), color=BLUE, ls="--", lw=1.2)
c.plot(*proj(np.linspace(-62, 62, 40), np.full(40, H0)), color=INK, lw=.8, ls=":")
sza = deg(np.arcsin(np.sqrt(n**2 - np.cos(rad(H0))**2)))
c.plot(*proj(np.linspace(-50, 50, 25), np.full(25, sza)), color=GREEN, lw=3)
c.plot(*proj([0, 0], [H0 + 1, H0 + 12]), color=OCHRE, lw=3)
c.plot(*proj([0], [H0]), "o", color=OCHRE, ms=10, mec=INK)
c.plot(*proj([-24.58, 24.58], [H0, H0]), "D", color=RED, ms=7, mec=INK)
c.plot(*proj([0], [90]), "+", color=INK, ms=9)
def lab(az, alt, t, dx=0, dy=0, **k):
    x, y = proj(az, alt); c.text(x + dx, y + dy, t, fontsize=8, **k)
lab(0, 90, "zenith", dx=.06, ha="left", va="center")
lab(0, 75, "circumzenithal arc", ha="center", va="bottom")
lab(0, 42.5, "22° halo", dy=.0, ha="center", va="bottom")
lab(0, 57, "46° halo", ha="center", va="center")
lab(27, H0, "sun dog", dx=.03, dy=-.08, ha="left")
lab(0, 28, "pillar", dx=.05, ha="left")
lab(0, 14, "Sun", ha="center", va="center")
lab(-72, H0, "parhelic circle", dy=.02, ha="center")
lab(0, 0, "horizon", dy=-.1, ha="center")
bare(c); c.set_title("(c) sky, Sun 20° high")
save(fig)
# strip indentation, comments and spare decimals of the paths to keep the file light
import re
svg = Path(__file__).with_suffix(".svg")
text = re.sub(r"\n\s+", "\n", re.sub(r"<!--.*?-->", "", svg.read_text()))
svg.write_text(re.sub(r' d="[^"]*"', lambda m: re.sub(r"(\.\d\d)\d+", r"\1", m[0]), text))
