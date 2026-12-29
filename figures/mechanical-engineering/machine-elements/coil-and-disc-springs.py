"""Cut coil spring with its internal torque, and disc-spring characteristics."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, (a, b) = plt.subplots(1, 2, figsize=(9, 4.4), gridspec_kw=dict(width_ratios=[1, 1.35]))
bare(a)
D, d, p = 32, 4, 8.5
n = 4
for i in range(n):                     # wire sections: left at i*p, right half a pitch lower
    for x, y in ((-D / 2, -i * p), (D / 2, -(i + 0.5) * p)):
        a.add_patch(plt.Circle((x, y), d / 2, fc="#cfc8bf", ec=INK, lw=1.2))
    for o in (-d / 2, d / 2):          # wire behind the cutting plane
        a.plot([-D / 2 + 1.0, D / 2 - 1.0], [-i * p + o, -(i + 0.5) * p + o], color=INK, lw=0.8, alpha=0.55)
yb = -(n - 0.5) * p
a.plot([0, 0], [-37, 9], color=INK, ls="-.", lw=0.8)
arrow(a, (0, 14), (0, -9), BLUE, lw=2.5)
a.text(1.5, 9.5, "$F$", color=BLUE)
a.annotate("", xy=(-D / 2, -39), xytext=(D / 2, -39), arrowprops=dict(arrowstyle="<->", color=INK, lw=1))
a.text(0, -43.5, "$D$", ha="center")
a.annotate("", xy=(0, 4.5), xytext=(-D / 2, 4.5), arrowprops=dict(arrowstyle="<->", color=INK, lw=1))
a.text(-1.5, 6.5, "lever arm $D/2$", ha="right", fontsize=9)
a.text(-D / 2 - 3.5, 0, "$d$", ha="right", va="center")
a.text(D / 2 + 4, -(0.5) * p, "$T = FD/2$", va="center", color=RED)
a.set_xlim(-24, 38); a.set_ylim(-46, 16)

x = np.linspace(0, 1, 26)
for r, ls, col, lab, yy in ((0.4, "-", INK, "0.4", 0.36), (0.7, "--", BLUE, "0.7", 0), (np.sqrt(2), "-.", RED, "1.41", 0), (2, ":", GREEN, "2", 0)):
    y = x * r * ((r - x * r) * (r - x * r / 2) + 1)
    b.plot(x, y, color=col, ls=ls)
    b.text(1.02, r + (0.07 if r > 1.9 else 0), "$h/t = $" + lab, color=col, va="center")
b.set_xlim(0, 1.32); b.set_xticks([0, 0.5, 1]); b.set_yticks([0, 1, 2, 3])
b.set_ylim(0, 3.1)
b.set_xlabel("deflection / free cone height, $s/h$"); b.set_ylabel("force / $F_1$")
fig.tight_layout()
save(fig)
