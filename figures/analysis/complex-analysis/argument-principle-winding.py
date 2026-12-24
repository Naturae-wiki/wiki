import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

# Image curves of |z| = 1 and |z| = 2 under p(z) = z^4 - 6z + 3.
t = np.linspace(0, 2 * np.pi, 181)
fig, axes = plt.subplots(1, 2, figsize=(7.4, 3.9))
for ax, R, c in zip(axes, (1, 2), (BLUE, RED)):
    z = R * np.exp(1j * t)
    w = z**4 - 6 * z + 3
    ax.plot(w.real, w.imag, color=c, lw=1.6)
    for k in (25, 115):
        d = w[k + 1] - w[k]
        ax.annotate("", xy=(w[k + 1].real, w[k + 1].imag), xytext=(w[k].real, w[k].imag),
                    arrowprops=dict(arrowstyle="-|>", color=c, lw=1.6))
    ax.plot(0, 0, "o", color=INK, ms=6)
    ax.set_aspect("equal")
    ax.set_xlabel(r"Re $p$")
    ax.set_title(f"$|z|={R}$", fontsize=11)
axes[0].set_ylabel(r"Im $p$")
fig.tight_layout()
save(fig)
