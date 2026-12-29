import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, (ax, bx) = plt.subplots(1, 2, figsize=(7.8, 3.7))

def root(l, lo, hi):  # solve t/cosh t = l by bisection
    f = lambda t: t / np.cosh(t) - l
    s = np.sign(f(lo))
    for _ in range(80):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if np.sign(f(m)) == s else (lo, m)
    return (lo + hi) / 2

T = 1.1996786402577  # maximum of t/cosh t
z = np.linspace(-0.5, 0.5, 90)
for lo, hi, col in ((1e-9, T, RED), (T, 20, BLUE)):
    a = 0.5 / root(0.5, lo, hi)
    for s in (1, -1):
        ax.plot(z, s * a * np.cosh(z / a), color=col)
for x in (-0.5, 0.5):
    ax.plot([x, x], [-1, 1], "o", color=INK, ms=5)
    ax.plot([x, x], [-1, 1], color=INK, lw=0.8, ls=":")
ax.axhline(0, color=INK, lw=0.7, ls="-.")
ax.text(0, 0.9, "wide", color=RED, ha="center")
ax.text(0, 0.36, "narrow", color=BLUE, ha="center")
ax.set_xlim(-0.75, 0.75)
bare(ax)

def branch(t):  # ring distance and area, ring radius 1, a = 1/cosh t
    return 2 * t / np.cosh(t), np.pi * (np.sinh(2 * t) + 2 * t) / np.cosh(t) ** 2
bx.plot(*branch(np.linspace(0, T, 90)), color=RED)
bx.plot(*branch(np.linspace(T, 6, 90)), color=BLUE)
bx.axhline(2 * np.pi, color=INK, ls="--", lw=1.2)
bx.text(0.55, 2.2, "wide", color=RED)
bx.text(0.45, 6.85, "narrow", color=BLUE, ha="right")
bx.text(0.03, 5.75, "two discs", color=INK)
bx.set_xlim(0, 1.45)
bx.set_ylim(0, 8.2)
bx.set_xlabel("distance between the rings")
bx.set_ylabel("area")
save(fig)
