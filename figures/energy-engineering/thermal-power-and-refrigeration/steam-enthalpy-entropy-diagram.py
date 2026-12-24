"""Enthalpy-entropy (Mollier) diagram of water. Properties from IAPWS-IF97 (pip install iapws)."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, arrow, save
from iapws import IAPWS97 as W

fig, ax = plt.subplots(figsize=(7.2, 6))
Ps = np.concatenate([np.geomspace(0.005, 14, 24), [16, 18, 20, 21, 21.7]])
f = [W(P=p, x=0) for p in Ps]
g = [W(P=p, x=1) for p in Ps]
sf, hf = np.array([[q.s, q.h] for q in f]).T
sg, hg = np.array([[q.s, q.h] for q in g]).T
crit = (4.412, 2087.5)
ax.plot([*sf, crit[0], *sg[::-1]], [*hf, crit[1], *hg[::-1]], color=INK, lw=2.4)
ax.plot(*crit, "o", color=INK, ms=6)
ax.text(4.3, 2150, "critical point", ha="right", va="bottom", color=INK, fontsize=10)

for x in (0.8, 0.9):
    ax.plot(sf + x * (sg - sf), hf + x * (hg - hf), color=INK, lw=0.9, ls=":")
    ax.text(sf[0] + x * (sg[0] - sf[0]) + 0.1, hf[0] + x * (hg[0] - hf[0]) - 15, f"$x={x}$",
            fontsize=10, color=INK, ha="left", va="center")

for P, lab in ((10, "10 MPa"), (3, "3 MPa"), (0.5, "0.5 MPa"), (0.1, "0.1 MPa"), (0.01, "10 kPa")):
    a, b = W(P=P, x=0), W(P=P, x=1)
    pts = [(a.s, a.h), (b.s, b.h)]
    Tmax = {10: 620, 3: 500, 0.5: 530, 0.1: 425, 0.01: 250}[P]
    for T in np.linspace(b.T + 2, Tmax + 273.15, 9):
        q = W(P=P, T=T)
        pts.append((q.s, q.h))
    ax.plot(*zip(*pts), color=BLUE, lw=1.3)
    ax.text(pts[-1][0], pts[-1][1] + 25, lab, color=BLUE, fontsize=10,
            ha="right" if P == 10 else "center", va="bottom")

T = 673.15
iso = [W(P=p, T=T) for p in np.geomspace(0.05, 15, 16)]
ax.plot([q.s for q in iso], [q.h for q in iso], color=INK, lw=1.2, ls="--")
ax.text(9.0, 3265, "400 °C", fontsize=10, color=INK, ha="left", va="bottom")

a = W(P=3, T=T)
u, v = W(P=0.01, x=0), W(P=0.01, x=1)
xb = (a.s - u.s) / (v.s - u.s)
hb = u.h + xb * (v.h - u.h)
arrow(ax, (a.s, a.h), (0, hb - a.h), color=RED, lw=2.6)
ax.plot([a.s, a.s], [a.h, hb], "o", color=RED, ms=5)
ax.text(a.s - 0.1, a.h + 15, "A", color=RED, ha="right", va="bottom", fontsize=13)
ax.text(a.s + 0.1, hb + 40, "B", color=RED, ha="left", va="bottom", fontsize=13)
ax.text(2.35, 1000, "saturated liquid", fontsize=10, color=INK, ha="right")
ax.text(4.6, 1250, "wet steam", fontsize=11, color=INK, ha="left")
ax.text(5.0, 3150, "superheated", fontsize=11, color=INK, ha="center")
ax.set(xlim=(0, 10), ylim=(0, 3900), xlabel="specific entropy $s$ (kJ/(kg K))",
       ylabel="specific enthalpy $h$ (kJ/kg)")
save(fig)
