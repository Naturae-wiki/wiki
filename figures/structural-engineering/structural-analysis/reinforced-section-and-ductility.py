"""Cracked rectangular section at failure: strains, stresses, forces; and moment against curvature."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, OCHRE, arrow, bare, save

b, d, h, fc, fy, Es, ecu = 300, 500, 550, 30, 500, 200e3, 0.0035
As = 3 * np.pi * 10**2
T = As * fy
a = T / (0.85 * fc * b)
x = a / 0.8

fig, (ax, bx) = plt.subplots(2, 1, figsize=(6.6, 7.4), height_ratios=[1.15, 1])
bare(ax)
ax.set_xlim(-110, 1430)
ax.set_ylim(-95, 610)
ax.plot([0, b, b, 0, 0], [0, 0, h, h, 0], color=INK, lw=1.3)
ax.fill_between([0, b], h - a, h, color=RED, alpha=0.3, lw=0)
ax.plot([50, 150, 250], [h - d] * 3, "o", color=BLUE, ms=8)
ax.plot([-20, 1330], [h - x] * 2, color=INK, lw=0.8, ls="--")
ax.text(b / 2, 250, "cracked", ha="center", va="center", fontsize=10)
ax.annotate("", (-45, h), (-45, h - d), arrowprops=dict(arrowstyle="<->", color=INK, lw=1))
ax.text(-60, h - d / 2, "$d$", ha="right", va="center")
ax.annotate("", (0, -35), (b, -35), arrowprops=dict(arrowstyle="<->", color=INK, lw=1))
ax.text(b / 2, -45, "$b$", ha="center", va="top")
# strain, 1 per cent = 90 units
s = 90 / 0.01
x0 = 590
es = ecu * (d - x) / x
ax.plot([x0, x0], [h - d, h], color=INK, lw=1.3)
ax.plot([x0 - ecu * s, x0 + es * s], [h, h - d], color=INK, lw=1.8)
ax.plot([x0 - ecu * s, x0], [h, h], color=INK, lw=1)
ax.plot([x0, x0 + es * s], [h - d] * 2, color=INK, lw=1)
ax.text(x0 - 40, h - 45, r"$\varepsilon_{cu}$", ha="right", va="center")
ax.text(x0 + es * s / 2, h - d - 15, r"$\varepsilon_s$", ha="center", va="top")
# stress block
x1 = 960
ax.plot([x1, x1], [h - d, h], color=INK, lw=1.3)
ax.fill_between([x1, x1 + 110], h - a, h, color=RED, alpha=0.3, lw=0)
ax.plot([x1, x1 + 110, x1 + 110, x1], [h, h, h - a, h - a], color=RED, lw=1.3)
arrow(ax, (x1 + 330, h - a / 2), (-200, 0), RED)
arrow(ax, (x1, h - d), (240, 0), BLUE)
ax.text(x1 + 340, h - a / 2, "$C$", va="center")
ax.text(x1 + 250, h - d, "$T$", va="center")
ax.annotate("", (x1 + 60, h - a / 2), (x1 + 60, h - d), arrowprops=dict(arrowstyle="<->", color=INK, lw=1))
ax.text(x1 + 72, 270, "$d - a/2$", va="center")
ax.annotate("", (x1 - 25, h), (x1 - 25, h - a), arrowprops=dict(arrowstyle="-", color=INK, lw=1))
ax.text(x1 - 32, h - a / 2, "$a$", ha="right", va="center")
ax.text(1335, h - x - 5, "neutral\naxis", va="center", fontsize=9)
for X, t in ((b / 2, "section"), (x0 + 30, "strain"), (x1 + 100, "forces")):
    ax.text(X, h + 28, t, ha="center", fontsize=10)


def curve(As):
    """Moment-curvature, parabola-rectangle concrete without tension, elastic-plastic steel."""
    out = [(0, 0)]
    for top in np.linspace(0.0001, ecu, 40):
        def force(x, moment=False):
            y = (np.arange(200) + 0.5) * x / 200
            e = top * y / x
            sc = np.where(e < 0.002, 0.85 * fc * (1 - (1 - e / 0.002)**2), 0.85 * fc) * b * x / 200
            t = As * min(fy, Es * top * (d - x) / x)
            return (np.sum(sc * y) + t * (d - x)) / 1e6 if moment else np.sum(sc) - t
        lo, hi = 1.0, d
        for _ in range(50):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if force(m) < 0 else (lo, m)
        out.append((top / lo * 1e6, force(lo, True)))
    return np.array(out)


u, o = curve(As), curve(6000)
if __name__ == "__main__":
    print("a x es", a, x, es, "ends", u[-1], o[-1])
    i = np.argmax(np.diff(u[:, 1]) < 3)
    print("yield about", u[i], "ratio", u[-1, 0] / u[i, 0])
bx.plot(u[:, 0], u[:, 1], color=BLUE)
bx.plot(o[:, 0], o[:, 1], color=RED, ls="--")
bx.plot(*u[-1], "X", color=BLUE, ms=9)
bx.plot(*o[-1], "X", color=RED, ms=9)
bx.text(24, 180, "steel yields first", va="top")
bx.text(14, o[-1, 1], "concrete crushes first", va="center")
bx.set_xlabel(r"curvature ($10^{-6}\ \mathrm{mm}^{-1}$)")
bx.set_ylabel("moment (kN m)")
bx.set_xlim(0, 50)
bx.set_ylim(0, 800)
bx.set_xticks([0, 20, 40])
bx.set_yticks([0, 200, 400, 600])
fig.subplots_adjust(hspace=0.12)
save(fig)
