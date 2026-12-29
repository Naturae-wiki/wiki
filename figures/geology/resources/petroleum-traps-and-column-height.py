"""Left: sketches of four traps. Right: greatest oil column a capillary seal can hold against the radius of its pore throats."""
import re
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, arrow, save

SEAL, SAND, OIL, GAS, SALT = "#aaa59b", "#efe2bd", "#5b2a22", "#e3a08f", "#dbe6ee"
fig = plt.figure(figsize=(9.4, 4.5))
gs = fig.add_gridspec(2, 3, width_ratios=[1, 1, 1.25], wspace=0.1, hspace=0.24, left=0.01, right=0.985, top=0.93, bottom=0.14)


def panel(i, j, title):
    ax = fig.add_subplot(gs[i, j])
    ax.set(xlim=(0, 10), ylim=(0, 6), xticks=[], yticks=[])
    ax.fill([0, 10, 10, 0], [0, 0, 6, 6], color=SEAL, lw=0)
    ax.grid(False)
    for s in ax.spines.values():
        s.set_visible(True)
    ax.set_title(title, fontsize=11)
    return ax


def bed(ax, x, top, base, oil=None, gas=None):
    ax.fill_between(x, base, top, color=SAND, lw=0)
    if oil is not None:
        ax.fill_between(x, np.maximum(base, oil), top, where=top > oil, interpolate=True, color=OIL, lw=0)
    if gas is not None:
        ax.fill_between(x, np.maximum(base, gas), top, where=top > gas, interpolate=True, color=GAS, lw=0)
    ax.plot(x, top, color=INK, lw=0.9)
    ax.plot(x, base, color=INK, lw=0.9)


x = np.linspace(0, 10, 25)
ax = panel(0, 0, "anticline")
top = 1.7 + 3.1 * np.exp(-((x - 4.6) / 2.0) ** 2) + 0.055 * np.clip(x - 7.2, 0, 9) ** 2 * 2
bed(ax, x, top, top - 1.3, 2.9, 3.9)
sp = top[(x > 6)].min()
ax.plot([0.2, 9.8], [sp, sp], color=INK, lw=1, ls=":")
ax.text(9.8, sp + 0.75, "spill", ha="right", va="bottom", fontsize=9)
ax.annotate("", (8.4, sp + 0.03), (8.6, sp + 0.8), arrowprops=dict(arrowstyle="-", lw=0.8, color=INK))
ax.text(4.6, 5.1, "seal", ha="center", fontsize=9)

ax = panel(0, 1, "fault")
xf = lambda y: 5.2 + 0.27 * (6 - y)          # the fault plane
dip = 0.38


def band(ax, lo, hi, left, c):
    """Part of a dipping bed (thickness 1.2, top y = lo at x = 0) on one side of the fault, above the level hi."""
    f = lambda y0: (5.2 + 0.27 * (6 - y0)) / (1 + 0.27 * dip)          # x where y0 + dip x meets the fault
    T, B = f(lo), f(lo - 1.2)
    t, u = (lambda q: lo + dip * q), (lambda q: lo - 1.2 + dip * q)
    if left:
        if hi is None:
            pts = [(0, t(0)), (T, t(T)), (B, u(B)), (0, u(0))]
        else:
            pts = [((hi - lo) / dip, hi), (T, t(T)), (xf(hi), hi)]
    else:
        pts = [(T, t(T)), (10, t(10)), (10, u(10)), (B, u(B))]
    ax.fill(*zip(*pts), facecolor=c, edgecolor=INK, lw=0.9)


band(ax, 1.9, None, True, SAND)
band(ax, 1.9, 3.1, True, OIL)
band(ax, -0.6, None, False, SAND)
ax.plot([xf(0), xf(6)], [0, 6], color=INK, lw=2)
arrow(ax, (xf(5) + 0.75, 5.4), (0.4, -1.4), INK, 1.4)
arrow(ax, (xf(4) - 1.2, 4.75), (-0.3, 1.0), INK, 1.4)

ax = panel(1, 0, "unconformity")
top = 0.4 + 0.62 * x
base = top - 1.7
u = 4.1
bed(ax, x, np.minimum(top, u), np.minimum(base, u), 3.1)
ax.fill_between(x, u, 6, color=SEAL, lw=0)
xx = np.linspace(0, 10, 17)
ax.plot(xx, u + 0.07 * np.sin(xx * 2.6), color=INK, lw=1.8)

ax = panel(1, 1, "salt dome")
for s in (-1, 1):
    d = np.linspace(1.3, 5, 9)
    top = 2.0 + 2.3 * np.exp(-(d - 1.4) / 1.1)
    bed(ax, 5 + s * d, top, top - 1.1, 2.8)
sx = [2.2, 1.35, 1.25, 1.4, 1.75, 1.95, 1.9, 1.55, 0.9, 0]
sy = [0, 0.7, 1.6, 2.6, 3.4, 4.1, 4.6, 5.0, 5.25, 5.35]
ax.fill([5 - q for q in sx] + [5 + q for q in sx[::-1]], sy + sy[::-1], facecolor=SALT, edgecolor=INK, lw=1.2, zorder=5)
ax.text(5, 2.4, "salt", ha="center", fontsize=10, zorder=6)

for i, (c, t) in enumerate([(SAND, "reservoir"), (OIL, "oil"), (GAS, "gas"), (SEAL, "shale")]):
    fig.patches.append(plt.Rectangle((0.02 + 0.15 * i, 0.045), 0.022, 0.035, transform=fig.transFigure, facecolor=c, edgecolor=INK, lw=0.7))
    fig.text(0.048 + 0.15 * i, 0.05, t, fontsize=10)

ax = fig.add_subplot(gs[:, 2])
r = np.array([1e-8, 2e-5])
h = 2 * 0.03 / r / (250 * 9.81)
pos = ax.get_position()
ax.set_position([pos.x0 + 0.075, pos.y0, pos.width - 0.075, pos.height])
ax.loglog(r * 1e6, h, color=RED, lw=2.2)
for q, t, dx, ha in [(0.02, "shale: 1220 m", 1.4, "left"), (10, "sand: 2.4 m", 0.7, "right")]:
    y = 0.06 / (q * 1e-6) / (250 * 9.81)
    ax.plot(q, y, "o", color=INK, ms=6)
    ax.text(q * dx, y, t, ha=ha, va="center" if q < 1 else "top", fontsize=10)
ax.set(xlim=(1e-2, 2e1), ylim=(1, 3e3), xlabel="throat radius (µm)", ylabel="oil column (m)")
ax.set_xticks([0.01, 0.1, 1, 10], ["0.01", "0.1", "1", "10"])
ax.set_yticks([1, 10, 100, 1000], ["1", "10", "100", "1000"])
ax.minorticks_off()
save(fig)

# one decimal (0.1 pt) and no indentation: keeps the file small
svg = Path(__file__).with_suffix(".svg")
text = re.sub(r' d="M[^"]*"', lambda m: re.sub(r"(\.\d)\d+", r"\1", m.group(0)) if len(m.group(0)) > 400 and "Q" not in m.group(0) else m.group(0), svg.read_text())
svg.write_text(re.sub(r"\n\s*(?=[LMQz<])", "\n", text))
