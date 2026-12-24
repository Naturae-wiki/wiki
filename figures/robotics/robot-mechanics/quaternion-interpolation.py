import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, arrow, bare, save

W = np.radians(60)  # angle between the quaternions, half of the 120 degree rotation
P = lambda a: np.array([np.cos(a), np.sin(a)])
fig, (a, c) = plt.subplots(1, 2, figsize=(9.2, 4.3))
g = np.linspace(0, 2 * np.pi, 90)
a.plot(np.cos(g), np.sin(g), color=INK, lw=0.8, ls=":")
g = np.linspace(0, W, 25)
a.plot(np.cos(g), np.sin(g), color=BLUE, lw=2.6)
a.plot(*np.array([P(0), P(W)]).T, color=RED, lw=1.4, ls="--")
for t in (0.25, 0.5, 0.75):
    a.plot(*P(t * W), "o", color=BLUE, ms=7)
    a.plot(*((1 - t) * P(0) + t * P(W)), "s", color=RED, ms=5)
for v, lab, off in ((P(0), r"$q_0$", (0.13, 0)), (P(W), r"$q_1$", (0.07, 0.12)), (-P(W), r"$-q_1$", (-0.10, -0.13))):
    a.plot([0, v[0]], [0, v[1]], color=INK, lw=1.2)
    a.plot(*v, "o", color=INK, ms=6)
    a.text(v[0] + off[0], v[1] + off[1], lab, ha="center", va="center")
g = np.linspace(0, W, 15)
a.plot(0.25 * np.cos(g), 0.25 * np.sin(g), color=INK, lw=1)
a.text(*(0.40 * P(W / 2)), r"$\Omega$", ha="center", va="center")
bare(a); a.set_xlim(-1.25, 1.3); a.set_ylim(-1.2, 1.2)

t = np.linspace(0, 1, 60)
N2 = (1 - t)**2 + t**2 + 2 * t * (1 - t) * np.cos(W)
rate = np.degrees(2 * np.sin(W) / N2)
c.plot([0, 1], [120, 120], color=BLUE, lw=2.4)
c.plot(t, rate, color=RED, lw=1.8, ls="--")
c.text(0.02, 122, "slerp", color=BLUE); c.text(0.62, 132, "normalised chord", color=RED)
c.set_xlabel(r"$t$"); c.set_ylabel(r"$d\alpha/dt$ (degrees per unit $t$)"); c.set_xlim(0, 1); c.set_ylim(90, 140)
if __name__ == "__main__":
    print(rate[0], np.degrees(2*np.sin(W)/(0.5+0.5*np.cos(W))))
fig.tight_layout()
save(fig)
