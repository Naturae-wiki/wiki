"""Flyback and forward converter circuits, and flyback waveforms for the worked example."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save


WIRES = {}


def line(ax, *pts, lw=1.4):
    """Collect wires; flush() draws them as one path, which keeps the SVG small."""
    WIRES.setdefault((ax, lw), []).extend([*pts, (np.nan, np.nan)])


def flush():
    for (ax, lw), pts in WIRES.items():
        ax.plot(*zip(*pts), color=INK, lw=lw)


def coil(ax, x, y0, y1, side, n=4):
    """Vertical winding from y0 to y1 bulging to the side (+1 right, -1 left)."""
    t = np.linspace(0, n * np.pi, 6 * n + 1)
    line(ax, *zip(x + side * 0.22 * np.abs(np.sin(t)), y0 + (y1 - y0) * t / t[-1]))


def diode(ax, x, y):
    ax.fill([x - .16, x - .16, x + .16], [y - .18, y + .18, y], color=INK, lw=0)
    line(ax, (x + .16, y - .2), (x + .16, y + .2))


def common(ax, x_out):
    # source, switch and primary
    line(ax, (2, 2.6), (2, 3), (0, 3), (0, 1.62)); line(ax, (0, 1.38), (0, 0), (2, 0), (2, .35))
    line(ax, (-.25, 1.62), (.25, 1.62)); line(ax, (-.13, 1.38), (.13, 1.38), lw=2.4)
    ax.text(-.35, 1.5, "Vin", ha="right", va="center")
    line(ax, (2, 1.4), (2, 1.05)); line(ax, (2, .35), (1.7, .95))
    ax.plot([2, 2], [.35, 1.05], "o", color=INK, ms=3)
    ax.text(1.55, .65, "S", ha="right", va="center")
    coil(ax, 2, 1.4, 2.6, 1); coil(ax, 2.8, 1.4, 2.6, -1)
    line(ax, (2.35, 1.4), (2.35, 2.6), lw=1.4); line(ax, (2.45, 1.4), (2.45, 2.6))
    ax.text(1.85, 2, "N1", ha="right", va="center"); ax.text(2.9, 2, "N2", va="center")
    ax.plot(1.83, 2.5, "o", color=RED, ms=5)
    # capacitor and load
    x = x_out
    line(ax, (x, 3), (x, 1.6)); line(ax, (x, 1.4), (x, 0))
    line(ax, (x - .22, 1.6), (x + .22, 1.6)); line(ax, (x - .22, 1.4), (x + .22, 1.4))
    line(ax, (x, 3), (x + 1, 3), (x + 1, 2)); line(ax, (x, 0), (x + 1, 0), (x + 1, 1))
    ax.add_patch(plt.Rectangle((x + .87, 1), .26, 1, fill=False, ec=INK, lw=1.4))
    ax.text(x + 1.25, 1.5, "Vo", va="center")
    ax.set_xlim(-1.1, 7.2); ax.set_ylim(-.2, 3.8); bare(ax)


fig = plt.figure(figsize=(8.4, 6.6))
gs = fig.add_gridspec(4, 2, height_ratios=[2.6, 1, 1, 1], hspace=.35, wspace=.08)
a, b = fig.add_subplot(gs[0, 0]), fig.add_subplot(gs[0, 1])
common(a, 4.9); a.set_title("Flyback: opposite dots", fontsize=10)
a.plot(2.97, 1.5, "o", color=RED, ms=5)
line(a, (2.8, 2.6), (2.8, 3), (4.9, 3)); line(a, (2.8, 1.4), (2.8, 0), (4.9, 0)); diode(a, 3.9, 3); a.text(3.9, 3.3, "D", ha="center")

common(b, 5.7); b.set_title("Forward: same dots", fontsize=10)
b.plot(2.97, 2.5, "o", color=RED, ms=5)
line(b, (2.8, 2.6), (2.8, 3), (4.4, 3)); line(b, (2.8, 1.4), (2.8, 0), (5.7, 0)); diode(b, 3.5, 3); b.text(3.5, 3.3, "D1", ha="center")
t = np.linspace(0, 4 * np.pi, 25); line(b, *zip(4.4 + t / t[-1], 3 + .2 * np.abs(np.sin(t)))); b.text(4.9, 3.35, "L", ha="center")
line(b, (5.4, 3), (5.7, 3)); line(b, (4.1, 0), (4.1, 3))
b.fill([3.92, 4.28, 4.1], [1.34, 1.34, 1.66], color=INK, lw=0); line(b, (3.9, 1.66), (4.3, 1.66)); b.text(4.4, 1.35, "D2", va="center")

V, Vo, n, L, f, Io = 325, 12, 12, 1.5e-3, 1e5, 3
D = n * Vo / (V + n * Vo); T = 10
Im = Vo * Io / V / D; dI = V * D / L / f; lo, hi = Im - dI / 2, Im + dI / 2
ts, vs, ip, isec = [], [], [], []
for k in range(2):
    ts += [k * T, (k + D) * T, (k + D) * T, (k + 1) * T]
    vs += [0, 0, V + n * Vo, V + n * Vo]; ip += [lo, hi, 0, 0]; isec += [0, 0, n * hi, n * lo]
for i, (y, lab, c, top, tk) in enumerate([(vs, "switch (V)", INK, 560, [0, 469]), (ip, "primary (A)", BLUE, .85, [0, .69]), (isec, "second. (A)", RED, 10, [0, 8.3])]):
    ax = fig.add_subplot(gs[i + 1, :]); ax.plot(ts, y, color=c, lw=1.8); ax.set_ylim(-.04 * top, top); ax.set_xlim(0, 20)
    ax.set_yticks(tk, [f"{v:g}" for v in tk]); ax.set_ylabel(lab, fontsize=9); ax.set_xticks([0, 10, 20]); ax.grid(False)
    for k in range(2):
        ax.axvspan(k * T, (k + D) * T, color=OCHRE, alpha=.15, lw=0)
    if i < 2: ax.set_xticklabels([])
    if i == 0:
        ax.text(D * 5, 250, "S closed", ha="center", fontsize=9); ax.text(6.5, 250, "S open", ha="center", fontsize=9)
ax.set_xlabel("time (µs)")
flush()
save(fig)
