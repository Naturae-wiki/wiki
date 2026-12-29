"""Passive rotation of platelets in plane strain: a random set before and after flattening, and the exact density curves."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, save

fig, (a, m, b) = plt.subplots(1, 3, figsize=(11, 3.7), gridspec_kw=dict(wspace=0.14, width_ratios=[1, 2, 1.7]))
rng = np.random.default_rng(4)
n = 6
gx, gy = np.meshgrid(np.arange(n) + 0.5, np.arange(n) + 0.5)
ang = np.pi * (rng.permutation(n * n) + 0.5) / (n * n) - np.pi / 2   # evenly spread angles
P = np.c_[gx.ravel() / n, gy.ravel() / n]
L = 0.075
for ax, sx, sy, title in ((a, 1, 1, "before"), (m, 2, 0.5, "after (R = 4)")):
    t = np.arctan2(np.sin(ang) * sy, np.cos(ang) * sx)
    x, y = P[:, 0] * sx, P[:, 1] * sy
    dx, dy = L * np.cos(t), L * np.sin(t)
    X = np.c_[x - dx, x + dx, np.full(n * n, np.nan)].ravel()
    Y = np.c_[y - dy, y + dy, np.full(n * n, np.nan)].ravel()
    ax.plot(X, Y, color=BLUE, lw=2.2, solid_capstyle="round")
    ax.plot([0, sx, sx, 0, 0], [0, 0, sy, sy, 0], color=INK, lw=1)
    ax.set_aspect("equal"); ax.axis("off"); ax.set_title(title)
    ax.set_xlim(-0.08 * sx, 1.08 * sx)
m.set_ylim(-0.45, 0.95)
a.set_ylim(-0.12, 1.12)
for x in (0.6, 1.4):
    arrow(m, (x, 0.83), (0, -0.25), color=RED); arrow(m, (x, -0.33), (0, 0.25), color=RED)

d = np.radians(np.linspace(-90, 90, 91))
for R, ls, c in ((1, ":", INK), (4, "--", BLUE), (9, "-", RED)):
    b.plot(np.degrees(d), R / (np.cos(d) ** 2 + R ** 2 * np.sin(d) ** 2), ls=ls, color=c)
b.text(-88, 1.35, "R = 1", fontsize=10); b.text(15, 2.9, "R = 4", fontsize=10); b.text(7, 6.6, "R = 9", fontsize=10)
b.set(xlim=(-90, 90), ylim=(0, 9.5), xticks=[-90, -45, 0, 45, 90], yticks=[0, 3, 6, 9], xlabel="Angle to the foliation (°)", ylabel="Density (random = 1)")
save(fig)
