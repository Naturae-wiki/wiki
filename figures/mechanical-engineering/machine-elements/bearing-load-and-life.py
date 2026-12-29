"""Load sharing among the balls of a bearing, and Weibull survival curves."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, (a, b) = plt.subplots(1, 2, figsize=(9, 4.2), gridspec_kw=dict(width_ratios=[1, 1.15]))
bare(a)
rb, Ri, Ro = 0.24, 0.76, 1.24          # ball radius and raceway radii
for r in (0.52, Ri, Ro, 1.48):
    a.add_patch(plt.Circle((0, 0), r, fill=False, ec=INK, lw=1.3))
psi = 2 * np.pi * np.arange(8) / 8     # angle from the load line (downwards)
load = np.maximum(np.cos(psi), 0) ** 1.5
load[load < 1e-6] = 0
for p, q in zip(psi, load):
    u = np.array([np.sin(p), -np.cos(p)])
    a.add_patch(plt.Circle(u, rb, fc="#d9b3aa" if q else "white", ec=INK, lw=1.2))
    if q:
        arrow(a, u * (1.55 + 0.75 * q), -u * 0.75 * q, RED)
arrow(a, (0, 0.38), (0, -0.76), BLUE, lw=2.5)
a.text(0.09, 0.0, "$F_r$", color=BLUE, fontsize=12)
a.text(0.1, -2.1, "$F_0 = 0.54\\,F_r$", color=RED)
a.text(1.45, -1.62, "$0.32\\,F_r$", color=RED)
a.text(0, 1.62, "no load", ha="center")
a.set_xlim(-1.9, 2.3); a.set_ylim(-2.4, 1.85)

be = 10 / 9
x = np.linspace(0, 12, 40)
k = np.log(1 / 0.9)
b.plot(x, 100 * np.exp(-k * x**be), color=INK, label="one bearing")
b.plot(x, 100 * np.exp(-2 * k * x**be), color=BLUE, ls="--", label="a pair")
med = (np.log(2) / k) ** (1 / be)
b.plot([1, med], [90, 50], "o", color=RED, ms=6)
b.text(1.3, 91, "$L_{10}$: 90%", color=RED)
b.text(med + 0.3, 51, "50%: $5.4\\,L_{10}$", color=RED)
b.set_xlabel("life / $L_{10}$"); b.set_ylabel("survivors (%)")
b.set_xticks([0, 4, 8, 12]); b.set_yticks([0, 50, 90, 100])
b.set_xlim(0, 12); b.set_ylim(0, 102); b.legend(loc="upper right", bbox_to_anchor=(1, 0.86))
fig.tight_layout()
save(fig)
