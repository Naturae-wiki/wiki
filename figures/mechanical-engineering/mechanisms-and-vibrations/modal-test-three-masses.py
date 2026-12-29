"""Three masses between four springs: frequency responses to a force on mass 1, and mode shapes read from their imaginary parts."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

m, k, z = 2.0, 2e5, 0.01
n = np.arange(1, 4)
wr = 2*np.sqrt(k/m)*np.sin(n*np.pi/8)
phi = np.array([[np.sin(a*b*np.pi/4) for b in n] for a in n])
phi /= np.sqrt(m*(phi**2).sum(axis=0))


def H(a, w):
    return sum(phi[a, i]*phi[0, i]/(wr[i]**2 - w**2 + 2j*z*wr[i]*w) for i in range(3))


fig, (ax, bx) = plt.subplots(1, 2, figsize=(9.4, 4.3), width_ratios=[1.6, 1])
fr = wr/2/np.pi
f = np.unique(np.r_[np.linspace(15, 115, 90), *[np.linspace(c - 4, c + 4, 31) for c in fr], fr])
for a, col, ls in ((0, BLUE, "-"), (1, RED, "--")):
    ax.semilogy(f, 1e6*abs(H(a, 2*np.pi*f)), color=col, ls=ls, lw=1.8, label=f"$|H_{{{a+1}1}}|$")
for i, c in enumerate(fr):
    ax.axvline(c, color=INK, lw=0.7, ls=":")
    ax.text(c, 260, f"{c:.1f}", ha="center", fontsize=10)
ax.set_xlim(15, 115)
ax.set_ylim(0.1, 200)
ax.set_yticks([0.1, 1, 10, 100], ["0.1", "1", "10", "100"])
ax.minorticks_off()
ax.set_xticks([20, 40, 60, 80, 100])
ax.set_xlabel("frequency (Hz)")
ax.set_ylabel(r"receptance ($\mathrm{\mu m/N}$)")
ax.legend(loc="lower left")
for i in range(3):
    im = np.array([H(a, wr[i]).imag for a in range(3)])
    y = 6 - 3*i
    s = im/im[0]
    bx.plot([0, 4], [y, y], color=INK, lw=0.8, ls=":")
    bx.plot([0, 1, 2, 3, 4], y + 0.75*np.r_[0, s, 0], "-", color=BLUE, lw=1.4)
    bx.plot([1, 2, 3], y + 0.75*s, "o", color=RED, ms=7)
    bx.text(4.15, y, f"mode {i+1}", va="center", fontsize=11)
bx.set_xlim(-0.1, 5.4)
bx.set_ylim(-1.6, 7.5)
for a in n:
    bx.text(a, -1.75, str(a), ha="center", fontsize=11)
bx.text(2, -2.3, "mass number", ha="center", fontsize=11)
bx.axis("off")
save(fig)
