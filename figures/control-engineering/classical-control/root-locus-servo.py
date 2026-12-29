"""Root loci of K/(s(s+2)(s+10)), without and with a zero at -3."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

fig, axes = plt.subplots(1, 2, figsize=(11, 5.2), sharey=True)
DEN = np.array([1, 12, 20, 0.0])


def locus(ax, num, k_break, k_max, real_segments, centroid, slopes):
    for a, b in real_segments:
        ax.plot([a, b], [0, 0], color=BLUE, lw=3)
    k = k_break + (k_max - k_break) * np.linspace(0, 1, 60) ** 2
    up = []
    for g in k:
        r = np.roots(DEN + g * np.array(num, float))
        up.append(r[np.argmax(r.imag)])
    up = np.array(up)
    for sign in (1, -1):
        ax.plot(up.real, sign * up.imag, color=BLUE, lw=2.4)
        ax.annotate("", xy=(up[36].real, sign * up[36].imag), xytext=(up[34].real, sign * up[34].imag),
                    arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=2, mutation_scale=18))
        ax.plot([centroid, centroid + slopes[0] * 7], [0, sign * slopes[1] * 7], color=INK, ls="--", lw=1)
    ax.axvspan(0, 3.5, color=RED, alpha=0.1, lw=0)
    ax.axhline(0, color=INK, lw=0.6)
    ax.axvline(0, color=INK, lw=0.8)
    ax.plot([0, -2, -10], [0, 0, 0], "x", color=INK, ms=10, mew=2.5)
    ax.set_aspect("equal")
    ax.set(xlim=(-13.5, 3.5), ylim=(-7, 7), xlabel=r"$\sigma$ (s$^{-1}$)")
    ax.set_xticks([-12, -8, -4, 0])
    ax.set_yticks([-4, 0, 4])


a, b = axes
locus(a, [0, 0, 0, 1], 9.0277, 560, [(-13.5, -10), (-2, 0)], -4, (0.5, 0.75 ** 0.5))
locus(b, [0, 0, 1, 3], 4.6941, 80, [(-10, -3), (-2, 0)], -4.5, (0, 1))
a.set_ylabel(r"$\omega$ (rad/s)")
w = 5 / 3
a.plot([0, -3.5], [0, 3.5 * 3 ** 0.5], color=INK, ls=":", lw=1.4)
a.plot(-w / 2, w * 0.75 ** 0.5, "o", color=INK, ms=7)
a.plot([0, 0], [20 ** 0.5, -20 ** 0.5], "s", color=RED, ms=7)
a.text(-3.7, 5.3, r"$\zeta=0.5$", ha="right")
a.annotate("$K=28.7$", (-w / 2, w * 0.75 ** 0.5), (0.5, 1.3), va="center", arrowprops=dict(arrowstyle="-", color=INK, lw=0.8))
a.text(0.5, 4.0, "$K=240$")
a.set_title("no zeros")
b.plot(-3, 0, "o", color=INK, mfc="white", ms=9, mew=2)
b.set_title("zero added at $-3$")
fig.tight_layout()
save(fig)
