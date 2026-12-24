"""A decaying pulse and its samples; two discrete cosines, one periodic and one not."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, arrow, bare, save

def stems(a, x, y, color):
    """All stems as one broken line, to keep the SVG small."""
    a.plot(np.c_[x, x, x * np.nan].ravel(), np.c_[0 * y, y, y * np.nan].ravel(), color=color, lw=1)


fig, ax = plt.subplots(3, 1, figsize=(6.4, 7.2))
a = ax[0]
t = np.linspace(0, 7, 36)
a.plot([-1, 0, 0], [0, 0, 5], color=INK, lw=1.4)
a.plot(t, 5 * np.exp(-t / 2), color=INK, lw=1.4, label="$v(t)$")
n = np.arange(-2, 15)
v = np.where(n >= 0, 5 * np.exp(-n * 0.25), 0)
stems(a, n * 0.5, v, RED)
a.plot(n * 0.5, v, "o", color=RED, ms=4, label="$v[n]=v(nT_s)$")
a.set_xlabel("time (ms)"); a.set_ylabel("voltage (V)"); a.legend(frameon=False)

n = np.arange(0, 18); s = np.linspace(0, 17, 70)
for a, W, name in ((ax[1], 2 * np.pi / 8, r"$\cos(2\pi n/8)$: periodic"),
                   (ax[2], 1.0, r"$\cos(n)$: not periodic")):
    a.plot(s, np.cos(W * s), color=INK, lw=0.7, ls="--")
    stems(a, n * 1.0, np.cos(W * n), BLUE)
    a.plot(n, np.cos(W * n), "s", color=BLUE, ms=4)
    a.axhline(0, color=INK, lw=0.6)
    a.set_title(name, fontsize=11); a.set_ylabel("$x[n]$"); a.set_ylim(-1.25, 1.25); a.set_yticks([-1, 0, 1])
    a.set_xticks(range(0, 18, 4))
ax[1].tick_params(labelbottom=False)
ax[2].set_xlabel("sample index $n$")
fig.tight_layout()
save(fig)
