import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, save

def curve(*pts):
    """Smooth quadratic (or straight) line through 2 or 3 given points (carbon, temperature)."""
    c, t = zip(*pts)
    p = np.polyfit(c, t, len(pts) - 1)
    s = np.linspace(c[0], c[-1], 15)
    return s, np.polyval(p, s)

fig, (a, b) = plt.subplots(1, 2, figsize=(10.5, 5), gridspec_kw=dict(width_ratios=[1.35, 1]))
kw = dict(color=INK, lw=1.8)
A3 = curve((0, 912), (0.4, 790), (0.76, 727))
ACM = curve((0.76, 727), (2.14, 1147))
for ax in (a, b):
    ax.plot(*A3, **kw)
    ax.plot(*ACM, **kw)
    ax.plot([0, 0.022], [912, 727], **kw)
    ax.plot([0.022, 0.008], [727, 400], **kw)
    ax.plot([0.022, 6.70], [727, 727], color=RED, lw=2.2)

a.plot(*curve((0.53, 1493), (2.5, 1355), (4.30, 1147)), **kw)
a.plot([0, 0.53], [1538, 1493], **kw)
a.plot([4.30, 6.70], [1147, 1250], **kw)
a.plot([0.17, 2.14], [1493, 1147], **kw)
a.plot([0.09, 0.53], [1493, 1493], **kw)
a.plot([0, 0.09], [1538, 1493], **kw)
a.plot([0, 0.17], [1394, 1493], **kw)
a.plot([0, 0.09], [1394, 1493], **kw)
a.plot([2.14, 6.70], [1147, 1147], color=RED, lw=2.2)
a.plot([6.70, 6.70], [400, 1250], color=INK, lw=3)
for x, y, s in [(3.6, 1420, "liquid L"), (0.85, 1020, "austenite γ"), (2.45, 1230, "γ + L"),
                (4.2, 920, "γ + Fe₃C"), (3.3, 560, "α + Fe₃C")]:
    a.text(x, y, s, ha="center")
a.plot([0.76, 4.30], [727, 1147], "o", color=RED, ms=6)
a.text(0.95, 672, "0.76 %", color=RED)
a.text(4.3, 1080, "4.30 %", color=RED, ha="center")
a.annotate("L + Fe₃C", (6.2, 1185), (5.9, 1320), ha="center", arrowprops=dict(arrowstyle="-", color=INK, lw=0.8))
a.annotate("δ", (0.05, 1480), (0.45, 1545), ha="center", arrowprops=dict(arrowstyle="-", color=INK, lw=0.8))
a.axvline(2.14, color=BLUE, lw=1, ls=":")
a.text(1.1, 430, "steels", color=BLUE, ha="center")
a.text(4.2, 430, "cast irons", color=BLUE, ha="center")
a.set(xlim=(0, 6.9), ylim=(400, 1600), xlabel="carbon (wt %)", ylabel="temperature (°C)", title="Whole diagram")

b.set(xlim=(0, 1.3), ylim=(650, 950), xlabel="carbon (wt %)", title="Steel corner")
for x, y, s in [(0.72, 860, "γ"), (0.22, 765, "α + γ"), (1.13, 775, "γ + Fe₃C"), (1.0, 685, "α + Fe₃C")]:
    b.text(x, y, s, ha="center")
b.annotate("α", (0.008, 780), (0.07, 745), ha="center", va="center", arrowprops=dict(arrowstyle="-", color=INK, lw=0.8))
b.text(0.30, 845, "A₃")
b.text(0.92, 800, "Acm", ha="right")
b.text(1.28, 732, "A₁", ha="right", color=RED)
b.plot([0.4, 0.4], [650, 950], color=BLUE, lw=1.2, ls="--")
b.text(0.42, 925, "0.40 % steel", color=BLUE)
b.plot([0.022, 0.4, 0.76], [718, 718, 718], "-o", color=BLUE, lw=1.5, ms=5)
b.text(0.21, 700, "0.378", color=BLUE, ha="center")
b.text(0.58, 700, "0.36", color=BLUE, ha="center")
a.set_yticks([400, 800, 1200, 1600])
b.set_xticks([0, 0.4, 0.8, 1.2])
b.set_yticks([700, 800, 900])
fig.tight_layout()
save(fig)
