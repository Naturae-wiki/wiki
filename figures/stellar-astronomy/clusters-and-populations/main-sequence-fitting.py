"""Main-sequence fitting: an illustrative calibrated main sequence (absolute magnitude against
intrinsic colour) and the same sequence as a reddened, distant cluster would show it, shifted by
E(B-V) = 0.18 to the right and by A_V + mu = 0.56 + 5.56 mag downwards (mu the true distance modulus), as in the worked
example. The arrows show the reddening vector (slope R_V = 3.1) and the distance shift.
Used by stellar-astronomy/clusters-and-populations/main-sequence-fitting.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

plt.rcParams["svg.fonttype"] = "none"
c = np.linspace(0.0, 1.4, 29)
M = 5.0 + 5.5 * (c - 0.70) + 1.2 * (c - 0.70) ** 3     # illustrative sequence, not a calibration
E, RV, mu = 0.18, 3.1, 5.56
fig, ax = plt.subplots(figsize=(6.4, 5.4))
ax.plot(c, M, color=BLUE, lw=2.2)
ax.plot(c + E, M + RV * E + mu, color=RED, lw=2.2, ls="--")
ax.text(0.55, 1.6, "calibrated main sequence\n(absolute magnitude M_V)", color=BLUE, fontsize=12)
ax.text(0.05, 12.3, "observed cluster\n(apparent V)", color=RED, fontsize=12)
ax.annotate("", xy=(0.70 + E, 5.0 + RV * E), xytext=(0.70, 5.0),
            arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.6))
ax.text(0.74, 4.55, "reddening", fontsize=12, ha="left")
ax.annotate("", xy=(0.70 + E, 5.0 + RV * E + mu), xytext=(0.70 + E, 5.0 + RV * E),
            arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.6))
ax.text(0.92, 9.9, "true modulus 5.56", fontsize=12, ha="left")
ax.set_xlabel("colour B - V (mag)")
ax.set_ylabel("magnitude (mag)")
ax.set_xlim(0, 1.6)
ax.set_ylim(15, 0)
ax.set_xticks([0, 0.4, 0.8, 1.2, 1.6])
ax.set_yticks([0, 5, 10, 15])
fig.tight_layout()
save(fig)
