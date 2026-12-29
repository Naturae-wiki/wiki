import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

def zeta(s, N=60):
    """Euler-Maclaurin summation, accurate far beyond the drawing for |Im s| < 45."""
    n = np.arange(1, N)
    z = (n**(-s)).sum() + N**(1 - s)/(s - 1) + N**(-s)/2
    term = s*N**(-s - 1)
    for k, c in enumerate((1/12, -1/720, 1/30240, -1/1209600)):
        z += c*term
        term *= (s + 2*k + 1)*(s + 2*k + 2)/N**2
    return z

Z = [14.134725, 21.022040, 25.010858, 30.424876, 32.935062, 37.586178]
assert all(abs(zeta(.5 + 1j*t)) < 1e-4 for t in Z)
t = np.sort(np.r_[np.linspace(0, 40, 190), Z])
fig, ax = plt.subplots(figsize=(6.4, 3.4))
ax.plot(t, [abs(zeta(.5 + 1j*x)) for x in t], color=BLUE, lw=1.6)
ax.plot(Z, [0]*len(Z), "o", color=RED, ms=6, clip_on=False, zorder=5)
for x in Z[:3]:
    ax.annotate(f"{x:.2f}", (x, 0), (0, -10), textcoords="offset points", ha="center", va="top", color=RED, fontsize=9)
ax.set_xlim(0, 40); ax.set_ylim(0, 3.2)
ax.set_xticks([0, 5, 10, 30, 35, 40])
ax.set_xlabel(r"$t$"); ax.set_ylabel(r"$|\zeta(1/2+it)|$")
save(fig)
