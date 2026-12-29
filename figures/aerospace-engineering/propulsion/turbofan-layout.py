import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

# Schematic section through a two-stream turbofan, symmetric about the shaft line.
fig, ax = plt.subplots(figsize=(7.4, 4.3))
for s in (1, -1):
    ax.fill([0, 0.5, 3, 6.2, 6.2, 3, 0.5], [s * y for y in (2.15, 2.4, 2.45, 2.1, 2.05, 2.15, 2.1)], color=INK, alpha=0.75, lw=0)
    ax.plot([2.0, 3.2, 4.2, 5.6, 7.3, 8.6], [s * y for y in (1.0, 1.0, 1.0, 1.05, 1.0, 0.65)], color=INK, lw=2.5)
    ax.plot([0.7, 1.0, 1.35, 7.4, 8.4], [s * y for y in (0, 0.25, 0.32, 0.32, 0)], color=INK, lw=1.2)
    ax.fill([1.2, 1.5, 1.5, 1.2], [s * y for y in (0.32, 0.32, 2.05, 2.05)], color=BLUE, alpha=0.8, lw=0)
    for i in range(6):
        x, h = 2.3 + 0.3 * i, 0.93 - 0.075 * i
        ax.fill([x, x + 0.15, x + 0.15, x], [s * y for y in (0.32, 0.32, h, h)], color=BLUE, alpha=0.5, lw=0)
    ax.fill([4.35, 5.35, 5.35, 4.35], [s * y for y in (0.42, 0.42, 0.92, 0.92)], color=RED, alpha=0.55, lw=0)
    for i in range(4):
        x, h = 5.65 + 0.4 * i, 0.68 + 0.07 * i
        ax.fill([x, x + 0.18, x + 0.18, x], [s * y for y in (0.32, 0.32, h, h)], color=OCHRE, alpha=0.8, lw=0)
    arrow(ax, (3.2, s * 1.55), (1.3, 0), color=BLUE)
    arrow(ax, (6.5, s * 1.55), (1.7, 0), color=BLUE)
    arrow(ax, (8.65, s * 0.32), (2.0, 0), color=RED)
    arrow(ax, (-1.2, s * 1.2), (1.1, 0), color=BLUE)
ax.plot([0.4, 9.2], [0, 0], color=INK, lw=0.7, ls="-.")
for x, t in ((1.35, "fan"), (3.1, "compressor"), (4.85, "combustor"), (6.35, "turbine"), (8.1, "nozzle")):
    d = 0.45 if t in ("compressor", "turbine") else 0
    ax.plot([x, x], [-2.65 - d, {1.35: -2.1, 3.1: -0.8, 4.85: -0.8, 6.35: -0.8, 8.1: -0.85}[x]], color=INK, lw=0.6)
    ax.text(x, -2.72 - d, t, ha="center", va="top")
ax.text(-1.2, 1.38, "$V$")
ax.text(8.35, 1.55, "bypass jet, $v_e$", va="center", color=BLUE)
ax.text(10.75, 0.32, "core jet, $v_e$", va="center", color=RED)
ax.set_xlim(-1.4, 12.7)
ax.set_ylim(-3.65, 2.6)
bare(ax)
save(fig)
