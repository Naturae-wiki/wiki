"""Flux density against magnetomotive force for a saturating core, with and without a gap."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, OCHRE, arrow, bare, save

MU0 = 4e-7*np.pi
LC, JS, MUR, NEXP = 0.40, 1.8, 4000, 4   # path (m), saturation polarisation (T), initial mu_r, knee sharpness
H0 = JS/(MU0*(MUR - 1))


def b_of_h(h):
    x = h/H0
    return MU0*h + JS*x/(1 + x**NEXP)**(1/NEXP)


if __name__ == "__main__":
    h = np.concatenate([np.linspace(0, 1500, 70), np.linspace(1550, 8000, 25)])
    b = b_of_h(h)
    fig, ax = plt.subplots(figsize=(6.6, 4))
    for gap, col, ls in ((0, INK, "-"), (0.5e-3, OCHRE, "--"), (1e-3, BLUE, "-.")):
        ni = h*LC + b*gap/MU0
        k = ni <= 2000
        ax.plot(ni[k], b[k], color=col, ls=ls, lw=2)
    ax.text(330, 1.86, "no gap", color=INK); ax.text(610, 1.12, "0.5 mm", color=OCHRE)
    ax.text(1080, 1.13, "1.0 mm", color=BLUE)
    b0 = 1000/(LC/(MU0*MUR) + 1e-3/MU0)
    ax.plot(1000, b0, "o", color=RED, ms=6)
    ax.annotate("worked example", (1000, b0), (1080, 0.8), color=RED, arrowprops=dict(arrowstyle="-", color=RED))
    ax.set(xlabel=r"magnetomotive force $NI$ (A)", ylabel=r"flux density $B$ (T)", xlim=(0, 2000), ylim=(0, 2.05))
    save(fig)
