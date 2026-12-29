import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, arrow, bare, save

fig, (a, b) = plt.subplots(1, 2, figsize=(9.6, 4.6), width_ratios=[1, 2.1])
# Left: catenary and parabola with the same span and a sag equal to the span
lo, hi = 0.05, 5.0
for _ in range(100):
    c = (lo + hi) / 2
    lo, hi = (c, hi) if c * (np.cosh(0.5 / c) - 1) > 1 else (lo, c)
x = np.linspace(-0.5, 0.5, 41)
a.plot(x, c * (np.cosh(x / c) - 1), color=RED)
a.plot(x, 4 * x**2, "--", color=BLUE)
a.plot([-0.5, 0.5], [1, 1], "o", color=INK)
a.text(0, 0.62, "parabola:\nload even\nalong the span", color=BLUE, ha="center", va="center", fontsize=10)
a.text(-0.42, 0.07, "catenary:\nload even\nalong the\nchain", color=RED, ha="right", va="center", fontsize=10)
arrow(a, (-0.42, 0.13), (0.11, 0.06), color=RED, lw=1)
a.set_xlim(-0.85, 0.6)
bare(a)
# Right: three-hinged arch, span 40 m, rise 8 m, w = 20 kN/m plus P = 200 kN at x = 10 m
X = np.linspace(0, 40, 41)
arch = 8 * X * (40 - X) / 400
M0 = 400 * X - 10 * X**2 + np.where(X < 10, 150 * X, 50 * (40 - X))
line = M0 / 625
b.plot(X, arch, color=INK, lw=5, alpha=0.45, solid_capstyle="butt")
b.plot(X, line, "--", color=RED)
for h in ((0, 0), (20, 8), (40, 0)):
    b.plot(*h, "o", ms=8, mfc="white", mec=INK, mew=1.5)
b.plot([0, 40, 40, 0, 0], [11, 11, 12, 12, 11], color=BLUE, lw=1)
for q in range(2, 40, 4):
    arrow(b, (q, 12), (0, -1), color=BLUE, lw=1)
b.text(40, 12.4, "20 kN/m", color=BLUE, ha="right")
arrow(b, (10, 15), (0, -5.8), color=BLUE)
b.text(10.6, 14, "200 kN", color=BLUE)
arrow(b, (-6, 0), (5.2, 0))
arrow(b, (46, 0), (-5.2, 0))
b.text(-3.4, 0.7, "H", ha="center")
b.text(43.4, 0.7, "H", ha="center")
arrow(b, (0, -6), (0, 5.2))
arrow(b, (40, -6), (0, 5.2))
b.text(1, -4.5, "550 kN")
b.text(39, -4.5, "450 kN", ha="right")
b.text(20, 3.8, "line of thrust (dashed)", color=RED, ha="center")
b.text(20, 1.6, "arch axis (thick)", ha="center")
b.set(xlim=(-6.5, 46.5), ylim=(-6.5, 15.5))
bare(b)
fig.tight_layout(w_pad=1)
save(fig)
