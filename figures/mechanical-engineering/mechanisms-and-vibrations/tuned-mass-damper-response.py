"""Left: main mass with a small attached mass. Right: response of the main mass for several absorber dampings, mu = 0.05."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, (ax, bx) = plt.subplots(1, 2, figsize=(9.4, 4.4), width_ratios=[1, 1.9])


def spring(x, y0, y1, w):
    h = y1 - y0
    s = np.r_[y0, y0 + 0.2*h, np.linspace(y0 + 0.25*h, y0 + 0.75*h, 8), y0 + 0.8*h, y1]
    ax.plot(x + np.r_[0, 0, w*(-1)**np.arange(8), 0, 0], s, color=INK, lw=1.5)


def dashpot(x, y0, y1, w):
    h = y1 - y0
    ax.plot([x, x], [y0, y0 + 0.35*h], color=INK, lw=1.5)
    ax.plot([x - w, x - w, x + w, x + w], [y0 + 0.65*h, y0 + 0.35*h, y0 + 0.35*h, y0 + 0.65*h], color=INK, lw=1.5)
    ax.plot([x - 0.75*w, x + 0.75*w], [y0 + 0.52*h]*2, color=INK, lw=2.2)
    ax.plot([x, x], [y0 + 0.52*h, y1], color=INK, lw=1.5)


def box(x0, x1, y0, y1, col):
    ax.fill([x0, x1, x1, x0], [y0, y0, y1, y1], color=col, alpha=0.22, lw=0)
    ax.plot([x0, x1, x1, x0, x0], [y0, y0, y1, y1, y0], color=INK)


ax.plot([-0.4, 4.4], [0, 0], color=INK, lw=3)
spring(2, 0, 2, 0.35)
box(0, 4, 2, 4.2, BLUE)
spring(1.4, 4.2, 5.8, 0.25)
dashpot(2.6, 4.2, 5.8, 0.3)
box(1, 3, 5.8, 6.7, RED)
ax.text(2, 3.1, "$M$", ha="center", va="center", fontsize=16)
ax.text(2, 6.25, "$m$", ha="center", va="center", fontsize=14)
ax.text(2.6, 0.95, "$K$", fontsize=14, va="center")
ax.text(0.55, 5, "$k$", fontsize=14, va="center")
ax.text(3.15, 5, "$c$", fontsize=14, va="center")
arrow(ax, (4.5, 2.6), (0, 1.2), color=BLUE)
ax.text(4.7, 3.1, "$F, x$", fontsize=13)
arrow(ax, (3.6, 5.8), (0, 1.1), color=RED)
ax.text(3.8, 6.2, "$y$", fontsize=13)
ax.set_xlim(-0.6, 5.9)
bare(ax)

mu, f = 0.05, 1/1.05
r = np.linspace(0.75, 1.25, 69)
zopt = np.sqrt(3*mu/(8*(1 + mu)))


def amp(r, z):
    d = 2j*z*f*r
    return abs((f*f - r*r + d)/((1 - r*r)*(f*f - r*r) - mu*f*f*r*r + d*(1 - r*r*(1 + mu))))


def cut(v):
    return np.where(v < 15, v, np.nan)


with np.errstate(divide="ignore"):
    bx.plot(r, cut(1/abs(1 - r*r)), color=INK, lw=1, ls=":", label="no absorber")
bx.plot(r, cut(amp(r, 0.03)), color=BLUE, lw=1.6, ls="--", label="ζ = 0.03")
bx.plot(r, amp(r, zopt), color=RED, lw=2.6, label="ζ = 0.134")
bx.plot(r, cut(amp(r, 0.4)), color=GREEN, lw=1.6, ls="-.", label="ζ = 0.40")
q = np.sqrt((1 + np.array([-1, 1])*np.sqrt(mu/(2 + mu)))/(1 + mu))
bx.plot(q, amp(q, 0.1), "o", color=INK, ms=7, zorder=5)
bx.text(q[0] - 0.012, 6.9, "$P$", ha="right", fontsize=13)
bx.text(q[1] + 0.022, 6.5, "$Q$", fontsize=13)
bx.set_xlim(0.75, 1.25)
bx.set_ylim(0, 15)
bx.set_xticks([0.8, 0.9, 1, 1.1, 1.2])
bx.set_yticks([0, 5, 10, 15])
bx.set_xlabel("frequency ratio r")
bx.set_ylabel("amplification A")
bx.legend(loc="lower center", bbox_to_anchor=(0.5, 1.0), ncol=2, fontsize=10)
fig.subplots_adjust(wspace=0.2)
save(fig)
