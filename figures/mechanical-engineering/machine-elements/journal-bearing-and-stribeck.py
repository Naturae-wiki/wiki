"""Journal bearing with short-bearing pressure, and a sketch of the Stribeck curve."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, (a, b) = plt.subplots(1, 2, figsize=(9.2, 4.4))
bare(a)
e, c = 0.611, 0.28                     # eccentricity ratio; clearance exaggerated (shaft radius 1)
att = np.arctan(np.pi * np.sqrt(1 - e**2) / (4 * e))
# load down; the shaft turns anticlockwise; the closest point is ahead of the load line
u = np.array([np.sin(att), -np.cos(att)])
t = np.linspace(0, 2 * np.pi, 90)
Rb = 1 + c
a.fill(1.5 * np.cos(t), 1.5 * np.sin(t), fc="#cfc8bf", ec=INK, lw=1)
a.fill(Rb * np.cos(t), Rb * np.sin(t), fc="#f3e7cf", ec=INK)
o = e * c * u
a.fill(o[0] + np.cos(t), o[1] + np.sin(t), fc="white", ec=INK)
a.plot(0, 0, "+", color=INK, ms=9); a.plot(*o, "o", color=INK, ms=4)
th = np.linspace(0, np.pi, 50)         # from the widest gap, in the sense of rotation
f = np.sin(th) / (1 + e * np.cos(th)) ** 3
f /= f.max()
ang = np.arctan2(u[1], u[0]) - np.pi + th
r = 1.5 + 0.75 * f
a.plot(r * np.cos(ang), r * np.sin(ang), color=RED)
for k in range(12, 49, 4):
    a.plot([1.5 * np.cos(ang[k]), r[k] * np.cos(ang[k])], [1.5 * np.sin(ang[k]), r[k] * np.sin(ang[k])], color=RED, lw=0.8)
a.text(-1.45, -1.75, "pressure", color=RED, ha="center")
arrow(a, (o[0], o[1]), (0, -0.7), BLUE, lw=2.5)
a.text(o[0] - 0.1, -0.7, "$W$", color=BLUE, ha="right")
s = np.linspace(np.radians(35), np.radians(130), 25)
a.plot(o[0] + 0.72 * np.cos(s), o[1] + 0.72 * np.sin(s), color=INK, lw=1.3)
a.annotate("", xy=(o[0] + 0.72 * np.cos(s[-1] + .12), o[1] + 0.72 * np.sin(s[-1] + .12)), xytext=(o[0] + 0.72 * np.cos(s[-1]), o[1] + 0.72 * np.sin(s[-1])), arrowprops=dict(arrowstyle="-|>", color=INK))
a.text(o[0], 0.28, "$\\omega$", ha="center")
g = Rb * u
a.annotate("$h_\\mathrm{min}$", xy=g * 0.99, xytext=(1.75, -1.75), ha="center", arrowprops=dict(arrowstyle="-", color=INK, lw=0.9))
a.set_xlim(-2.2, 2.2); a.set_ylim(-2.45, 1.6)

x = np.linspace(0.02, 1, 80)           # schematic shape
mu = 0.12 / (1 + (x / 0.23) ** 4) + 0.045 * x + 0.003
b.plot(x, mu, color=INK)
for v in (0.155, 0.40):
    b.axvline(v, color=INK, ls=":", lw=1)
b.text(0.075, 0.142, "boundary", ha="center", fontsize=9)
b.text(0.278, 0.142, "mixed", ha="center", fontsize=9)
b.text(0.70, 0.142, "hydrodynamic", ha="center", fontsize=9)
b.set_xticks([]); b.set_yticks([])
b.set_xlabel("$\\eta N/P$ (sketch, no scale)"); b.set_ylabel("friction coefficient $f$")
b.set_xlim(0, 1); b.set_ylim(0, 0.155)
fig.tight_layout()
save(fig)
