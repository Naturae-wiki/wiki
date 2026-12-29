"""Prestressed beam: tendon profile with balancing load, and stress superposition at midspan."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, OCHRE, arrow, bare, save

P, e, A, S, L = 1194.0, 0.15, 0.18, 0.018, 12.0
fig, (ax, bx) = plt.subplots(2, 1, figsize=(6.6, 5.6), height_ratios=[1, 1.5])
ax.axis("off")
ax.set_xlim(-1.7, 13.7)
ax.set_ylim(-0.95, 0.75)
ax.plot([0, L, L, 0, 0], [-.3, -.3, .3, .3, -.3], color=INK, lw=1.3)
ax.plot([0, L], [0, 0], color=INK, lw=0.8, ls="-.")
X = np.linspace(0, L, 31)
Y = lambda x: -4 * e * x * (L - x) / L**2
ax.plot(X, Y(X), color=BLUE, lw=2.4)
for q in np.arange(1, 12, 2.0):
    arrow(ax, (q, Y(q) - 0.38 + 0.0), (0, 0.36), RED, lw=1.2)
arrow(ax, (-1.4, 0), (1.4, 0), INK)
arrow(ax, (L + 1.4, 0), (-1.4, 0), INK)
ax.text(-0.9, 0.09, "$P$", ha="center")
ax.text(L + 0.9, 0.09, "$P$", ha="center")
ax.annotate("", (5.5, 0), (5.5, -e), arrowprops=dict(arrowstyle="-", color=INK, lw=1.2))
ax.text(5.5, 0.05, "$e$", ha="center")
ax.text(L / 2, -0.62, "upward push of the tendon", ha="center", va="top", fontsize=10)
for s in (0, L):
    ax.plot([s], [-0.38], "^", color=INK, ms=9)

bx.axis("off")
n, m, q = -P / A / 1e3, P * e / S / 1e3, 297 / S / 1e3
cases = [(n, n, "$-P/A$"), (m, -m, "$\\pm Pe/S$"), (-q, q, "$\\mp M/S$"), (n + m - q, n - m + q, "sum")]
print(cases)
k = 1 / 17
for i, (t, b, name) in enumerate(cases):
    x = 2.6 * i
    ax2 = bx
    ax2.plot([x, x], [0, 1], color=INK, lw=1.2)
    y = np.array([0, 1])
    s = np.array([b, t]) * k
    yy = np.linspace(0, 1, 41)
    ss = b * k + (t - b) * k * yy
    ax2.fill_betweenx(yy, x, x + ss, where=ss <= 0, color=RED, alpha=0.35, lw=0)
    ax2.fill_betweenx(yy, x, x + ss, where=ss >= 0, facecolor="none", edgecolor=BLUE, hatch="///", lw=0)
    ax2.plot([x, x + s[1], x + s[0], x], [1, 1, 0, 0], color=INK, lw=1.4)
    lab = lambda v: f"{v:+.1f}".replace("-", "\N{MINUS SIGN}")
    ax2.text(x + s[1] / 2, 1.05, lab(t), ha="center", fontsize=10)
    ax2.text(x + s[0] / 2, -0.05, lab(b), ha="center", va="top", fontsize=10)
    ax2.text(x, -0.27, name, ha="center", va="top")
    if i < 3:
        ax2.text(x + 1.3, 0.5, "=" if i == 2 else "+", ha="center", va="center", fontsize=15)
bx.set_xlim(-1.5, 9)
bx.set_ylim(-0.5, 1.35)
bx.text(3.9, 1.27, "midspan stress (MPa)", ha="center", fontsize=10)
fig.subplots_adjust(hspace=0.02)
save(fig)
