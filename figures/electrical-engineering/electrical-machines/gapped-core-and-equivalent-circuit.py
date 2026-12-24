"""Gapped core with its coil, and the equivalent series circuit of reluctances."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, OCHRE, arrow, bare, save

fig, (a, c) = plt.subplots(1, 2, figsize=(9, 3.9), gridspec_kw=dict(width_ratios=[1.25, 1]))
# Core to scale in mm: square section 20 x 20, mean path 100 x 100; gap drawn 5 times too long.
g = 5
a.add_patch(plt.Polygon([(0, 0), (120, 0), (120, 60 - g/2), (100, 60 - g/2), (100, 20), (20, 20), (20, 100),
                         (100, 100), (100, 60 + g/2), (120, 60 + g/2), (120, 120), (0, 120)],
                        fc="#ddd6cc", ec=INK, lw=1.5))
a.plot([110, 110, 10, 10, 110, 110], [60 - g/2, 10, 10, 110, 110, 60 + g/2], color=BLUE, lw=1.4, ls="--")
arrow(a, (50, 110), (18, 0), color=BLUE)
arrow(a, (68, 10), (-18, 0), color=BLUE)
for y in np.arange(38, 84, 8):
    a.plot([-3, 23], [y - 2, y + 2], color=RED, lw=3, solid_capstyle="round")
a.plot([-28, -3], [36, 36], color=RED, lw=1.6)
a.plot([-28, -3], [76, 76], color=RED, lw=1.6)
arrow(a, (-28, 36), (17, 0), color=RED, lw=1.6)
a.text(-22, 42, "$I$", color=RED, ha="center")
a.text(30, 56, "$N$ turns", color=RED)
a.text(60, 87, r"flux $\Phi$", color=BLUE, ha="center")
a.text(60, 26, r"iron path $\ell_c$", ha="center")
a.annotate("gap $g$", (120, 60), (130, 60), va="center", arrowprops=dict(arrowstyle="-", color=INK))
a.set_xlim(-32, 160); a.set_ylim(-4, 124); bare(a)
# circuit
w = dict(color=INK, lw=1.6)
c.plot([0, 0], [0, 3.2], **w); c.plot([0, 0], [4.8, 8], **w); c.plot([0, 2.8], [8, 8], **w)
c.plot([5.2, 8, 8], [8, 8, 5.2], **w); c.plot([8, 8, 0], [2.8, 0, 0], **w)
c.add_patch(plt.Circle((0, 4), 0.8, fc="none", ec=RED, lw=1.8))
c.text(0, 4.33, "+", ha="center", va="center", color=RED); c.text(0, 3.62, "\u2212", ha="center", va="center", color=RED)
c.add_patch(plt.Rectangle((2.8, 7.5), 2.4, 1, fc="#ddd6cc", ec=INK, lw=1.5))
c.add_patch(plt.Rectangle((7.5, 2.8), 1, 2.4, fc="white", ec=INK, lw=1.5))
c.text(1.1, 4, "$NI$", va="center", color=RED)
c.text(4, 6.6, r"$\mathcal{R}_c$ (iron)", ha="center"); c.text(7.2, 4, r"$\mathcal{R}_g$ (gap)", ha="right", va="center")
arrow(c, (0.8, 8), (1.2, 0), color=BLUE); c.text(1.4, 8.5, r"$\Phi$", color=BLUE, ha="center")
c.set_xlim(-1.2, 9); c.set_ylim(-1, 9.5); bare(c)
save(fig)
