import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, (l, r) = plt.subplots(1, 2, figsize=(9, 3.6), gridspec_kw={"width_ratios": [1, 1.5]})


def seg(ax, p, q, color=INK, **kw):
    ax.plot([p[0], q[0]], [p[1], q[1]], color=color, **kw)


# 3-4-5 triangle, hypotenuse on the base: B at 0, A at 5
a, b, c = 3.0, 4.0, 5.0
bh = a * a / c
h = a * b / c
B, A, C, H = (0, 0), (c, 0), (bh, h), (bh, 0)
l.fill([0, bh, bh], [0, 0, h], color=BLUE, alpha=0.18, lw=0)
l.fill([bh, c, bh], [0, 0, h], color=OCHRE, alpha=0.18, lw=0)
for p, q in ((A, B), (B, C), (C, A)):
    seg(l, p, q)
seg(l, C, H, RED, ls="--")
l.text(-0.12, -0.05, "$B$", ha="right", va="top")
l.text(c + 0.12, -0.05, "$A$", ha="left", va="top")
l.text(bh, h + 0.1, "$C$", ha="center", va="bottom")
l.text(bh, -0.12, "$H$", ha="center", va="top")
l.text(0.72, 1.35, "$a=3$", ha="right")
l.text(3.55, 1.35, "$b=4$", ha="left")
l.text(bh / 2, -0.12, "1.8", ha="center", va="top")
l.text((bh + c) / 2, -0.12, "3.2", ha="center", va="top")
bare(l)

# ambiguous case: A at the origin, C at distance b
al, b, a = np.radians(30), 10.0, 6.0
C = (b * np.cos(al), b * np.sin(al))
half = np.sqrt(a**2 - C[1]**2)
B1, B2 = (C[0] - half, 0), (C[0] + half, 0)
seg(r, (0, 0), (13.4, 0), lw=1.2)
seg(r, (0, 0), C)
seg(r, C, B1, RED)
seg(r, C, B2, BLUE)
t = np.linspace(np.radians(222), np.radians(318), 60)
r.plot(C[0] + a * np.cos(t), C[1] + a * np.sin(t), color=INK, lw=0.9, ls=":")
t = np.linspace(0, al, 20)
r.plot(1.6 * np.cos(t), 1.6 * np.sin(t), color=INK, lw=1)
r.text(1.85, 0.25, r"$30^\circ$")
r.text(-0.15, -0.2, "$A$", ha="right", va="top")
r.text(C[0], C[1] + 0.2, "$C$", ha="center", va="bottom")
r.text(B1[0] - 0.1, -0.25, "$B_1$", ha="right", va="top")
r.text(B2[0] + 0.1, -0.25, "$B_2$", ha="left", va="top")
r.text(C[0] / 2 - 0.3, C[1] / 2 + 0.35, "$b=10$", ha="right")
r.text(7.25, 2.4, "6", color=RED, ha="left")
r.text(10.6, 2.6, "6", color=BLUE, ha="left")
bare(r)
save(fig)
