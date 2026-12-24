"""Rankine cycle: plant layout and T-s diagram to scale. Properties from IAPWS-IF97 (pip install iapws)."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, arrow, save
from iapws import IAPWS97 as W

fig, (l, r) = plt.subplots(2, 1, figsize=(7, 9.2), gridspec_kw=dict(height_ratios=[1, 1.75]))

l.axis("off")
l.set(xlim=(-0.5, 12.5), ylim=(-0.3, 6.3))
def box(x, y, w, h, t):
    l.add_patch(plt.Rectangle((x, y), w, h, fill=False, ec=INK, lw=1.8))
    l.text(x + w / 2, y + h / 2, t, ha="center", va="center", fontsize=11)
box(1.8, 2, 2, 2.4, "boiler")
box(7.8, 0.2, 2.6, 1.3, "condenser")
l.add_patch(plt.Polygon([(8.2, 3.7), (10, 3.2), (10, 5.4), (8.2, 4.9)], fill=False, ec=INK, lw=1.8))
l.text(9.1, 4.3, "turbine", ha="center", va="center", fontsize=11)
l.add_patch(plt.Circle((5.3, 0.85), 0.6, fill=False, ec=INK, lw=1.8))
l.text(5.3, 0.85, "pump", ha="center", va="center", fontsize=10)
def pipe(*p):
    p = np.array(p, float)
    l.plot(p[:-1, 0], p[:-1, 1], color=BLUE, lw=1.8)
    arrow(l, p[-2], p[-1] - p[-2], color=BLUE, lw=1.8)
pipe((2.8, 4.4), (2.8, 5.8), (8.6, 5.8), (8.6, 5.02))
pipe((9.1, 3.45), (9.1, 1.5))
pipe((7.8, 0.85), (5.9, 0.85))
pipe((4.7, 0.85), (2.8, 0.85), (2.8, 2))
for x, y, t in ((6.8, 1.0, "1"), (3.7, 1.0, "2"), (5.6, 5.0, "3"), (9.4, 2.2, "4")):
    l.text(x, y, t, ha="center", va="bottom", fontsize=13, color=BLUE)
arrow(l, (0.4, 3.2), (1.4, 0), color=RED)
l.text(0.3, 3.2, "$q_{in}$", ha="right", va="center", color=RED, fontsize=12)
arrow(l, (10.4, 0.85), (1.2, 0), color=RED)
l.text(11.65, 0.85, "$q_{out}$", ha="left", va="center", color=RED, fontsize=12)
arrow(l, (10, 4.3), (1.4, 0), color=INK)
l.text(11.5, 4.3, "$w_t$", ha="left", va="center", fontsize=12)
arrow(l, (5.3, 2.4), (0, -0.95), color=INK)
l.text(5.3, 2.45, "$w_p$", ha="center", va="bottom", fontsize=12)

C = 273.15
P = np.concatenate([np.geomspace(0.0012, 14, 26), [16, 18, 20, 21, 21.6, 21.95]])
F = [W(P=p, x=0) for p in P]
G = [W(P=p, x=1) for p in P]
r.plot([q.s for q in F] + [4.412] + [q.s for q in G[::-1]],
       [q.T - C for q in F] + [373.95] + [q.T - C for q in G[::-1]], color=INK, lw=1.3)
f1, g1 = W(P=.01, x=0), W(P=.01, x=1)
f2, g2 = W(P=10, x=0), W(P=10, x=1)
T1 = f1.T - C
s2 = [W(P=10, T=t) for t in np.linspace(f1.T + .4, f2.T - .5, 14)]
s3 = [W(P=10, T=t) for t in np.linspace(g2.T + .5, 540 + C, 14)]
S = [f1.s] + [q.s for q in s2] + [f2.s, g2.s] + [q.s for q in s3] + [s3[-1].s, f1.s]
T = [T1] + [q.T - C for q in s2] + [f2.T - C, g2.T - C] + [q.T - C for q in s3] + [T1, T1]
r.fill(S, T, color=BLUE, alpha=0.12, lw=0)
r.plot(S, T, color=BLUE, lw=2.4)
sa = s3[-1].s
b = W(P=2, s=sa)
rh = [W(P=2, T=t) for t in np.linspace(b.T, 540 + C, 12)]
r.plot([q.s for q in rh] + [rh[-1].s, sa], [q.T - C for q in rh] + [T1, T1], color=RED, lw=2, ls="--")
for x, y, t, c, ha, va in ((f1.s, T1 - 10, "1, 2", BLUE, "center", "top"), (sa - .1, 545, "3", BLUE, "right", "bottom"),
                           (sa, T1 - 10, "4", BLUE, "center", "top"), (sa - .12, b.T - C, "5", RED, "right", "center"),
                           (rh[-1].s, 548, "6", RED, "center", "bottom"), (rh[-1].s, T1 - 10, "7", RED, "center", "top")):
    r.text(x, y, t, color=c, ha=ha, va=va, fontsize=13)
r.plot([f1.s, sa, sa], [T1, 540, T1], "o", color=BLUE, ms=5)
r.plot([b.s, rh[-1].s, rh[-1].s], [b.T - C, 540, T1], "o", color=RED, ms=5)
r.text(4.45, 292, "10 MPa", color=BLUE, ha="center", va="top", fontsize=11)
r.text(7.65, 400, "2 MPa", color=RED, ha="left", va="center", fontsize=11)
r.text(3.6, T1 + 8, "10 kPa", color=BLUE, ha="center", va="bottom", fontsize=11)
r.set(xlim=(0, 9), ylim=(0, 600), xlabel="specific entropy $s$ (kJ/(kg K))", ylabel="temperature (°C)")
save(fig)
