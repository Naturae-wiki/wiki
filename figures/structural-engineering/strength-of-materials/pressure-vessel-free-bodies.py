import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, arrow, bare, save

fig, (a, b) = plt.subplots(1, 2, figsize=(10, 4.4), gridspec_kw=dict(width_ratios=[1, 1.15]))

# Left: upper half of a slice of the cylinder. Thickness exaggerated.
r, t = 1.0, 0.1
th = np.linspace(0, np.pi, 40)
xs = np.r_[r*np.cos(th), (r + t)*np.cos(th[::-1])]
ys = np.r_[r*np.sin(th), (r + t)*np.sin(th[::-1])]
a.fill(xs, ys, fc="#d9d2c6", ec=INK, lw=1.4)
a.plot([-r, r], [0, 0], color=INK, lw=0.9, ls=":")
for x in np.linspace(-0.8, 0.8, 7):
    arrow(a, (x, 0.02), (0, 0.3), BLUE, lw=1.5)
for x in (-r - t/2, r + t/2):
    arrow(a, (x, 0), (0, -0.5), RED, lw=2.6)
a.text(0, 0.38, r"$p\,(2r\,\Delta x)$", color=BLUE, ha="center", fontsize=12)
a.text(-1.12, -0.36, r"$\sigma_h\,t\,\Delta x$", color=RED, ha="right", fontsize=12)
a.text(1.12, -0.36, r"$\sigma_h\,t\,\Delta x$", color=RED, ha="left", fontsize=12)
a.annotate("", (r, -0.12), (0, -0.12), arrowprops=dict(arrowstyle="<->", color=INK, lw=1, shrinkA=0, shrinkB=0))
a.text(0.5, -0.28, "$r$", ha="center", fontsize=12)
a.set_title("lengthwise cut: hoop stress", fontsize=11)
a.set_xlim(-1.75, 1.75); a.set_ylim(-0.75, 1.3); bare(a)

# Right: closed end, cut across the axis (side view)
ph = np.linspace(-np.pi/2, np.pi/2, 40)
L = 1.1
xo = np.r_[0, L + (r + t)*np.cos(ph), 0]
yo = np.r_[-(r + t), (r + t)*np.sin(ph), r + t]
xi = np.r_[0, L + r*np.cos(ph), 0]
yi = np.r_[-r, r*np.sin(ph), r]
b.fill(np.r_[xo, xi[::-1]], np.r_[yo, yi[::-1]], fc="#d9d2c6", ec=INK, lw=1.4)
b.plot([0, 0], [-r, r], color=INK, lw=0.9, ls=":")
for y in np.linspace(-0.8, 0.8, 7):
    arrow(b, (0.02, y), (0.4, 0), BLUE, lw=1.5)
for y in (r + t/2, -r - t/2):
    arrow(b, (0, y), (-0.5, 0), RED, lw=2.6)
b.text(0.52, 0, r"$p\,\pi r^2$", color=BLUE, va="center", fontsize=12)
b.text(-0.25, 0.8, r"$\sigma_\ell$", color=RED, ha="center", fontsize=13)
b.text(-0.25, -0.88, r"$\sigma_\ell$", color=RED, ha="center", fontsize=13)
b.set_title("crosswise cut: longitudinal stress", fontsize=11)
b.set_xlim(-0.75, 2.4); b.set_ylim(-1.3, 1.3); bare(b)
fig.tight_layout()
save(fig)
