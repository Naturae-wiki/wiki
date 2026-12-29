"""Balancing a detachment fold: restored and deformed state, drawn to scale."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

A, lam = 1000.0, 4000.0
half = 3500.0
xf = np.linspace(-lam / 2, lam / 2, 401)
zf = A * (1 + np.cos(2 * np.pi * xf / lam)) / 2
S = np.hypot(np.diff(xf), np.diff(zf)).sum() - lam       # shortening from line length
D = A * lam / 2 / S                                      # height of the marker above the detachment
xc = np.linspace(-lam / 2, lam / 2, 41)
zc = D + A * (1 + np.cos(2 * np.pi * xc / lam)) / 2
fig, (a, b) = plt.subplots(2, 1, figsize=(8.4, 7.2))
a.fill([-half, half + S, half + S, -half], [0, 0, D, D], fc="#ecd9a6", ec="none")
a.plot([-half, half + S], [D, D], color=BLUE, lw=2.6)
a.fill([half, half + S, half + S, half], [0, 0, D, D], fc="none", ec=RED, hatch="//", lw=1.6)
a.text(half - 120, D / 2, f"area S × h", color=RED, ha="right", va="center", weight="bold")
a.annotate("", xy=(half + S, D + 330), xytext=(half, D + 330), arrowprops=dict(arrowstyle="<|-|>", color=RED, lw=1.8, shrinkA=0, shrinkB=0))
a.text(half + S / 2, D + 480, f"S = {S:.0f} m", color=RED, ha="center")
a.set_title("Before folding (restored section)")
X = np.r_[-half, xc, half]; Z = np.r_[D, zc, D]
b.fill_between(X, 0, Z, fc="#ecd9a6", lw=0)
b.fill_between(xc, D, zc, fc="none", ec=RED, hatch="//", lw=0)
b.plot([-lam / 2, lam / 2], [D, D], color=RED, lw=1.4, ls="--")
b.plot(X, Z, color=BLUE, lw=2.6)
b.text(0, D - 380, "uplifted area = S × h", color=RED, ha="center", weight="bold")
b.annotate("", xy=(-3000, D), xytext=(-3000, 0), arrowprops=dict(arrowstyle="<|-|>", color=INK, lw=1.4, shrinkA=0, shrinkB=0))
b.text(-2880, D / 2, f"h = {D / 1000:.1f} km", va="center")
b.set_title("After folding")
for ax in (a, b):
    ax.axvline(-half, color=INK, lw=2)
    ax.plot([-half, half + S], [0, 0], color=INK, lw=3)
    ax.set_xlim(-half - 100, half + S + 350); ax.set_ylim(-520, D + A + 150); bare(ax)
    ax.text(0, -430, "detachment", ha="center")
    ax.text(-half + 80, D + 150, "pin line")
b.plot([half + S - 1000, half + S], [D + 700] * 2, color=INK, lw=3)
b.text(half + S - 500, D + 800, "1 km", ha="center")
fig.tight_layout()
save(fig)
