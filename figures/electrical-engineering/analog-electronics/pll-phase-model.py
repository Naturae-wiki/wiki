import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, save

# Phase-domain model of a phase-locked loop with a feedback divider.
fig, a = plt.subplots(figsize=(9, 2.5))


def ar(p, q):
    a.annotate("", xy=q, xytext=p, arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.4, shrinkA=0, shrinkB=0))


def box(x, y, s, w=2.3):
    a.add_patch(plt.Rectangle((x - w / 2, y - .5), w, 1, fill=False, ec=INK, lw=1.5))
    a.text(x, y, s, ha="center", va="center", fontsize=10.5)


box(3, 2, "phase detector\n$K_d$"); box(6.6, 2, "loop filter\n$F(s)$"); box(10.2, 2, "VCO\n$K_o/s$"); box(6.6, .2, "divider\n$1/N$")
ar((.6, 2), (1.85, 2)); ar((4.15, 2), (5.45, 2)); ar((7.75, 2), (9.05, 2)); ar((11.35, 2), (13.4, 2))
a.plot([12.2, 12.2], [2, .2], color=INK, lw=1.4); ar((12.2, .2), (7.75, .2))
a.plot([5.45, 3], [.2, .2], color=INK, lw=1.4); ar((3, .2), (3, 1.5)); a.plot(12.2, 2, "o", color=INK, ms=4)
for x, y, s in ((.9, 2.25, r"$\theta_r$"), (4.8, 2.25, "$v_d$"), (8.4, 2.25, "$v_c$"), (12.9, 2.25, r"$\theta_o$"), (4.2, .42, r"$\theta_f=\theta_o/N$")):
    a.text(x, y, s, ha="center", fontsize=11.5)
a.text(1.65, 2.12, "+", ha="center", fontsize=11); a.text(3.2, 1.2, "−", fontsize=12)
a.set(xlim=(.3, 13.7), ylim=(-.5, 2.8)); a.set_aspect("equal"); a.axis("off")
fig.tight_layout(); save(fig)
