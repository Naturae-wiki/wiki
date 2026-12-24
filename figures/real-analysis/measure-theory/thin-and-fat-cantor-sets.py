import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

def stages(base, m):
    """Intervals left after 0..m stages, removing middles of length base**-n."""
    out = [[(0.0, 1.0)]]
    for n in range(1, m + 1):
        r = base ** (-n)
        new = []
        for p, q in out[-1]:
            c = (p + q) / 2
            new += [(p, c - r / 2), (c + r / 2, q)]
        out.append(new)
    return out


fig, axes = plt.subplots(1, 2, figsize=(8.4, 3.2))
for ax, base, c, lab in zip(axes, (3.0, 4.0), (RED, BLUE), ("$r_n = 3^{-n}$", "$r_n = 4^{-n}$")):
    for k, iv in enumerate(stages(base, 5)):
        ax.broken_barh([(p, q - p) for p, q in iv], (-k - 0.3, 0.6), color=c, lw=0)
        ax.text(1.04, -k, f"{sum(q - p for p, q in iv):.3f}", va="center", color=INK)
        ax.text(-0.04, -k, f"{k}", va="center", ha="right", color=INK)
    ax.text(0.5, 0.65, lab, ha="center", color=c)
    ax.set_xlim(-0.12, 1.24)
    ax.set_ylim(-5.5, 1.1)
    ax.axis("off")
fig.tight_layout()
save(fig)
