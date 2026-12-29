"""Section of a collisional belt (sketch) and a simple history of height and erosion."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, OCHRE, arrow, save

fig, (a, b) = plt.subplots(2, 1, figsize=(8.4, 6.2), height_ratios=[1, 1.05], layout="constrained")
a.set(xlim=(0, 100), ylim=(-78, 22)); a.axis("off")
x = np.array([0, 14, 26, 34, 42, 50, 58, 66, 76, 88, 100])
top = np.array([0, 0, 0, 4, 8, 10, 9, 6, 2, 0, 0])
moho = np.array([-32, -33, -37, -45, -58, -65, -60, -48, -37, -33, -32])
a.fill(np.r_[x, x[::-1]], np.r_[top, moho[::-1]], color="#e6d9c3", ec=INK, lw=1)
a.fill([5, 26, 31, 26, 18], [0, 0, -4, -10, -6], color="#d9b36c", ec=INK, lw=0.8)
# detachment and thrusts rising towards the foreland
a.plot([26, 34, 44, 56], [0, -10, -18, -28], color=RED, lw=2.2)
for x0, y0, x1, y1 in ((31.5, 2.5, 38, -13), (37, 5.5, 43.5, -17.2), (43.5, 8.4, 50, -23)):
    a.plot([x0, (x0 + x1) / 2 - 1.2, x1], [y0, (y0 + y1) / 2 - 1.8, y1], color=RED, lw=1.5)
a.plot([53, 62], [9.7, -10], color=BLUE, lw=1.8, ls="--")
arrow(a, (3, -20), (11, 0)); arrow(a, (97, -20), (-11, 0))
a.text(14, 9, "foreland basin", fontsize=9.5, ha="center")
a.annotate("fold-and-thrust belt", (37, 6), (31, 18), fontsize=9.5, ha="center", va="center", color=RED,
           arrowprops=dict(arrowstyle="-", color=RED, lw=0.8))
a.annotate("late normal fault", (54, 8), (69, 18), fontsize=9.5, ha="center", va="center", color=BLUE,
           arrowprops=dict(arrowstyle="-", color=BLUE, lw=0.8))
a.text(57, -40, "core and root", fontsize=9.5, ha="center", va="center")
a.text(84, -55, "mantle", fontsize=9.5, ha="center")
a.set_title("(a)", fontsize=11, loc="left")

r, tau, T, t1 = 500 / 3300, 4.0, 35 / 15, 15
t = np.array([0, 2, 4, 6, 8, 10, 12, 14, 15, 17, 20, 25, 30, 35, 40, 50, 60, 70, 80, 90, 100])
grow = T * tau * (1 - np.exp(-r * np.minimum(t, t1) / tau))
h = grow * np.exp(-r * np.maximum(t - t1, 0) / tau)
er = np.minimum(t, t1) * T - h / r
b.axvspan(0, t1, color=OCHRE, alpha=0.18, lw=0)
b.plot(t, h, color=INK, lw=2.4)
b.set(xlim=(0, 100), ylim=(0, 5), xticks=[0, 25, 50, 75, 100], yticks=[0, 1, 2, 3, 4, 5], xlabel="Time (Myr)", ylabel="Mean height (km)")
c = b.twinx()
c.plot(t, er, color=RED, lw=2.2, ls="--")
c.set(ylim=(0, 40), yticks=[0, 10, 20, 30, 40])
c.set_ylabel("Eroded (km)", color=RED)
b.text(7.5, 4.55, "shortening", fontsize=9.5, ha="center")
b.text(29, 3.0, "height", fontsize=9.5, ha="left")
b.text(66, 3.45, "eroded", color=RED, fontsize=9.5, ha="center")
b.set_title("(b)", fontsize=11, loc="left")
save(fig)
