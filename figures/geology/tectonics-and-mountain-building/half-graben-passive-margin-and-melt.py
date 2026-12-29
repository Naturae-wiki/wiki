"""Half-graben and passive margin (sketches), and melt thickness against stretching factor."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, arrow, save

fig = plt.figure(figsize=(8.8, 5.2), layout="constrained")
gs = fig.add_gridspec(2, 2, width_ratios=[1.45, 1])
a, b, c = fig.add_subplot(gs[0, 0]), fig.add_subplot(gs[1, 0]), fig.add_subplot(gs[:, 1])
CRUST, SED, SEA, OCEAN = "#e6d9c3", "#d9b36c", "#c9dce8", "#8f9aa3"

# half-graben: border fault on the left, hanging wall tilted towards it
a.set(xlim=(0, 100), ylim=(-26, 17)); a.axis("off")
a.set_title("(a)", fontsize=11, loc="left")
a.fill([0, 28, 47, 0], [3, 8, -26, -26], color=CRUST, ec=INK, lw=1)
a.fill([33.6, 85, 100, 100, 47], [-2, 1, 1, -26, -26], color=CRUST, ec=INK, lw=1)
a.fill([33.6, 37.6, 85], [-2, -9.2, 1], color=SED, ec=INK, lw=1)
a.fill([33.0, 34.2, 58, 58], [-0.8, -2.9, -1.0, -0.8], color=SEA, ec=BLUE, lw=0.8)
a.plot([28, 47], [8, -26], color=RED, lw=2.4)
for x0, d in ((62, 6), (77, 6)):
    a.plot([x0, x0 + d * 0.55], [-1.5 if x0 < 70 else -0.1, -d - 4], color=RED, lw=1.2)
arrow(a, (24, -14), (-14, 0), lw=1.8); arrow(a, (56, -21), (14, 0), lw=1.8)
a.text(12, 10, "raised flank", fontsize=9.5, ha="center")
a.annotate("border fault", (31, 2.6), (47, 13), fontsize=9.5, color=RED, va="center",
           arrowprops=dict(arrowstyle="-", color=RED, lw=0.8))
a.annotate("lake", (50, -1), (62, 6.5), fontsize=9.5, color=BLUE, va="center",
           arrowprops=dict(arrowstyle="-", color=BLUE, lw=0.8))
a.annotate("rift sediments", (45, -5.5), (72, -14.5), fontsize=9.5, va="center",
           arrowprops=dict(arrowstyle="-", color=INK, lw=0.8))

# passive margin
b.set(xlim=(0, 100), ylim=(-37, 9)); b.axis("off")
b.set_title("(b)", fontsize=11, loc="left")
b.fill([0, 20, 34, 47, 60, 60, 47, 34, 20, 0], [1, 1, -5, -9, -12, -17, -21, -26, -32, -34], color=CRUST, ec=INK, lw=1)
b.fill([60, 100, 100, 60], [-12, -12, -18, -17], color=OCEAN, ec=INK, lw=1)
b.fill([20, 46, 62, 100, 100, 60, 47, 34], [1, -1.5, -8.5, -10.5, -12, -12, -9, -5], color=SED, ec=INK, lw=1)
b.fill([25, 46, 62, 100, 100], [0.5, -1.5, -8.5, -10.5, 0.5], color=SEA, ec=BLUE, lw=0.8)
for x0, y0 in ((27, -2), (36, -5.6), (45, -8.4), (53, -10.4)):
    b.plot([x0, x0 + 5], [y0, y0 - 8], color=RED, lw=1.4)
b.text(9, -15, "continental\ncrust", fontsize=9.5, ha="center", va="center")
b.text(81, -15, "oceanic crust", fontsize=9.5, ha="center", va="center", color="white")
b.text(78, -4.5, "sea", fontsize=9.5, ha="center", va="center", color=BLUE)
b.annotate("post-rift\nsediments", (44, -4.5), (38, 7.5), fontsize=9.5, ha="center", va="center",
           arrowprops=dict(arrowstyle="-", color=INK, lw=0.8))
b.text(60, -27, "mantle", fontsize=9.5, ha="center", va="center")

beta = np.linspace(1, 6, 36)
k = 3.1 / 920
for T, col, ls, y in ((1450, RED, "-", 6.6), (1350, BLUE, "--", 1.1)):
    m = 0.5 * k * np.maximum((T - 1150) / 3.1 - 125 / beta, 0) ** 2
    c.plot(beta, m, color=col, ls=ls, lw=2.2)
c.text(2.55, 6.2, "hot mantle\n1450 °C", color=RED, fontsize=9.5, ha="center", va="center")
c.text(4.75, 1.1, "ordinary mantle\n1350 °C", color=BLUE, fontsize=9.5, ha="center", va="center")
c.set(xlim=(1, 6), ylim=(0, 10), xlabel="Stretching factor β", ylabel="Melt produced (km)", xticks=[1, 2, 3, 4, 5, 6], yticks=[0, 5, 10])
c.set_title("(c)", fontsize=11, loc="left")
save(fig)
