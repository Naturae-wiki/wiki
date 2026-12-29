import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

x = np.linspace(0, 1, 120)
fig, ax = plt.subplots(figsize=(6, 3.8))
for n, c in ((1, BLUE), (2, OCHRE), (3, RED)):
    # shifted Legendre polynomials equal to 1 at x = 0, with squared norm 1/(2k+1)
    w = np.polynomial.legendre.legval(1 - 2 * x, [2 * k + 1 for k in range(n + 1)])
    ax.plot(x, w, color=c, label=f"degree at most {n}")
    ax.plot(0, w[0], "o", color=c, clip_on=False)
ax.axhline(0, color=INK, lw=0.8)
ax.set_xlabel("$x$")
ax.set_ylabel("$w(x)$")
ax.legend()
save(fig)
