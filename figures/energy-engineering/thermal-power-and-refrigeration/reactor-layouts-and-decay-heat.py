"""Layouts of pressurised and boiling water reactors, and decay heat after a year at 3000 MW (Way-Wigner fit)."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, arrow, save

fig, (a, b) = plt.subplots(2, 1, figsize=(7, 9), gridspec_kw=dict(height_ratios=[1.35, 1]))
a.axis("off"); a.set(xlim=(-0.2, 12.2), ylim=(-0.2, 11.4))
def box(x, y, w, h, t, c=INK):
    a.add_patch(plt.Rectangle((x, y), w, h, fill=False, ec=c, lw=1.8))
    a.text(x + w / 2, y + h / 2, t, ha="center", va="center", fontsize=10.5, color=c)
def pipe(c, ls, *p):
    p = np.array(p, float)
    a.plot(p[:-1, 0], p[:-1, 1], color=c, lw=1.8, ls=ls)
    arrow(a, p[-2], p[-1] - p[-2], color=c, lw=1.8)
def plant(y, xs):  # turbine, condenser, with steam arriving from xs
    a.add_patch(plt.Polygon([(8.6, y + 2.9), (10.6, y + 2.4), (10.6, y + 4.4), (8.6, y + 3.9)], fill=False, ec=INK, lw=1.8))
    a.text(9.6, y + 3.4, "turbine", ha="center", va="center", fontsize=10.5)
    box(8.4, y, 2.5, 1.1, "condenser")
    pipe(BLUE, "-", (xs, y + 3.7), (8.6, y + 3.7))
    pipe(BLUE, "-", (9.6, y + 2.65), (9.6, y + 1.1))
    pipe(BLUE, "-", (8.4, y + .55), (xs, y + .55))
a.text(0, 11.1, "PWR", fontsize=12, va="center")
box(0.3, 6.3, 1.9, 3.6, "core", RED)
box(4.8, 6.3, 1.9, 3.6, "steam\ngen.")
pipe(RED, "--", (2.2, 9.2), (4.8, 9.2)); pipe(RED, "--", (4.8, 7.0), (2.2, 7.0))
a.text(3.5, 9.35, "325 °C", ha="center", va="bottom", fontsize=10, color=RED)
a.text(3.5, 6.85, "292 °C", ha="center", va="top", fontsize=10, color=RED)
a.text(3.5, 8.1, "15.5 MPa", ha="center", va="center", fontsize=10, color=RED)
plant(6.3 - .1, 6.7)
a.text(7.65, 10.05, "6.5 MPa", ha="center", va="bottom", fontsize=10, color=BLUE)
a.text(0, 5.0, "BWR", fontsize=12, va="center")
box(0.3, 0.1, 1.9, 4.1, "core", RED)
plant(0.1, 2.2)
a.text(5.4, 3.95, "steam, 7 MPa", ha="center", va="bottom", fontsize=10, color=BLUE)

Y = 365.25 * 86400
t = np.geomspace(1, 1e7, 24)
D = lambda t: 0.062 * (t**-0.2 - (t + Y)**-0.2) * 3000
b.loglog(t, D(t), color=RED, lw=2.2)
for x, s in ((10, "10 s"), (3600, "1 hour"), (86400, "1 day"), (2592000, "30 days")):
    b.plot(x, D(x), "o", color=RED, ms=6)
    b.text(x * 1.25, D(x) * 1.08, "%s: %s MW" % (s, "%.0f" % D(x) if D(x) > 5 else "%.1f" % D(x)), fontsize=10.5, va="bottom")
b.set(xlim=(1, 3e8), ylim=(1, 300), xlabel="time (s)", ylabel="decay heat (MW)")
b.set_xticks([1, 1e3, 1e6]); b.set_yticks([1, 10, 100], ["1", "10", "100"])
b.minorticks_off()
fig.tight_layout()
save(fig)
