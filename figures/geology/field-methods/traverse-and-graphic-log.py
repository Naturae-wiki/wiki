"""Left: traverse across dipping beds, to scale. Right: the graphic log built from it."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

dip = np.radians(30)
contacts = [0, 8, 20, 26, 40]                      # metres along a flat traverse
colours = ["#c9c3ba", "#ecd9a6", "#c9c3ba", "#ecd9a6"]
fig, (a, b) = plt.subplots(1, 2, figsize=(9.4, 4.6), gridspec_kw=dict(width_ratios=[1.75, 1]))

depth = 13
for i in range(4):
    x0, x1 = contacts[i], contacts[i + 1]
    s = depth / np.tan(dip)
    a.fill([x0, x1, x1 + s, x0 + s], [0, 0, -depth, -depth], fc=colours[i], ec=INK, lw=0.9)
    a.text((x0 + x1) / 2, 1.0, "ABCD"[i], ha="center", fontsize=12, weight="bold")
a.plot([-3, 63], [0, 0], color=INK, lw=2)
a.annotate("", xy=(40, 4.0), xytext=(0, 4.0), arrowprops=dict(arrowstyle="<|-|>", color=BLUE, lw=1.6))
a.text(20, 4.7, "traverse width 40 m", color=BLUE, ha="center")
# thickness of bed B only, drawn inside the picture
q = np.array([20.0, 0.0])
f = q - 12 * np.sin(dip) * np.array([np.sin(dip), np.cos(dip)])
a.annotate("", xy=tuple(f), xytext=tuple(q), arrowprops=dict(arrowstyle="<|-|>", color=RED, lw=2.2, shrinkA=0, shrinkB=0))
a.text(14.2, -3.1, "6 m", color=RED, weight="bold", ha="right", va="center",
       bbox=dict(fc="white", ec="none", pad=1.2))
ang = np.linspace(0, -dip, 20)
a.plot(40 + 9 * np.cos(ang), 9 * np.sin(ang), color=INK, lw=1.2)
a.text(50, -2.6, "30°")
a.text(-3, 1.0, "W")
a.text(62, 1.0, "E")
a.set_xlim(-4, 65); a.set_ylim(-13.5, 8)
bare(a)
a.set_title("Traverse")

# grain-size axis: 1 clay, 2 silt, 3 fine, 4 medium, 5 coarse sand, 6 gravel
def bed(z0, z1, prof, c):
    z = np.linspace(z0, z1, len(prof))
    b.fill(np.r_[0, prof, 0], np.r_[z0, z, z1], fc=c, ec=INK, lw=1)
bed(0, 4, [1, 1], colours[0])
bed(4, 10, [5, 3], colours[1])
bed(10, 13, [2, 2], colours[2])
bed(13, 20, [2.5, 4], colours[3])
xx = np.linspace(0, 5, 30)
b.plot(xx, 4 + 0.18 * np.sin(3 * xx), color=RED, lw=2.4)
for z, s in ((2, "A  mud"), (7, "B  fines upwards"), (11.5, "C  roots"), (16.5, "D  coarsens")):
    b.text(5.4, z, s, va="center", fontsize=10)
b.text(5.4, 4.0, "erosive base", color=RED, va="center", fontsize=10)
b.set_xlim(0, 9.4); b.set_ylim(0, 20)
b.set_xticks([1, 2, 3, 4, 5]); b.set_xticklabels(["clay", "silt", "f", "m", "c"])
b.set_yticks([0, 4, 10, 13, 20]); b.set_ylabel("height above base (m)")
b.set_xlabel("grain size (f, m, c: sand)", loc="left")
for s in ("top", "right"): b.spines[s].set_visible(False)
b.spines["bottom"].set_bounds(0, 5.2)
b.set_title("Graphic log")
fig.tight_layout()
save(fig)
