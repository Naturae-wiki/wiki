"""Love numbers k2 and h2 of a homogeneous, incompressible elastic sphere against its
effective rigidity 19 mu / (2 rho g R) (Kelvin's model), from the fluid limit k2 = 3/2,
h2 = 5/2 to a rigid body; the page's Earth-like example is marked.
Used by planetary-science/magnetospheres-and-tides/tidal-deformation-and-love-numbers."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

mt = np.logspace(-2, 2, 25)            # effective rigidity
k2 = 1.5 / (1 + mt)
h2 = 2.5 / (1 + mt)
ex = 2.76                              # Earth-like example on the page

fig, ax = plt.subplots(figsize=(6.4, 3.8))
ax.semilogx(mt, h2, color=BLUE, lw=2)
ax.semilogx(mt, k2, color=RED, lw=2, ls="--")
ax.plot([ex, ex], [1.5 / (1 + ex), 2.5 / (1 + ex)], "o", color=INK, ms=6)
ax.text(0.013, 2.62, "h₂ (surface displacement)", color=BLUE, fontsize=12, ha="left")
ax.text(0.013, 1.65, "k₂ (extra potential)", color=RED, fontsize=12, ha="left")
ax.text(ex * 1.25, 0.72, "Earth-like example", color=INK, fontsize=12, ha="left")
ax.text(0.013, 0.12, "fluid", fontsize=12, ha="left", color=INK)
ax.text(80, 0.12, "rigid", fontsize=12, ha="right", color=INK)
ax.set_xlim(0.01, 100)
ax.set_ylim(0, 2.8)
ax.minorticks_off()
ax.set_xticks([0.01, 0.1, 1, 10, 100])
ax.set_xticklabels(["0.01", "0.1", "1", "10", "100"])
ax.set_yticks([0, 0.5, 1, 1.5, 2, 2.5])
ax.set_xlabel("effective rigidity 19μ/(2ρgR)")
ax.set_ylabel("Love number")
fig.tight_layout()
save(fig)
