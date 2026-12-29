"""Hypsometric equation: pressure surfaces above a strip of ground with the same surface pressure
(1000 hPa) and a mean virtual temperature rising from 250 K to 275 K. Heights to scale from
Z = (R T / g0) ln(p0/p). Used by content/meteorology/atmosphere/hypsometric-equation.md."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, save

R, G0 = 287.0, 9.80665


def height(p, t):
    return R * t / G0 * np.log(1000 / p) / 1000


fig, (a, b) = plt.subplots(1, 2, figsize=(8.6, 4.2), gridspec_kw={"width_ratios": [1.25, 1]})
for p in (1000, 850, 700, 500, 300):
    z = [height(p, 250), height(p, 275)]
    a.plot([0, 1], z, color=INK if p != 500 else RED, lw=2.8 if p == 500 else 1.6)
    if p != 1000:
        a.text(-0.03, z[0], f"{z[0]:.2f}", ha="right", va="center")
        a.text(1.03, z[1], f"{z[1]:.2f}", va="center")
    a.text(0.5, sum(z) / 2 + 0.17 + (0.05 if p == 300 else 0), f"{p} hPa", ha="center", color=INK if p != 500 else RED)
a.text(0, -0.75, "cold column\nmean 250 K", ha="center", va="top", color=BLUE)
a.text(1, -0.75, "warm column\nmean 275 K", ha="center", va="top", color=RED)
a.set(xlim=(-0.28, 1.28), ylim=(-0.2, 10.4))
a.set_title("heights in km", fontsize=11)
a.axis("off")
t = np.array([240.0, 290.0])
for p1, p2, c, ls in ((1000, 500, RED, "-"), (1000, 850, BLUE, (0, (5, 2)))):
    b.plot(t, R * t / G0 * np.log(p1 / p2), color=c, ls=ls)
b.plot([266.2], [5400], "o", color=INK)
b.text(265.5, 5560, "5400 m\nat 266.2 K", ha="right")
b.text(287, 4850, "1000 to 500 hPa", ha="right", color=RED)
b.text(287, 1650, "1000 to 850 hPa", ha="right", color=BLUE)
b.set(xlim=(240, 290), ylim=(0, 6500), xlabel="mean virtual temperature (K)", ylabel="thickness (m)",
      xticks=[240, 260, 280], yticks=[0, 2000, 4000, 6000])
fig.tight_layout(w_pad=2)
save(fig)
