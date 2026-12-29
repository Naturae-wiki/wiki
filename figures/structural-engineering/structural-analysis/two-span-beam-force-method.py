import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, arrow, bare, save

# Two equal spans of 6 m, 18 kN/m, EI = 17.1 MN m2: moments by superposition, and effect of a 10 mm settlement.
L, w, EI = 6., 18., 210e6 * 81.5e-6
x = np.linspace(0, 2 * L, 33)
m = np.where(x < L, x, 2 * L - x) / 2          # moment per unit downward load at B, simple span 2L
M0 = w * x * (2 * L - x) / 2
RB = 1.25 * w * L
Rs = RB - 6 * EI * .010 / L**3
fig, ax = plt.subplots(3, 1, figsize=(7.4, 7.6), sharex=True, gridspec_kw=dict(height_ratios=[1.15, 1.6, 1.4], hspace=.22))
a, b, c = ax
a.plot([0, 12], [0, 0], color=INK, lw=3)
for s in np.linspace(0, 12, 9):
    arrow(a, (s, 1), (0, -.85), lw=1)
a.plot([0, 12], [1, 1], color=INK, lw=1)
a.text(6, 1.15, "18 kN/m", ha="center", va="bottom")
for s, n in ((0, "A"), (6, "B"), (12, "C")):
    a.plot(s, -.28, marker="^", ms=12, color=RED if n == "B" else INK, mfc="white" if n == "B" else INK, clip_on=False)
    a.text(s + .3, -.45, n, weight="bold", va="center")
a.set(ylim=(-.7, 1.6))
a.axis("off")
b.plot(x, M0, color=BLUE, lw=1.6, ls="--")
b.plot(x, -RB * m, color=RED, lw=1.6, ls="-.")
b.plot(x, M0 - RB * m, color=INK, lw=2.2)
b.text(8.6, 325, "load alone", color=BLUE, va="center", ha="left")
b.text(8.6, -345, "$R_B$ alone", color=RED, va="center", ha="left")
b.text(1.6, 95, "sum", ha="center")
c.plot(x, M0 - RB * m, color=INK, lw=2.2)
c.plot(x, M0 - Rs * m, color=RED, lw=1.8, ls="--")
c.text(6.35, -84, "level: −81", va="center")
c.text(6.9, -50, "B 10 mm lower: −66.7", color=RED, va="center")
c.text(2.25, 34, "45.6", ha="center", va="center")
c.text(2.25, 62, "51.1", ha="center", va="center", color=RED)
c.set(xlabel="position (m)", xticks=[0, 3, 6, 9, 12], ylim=(75, -100), yticks=[50, 0, -50])
b.set(ylim=(400, -470), yticks=[300, 0, -300])
for q in (b, c):
    q.axhline(0, color=INK, lw=.8)
    q.set(xlim=(-.3, 12.5), ylabel="$M$ (kN m)")
save(fig)
