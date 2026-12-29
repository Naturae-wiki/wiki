import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

# Failure mechanism for phi' = 30 deg, B = 2 m, D = 1.5 m (weightless soil), and the factors
phi = np.radians(30)
B, D = 2.0, 1.5
fig, (a, b) = plt.subplots(2, 1, figsize=(7.6, 6.6), height_ratios=(1, 1.15))
A1 = np.pi / 4 + phi / 2
r1 = B / 2 / np.cos(A1)
th = np.linspace(0, np.pi / 2, 16)
r = r1 * np.exp(th * np.tan(phi))
for s in (1, -1):  # right and left halves; fan centre at the footing edge
    ang = -(np.pi - A1) + th
    x, y = 1 + r * np.cos(ang), r * np.sin(ang)
    end = 1 + 2 * r[-1] * np.cos(np.pi / 4 - phi / 2)
    a.plot(s * np.append(x, end), np.append(y, 0), color=RED, lw=2.2)
    for k in (0, 5, 10, 15):
        a.plot([s, s * x[k]], [0, y[k]], color=RED, lw=1, ls="-" if k in (0, 15) else ":")
    a.fill([s, s * end, s * end, s], [0, 0, D, D], color=OCHRE, alpha=0.22, lw=0)
    a.plot([s, s * end], [D, D], color=INK, lw=1.4)
    a.plot([s, s * end], [0, 0], color=INK, lw=0.8, ls="--")
a.fill([-1, 1, 1, .25, .25, -.25, -.25, -1], [0, 0, .4, .4, 2, 2, .4, .4], color=INK, alpha=0.45, lw=0)
arrow(a, (0, 3.3), (0, -1.3))
a.text(.3, 2.7, "load")
a.text(0, -.85, "1", ha="center", weight="bold")
a.text(3.25, -2.0, "2", ha="center", weight="bold")
a.text(5.4, -1.1, "3", ha="center", weight="bold")
a.text(5.6, .55, "surcharge q = γD", ha="center")
a.text(-5.6, .55, "D = 1.5 m", ha="center")
a.plot([-1, 1], [-3.9, -3.9], color=INK, lw=1)
a.text(1.2, -4.05, "2 m")
bare(a)
p = np.radians(np.linspace(0.01, 45, 24))
Nq = np.tan(np.pi / 4 + p / 2) ** 2 * np.exp(np.pi * np.tan(p))
Nc = (Nq - 1) / np.tan(p)
Ng = (Nq - 1) * np.tan(1.4 * p)
d = np.degrees(p)
b.semilogy(d, Nc, color=BLUE)
b.semilogy(d, Nq, color=RED, ls="--")
b.semilogy(d, Ng, color=GREEN, ls="-.")
b.text(12, 12, "$N_c$", color=BLUE)
b.text(12, 3.8, "$N_q$", color=RED)
b.text(17.5, 1.1, "$N_γ$", color=GREEN)
b.set(xlim=(0, 45), ylim=(.5, 300), xlabel="friction angle φ′ (degrees)", ylabel="bearing capacity factor")
b.set_yticks([1, 10, 100], ["1", "10", "100"])
b.minorticks_off()
b.grid(alpha=.3)
fig.tight_layout()
save(fig)
