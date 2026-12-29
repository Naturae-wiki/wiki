"""Left: slab element of a disc under flat dies. Right: friction hill for three heights."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, (ax, bx) = plt.subplots(1, 2, figsize=(9.8, 4.2), gridspec_kw=dict(width_ratios=[1.05, 1], wspace=0.22))
# disc 40 mm wide, 10 mm high, drawn in mm
ax.fill([-20, 20, 20, -20], [-5, -5, 5, 5], color=OCHRE, alpha=0.3, ec=INK, lw=1.3)
for s in (1, -1):
    ax.fill([-24, 24, 24, -24], [5*s, 5*s, 11*s, 11*s], color="0.8", ec=INK, lw=1)
    ax.text(0, 8*s, "die", ha="center", va="center", fontsize=12)
ax.fill([9, 12, 12, 9], [-5, -5, 5, 5], color=BLUE, alpha=0.5, ec=INK, lw=1.3)
for s in (1, -1):
    arrow(ax, (14, 4.2*s), (-6, 0), color=RED)
ax.text(14.4, 3.2, r"$\mu p$", color=RED, fontsize=13)
arrow(ax, (9, 0), (-4.5, 0), color=BLUE)
arrow(ax, (12, 0), (4.5, 0), color=BLUE)
ax.text(3.8, 0, r"$\sigma_r$", ha="right", va="center", color=BLUE, fontsize=13)
ax.plot([0, 0], [-15, 5], color=INK, lw=0.8, ls="-.")
arrow(ax, (0, -14), (9, 0), lw=1.2)
ax.plot([9, 9], [-15, -5], color=INK, lw=0.7)
ax.text(4.5, -13.3, "$r$", ha="center", fontsize=13)
arrow(ax, (0, -17.5), (20, 0), lw=1.2)
ax.plot([20, 20], [-18.5, -5], color=INK, lw=0.7)
ax.text(14.5, -16.8, "$R$", ha="center", fontsize=13)
ax.annotate("", xy=(-22, -5), xytext=(-22, 5), arrowprops=dict(arrowstyle="<->", color=INK, lw=1.2))
ax.text(-22.6, 0, "$h$", ha="right", va="center", fontsize=13)
arrow(ax, (0, 17), (0, -5.5), lw=2.5)
ax.text(1.2, 14, "$F$", fontsize=13)
bare(ax)
r = np.linspace(-20, 20, 41)
for h, c, ls, lab, x in ((4, RED, "-", "$h=4$ mm", 5), (10, BLUE, "--", "10 mm", 5), (40, INK, ":", "40 mm", 5)):
    p = np.exp(2*0.10*(20 - abs(r))/h)
    bx.plot(r, p, color=c, ls=ls)
    bx.text(x + (0 if h > 4 else 1.5), np.exp(0.2*(20 - x)/h) + (0.06 if h < 40 else -0.17), lab, color=c, fontsize=11)
bx.set_xlabel("position across the disc (mm)")
bx.set_ylabel(r"$p\,/\,\sigma_f$")
bx.set_ylim(0, 3)
bx.set_xlim(-20, 20)
save(fig)
