"""Pelton bucket velocities, efficiency against speed ratio, specific speed scale. Used by content/energy-engineering/fluid-machinery/hydraulic-turbines.md."""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save  # noqa: E402

k, b = 0.88, np.radians(15)
c1, u = 97.06, 45.62
w1 = c1 - u
w2 = k * w1
fig = plt.figure(figsize=(6.8, 7.2))
gs = fig.add_gridspec(3, 1, height_ratios=[1.35, 1.35, 0.75])
a, e, s = (fig.add_subplot(g) for g in gs)


def vec(ax, x0, y0, dx, dy, col, ls="-"):
    ax.annotate("", xy=(x0 + dx, y0 + dy), xytext=(x0, y0), arrowprops=dict(arrowstyle="-|>", color=col, lw=2, ls=ls, shrinkA=0, shrinkB=0))


# bucket seen along the wheel radius; velocities to scale, 1 unit = 1 m/s
t = np.linspace(0, np.pi - b, 14)
R = 17
for sg in (1, -1):
    # circular cup from the splitter edge to the lip
    x, y = R * np.sin(t), R - R * np.cos(t)
    a.plot(x, sg * y, color=INK, lw=3.5)
a.text(20, 0, "bucket", va="center", fontsize=9)
vec(a, -c1 - 4, 0, c1, 0, BLUE)
a.text(-60, 3, "jet c, 97.1 m/s", color=BLUE, fontsize=9, ha="center")
vec(a, 42, 0, u, 0, INK)
a.text(64, 3, "u, 45.6 m/s", fontsize=9, ha="center")
x0, y0 = R * np.sin(b), R + R * np.cos(b)
wx, wy = -w2 * np.cos(b), w2 * np.sin(b)
vec(a, x0, y0, wx, wy, RED)
a.text(x0 - 26, y0 - 6, "w, 45.3 m/s", color=RED, fontsize=9, ha="center")
vec(a, x0 + wx, y0 + wy, u, 0, INK)
a.text(x0 + wx + u + 3, y0 + wy, "u", fontsize=9, va="center")
vec(a, x0, y0, wx + u, wy, BLUE)
a.text(x0 + 5, y0 + 3, "c, 11.9 m/s", color=BLUE, fontsize=9)
a.set_aspect("equal")
a.axis("off")
a.set(xlim=(-104, 92), ylim=(-38, 48))

r = np.linspace(0, 1, 26)
e.plot(r, 400 * r * (1 - r), color=RED)
e.plot(r, 100 * (1 - r), color=BLUE, ls="--")
e.plot([0.47], [400 * 0.47 * 0.53], "o", color=INK)
e.text(0.5, 86, "power", color=RED, fontsize=9, ha="center")
e.text(0.09, 95, "torque", color=BLUE, fontsize=9)
e.set(xlim=(0, 1), ylim=(0, 105), xlabel="blade speed / jet speed", ylabel="% of maximum", xticks=[0, 0.5, 1], yticks=[0, 50, 100])

rng = [("Pelton", 0.05, 0.4, RED), ("Francis", 0.4, 2.2, INK), ("Kaplan", 1.8, 5, BLUE)]
for i, (n, lo, hi, col) in enumerate(rng):
    s.plot([lo, hi], [2 - i, 2 - i], color=col, lw=7, solid_capstyle="butt")
    s.text(np.sqrt(lo * hi), 2.27 - i, n, color=col, ha="center", fontsize=9)
for x, y in ((0.126, 2), (2.65, 0)):
    s.plot([x], [y], "o", color="white", mec=INK, ms=7, zorder=5)
s.set_xscale("log")
s.set(xlim=(0.04, 6), ylim=(-0.5, 2.8), yticks=[], xlabel="specific speed")
s.set_xticks([0.05, 0.2, 1, 5], ["0.05", "0.2", "1", "5"])
s.minorticks_off()
for ax in (e, s):
    ax.yaxis.label.set_fontsize(9)
    ax.xaxis.label.set_fontsize(9)
fig.tight_layout()
save(fig)
