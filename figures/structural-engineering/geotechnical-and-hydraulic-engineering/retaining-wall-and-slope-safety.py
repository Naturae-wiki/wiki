import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

# Left: 5 m wall, phi' = 30 deg, dry (18 kN/m3) and flooded (20 kN/m3). Right: infinite slope, phi' = 34 deg
fig, (a, b) = plt.subplots(1, 2, figsize=(8.6, 4.3), width_ratios=(1.5, 1))
H = 5
k = 4 / 66.0333  # metres of drawing per kPa
a.fill([-.5, 0, 0, -.5], [0, 0, H, H], color=INK, alpha=.4, lw=0)
a.plot([0, 6.4], [H, H], color=INK, lw=1.4)
a.plot([-1.2, 6.4], [0, 0], color=INK, lw=1.4)
a.plot([0, H * np.tan(np.radians(30))], [0, H], color=RED, lw=2)
a.text(.75, 3.9, "sliding\nwedge", ha="center", color=RED)
a.text(1.1, .1, "60°", ha="center", color=RED)
arrow(a, (-.7, 3), (-.9, 0))
a.text(-1.15, 3.2, "yields", ha="center")
x0 = 3.4
a.plot([x0, x0], [0, H], color=INK, lw=1)
a.plot([x0, x0 + 30 * k, x0], [H, 0, 0], color=BLUE)
a.plot([x0, x0 + 66.0333 * k, x0], [H, 0, 0], color=BLUE, ls="--")
a.text(x0 + 30 * k, -.45, "30 kPa", ha="center", color=BLUE)
a.text(x0 + 66.03 * k, -.45, "66 kPa", ha="center", color=BLUE)
a.text(x0 + .15, .6, "drained", color=BLUE)
a.text(x0 + 2.0, 3.0, "flooded", color=BLUE)
a.text(-.25, 2.0, "5 m", ha="center", rotation=90)
bare(a)
bd = np.linspace(10, 45, 24)
F = np.tan(np.radians(34)) / np.tan(np.radians(bd))
r = 10.19 / 20
b.plot(bd, F, color=BLUE)
b.plot(bd, F * r, color=BLUE, ls="--")
b.axhline(1, color=INK, lw=1, ls=":")
b.plot([34, np.degrees(np.arctan(r * np.tan(np.radians(34))))], [1, 1], "o", color=RED)
b.text(25.5, 1.65, "dry", color=BLUE)
b.text(11, .7, "seepage", color=BLUE)
b.text(44.5, 1.06, "F = 1", ha="right")
b.set(xlim=(10, 45), ylim=(0, 4), xlabel="slope angle β (degrees)", ylabel="factor of safety F", xticks=range(10, 46, 10), yticks=range(5))
fig.tight_layout()
save(fig)
