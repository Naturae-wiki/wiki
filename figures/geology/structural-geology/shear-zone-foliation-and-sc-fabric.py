import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, OCHRE, arrow, bare, save

fig, (a, b) = plt.subplots(1, 2, figsize=(10, 4.3), gridspec_kw=dict(width_ratios=[1.45, 1]))
# zone 20 m wide; smooth bell-shaped shear strain with the displacement of the worked example
y = np.linspace(-10, 10, 41)
gam = 46.9 / 20 * (1 + np.cos(np.pi * y / 10))
disp = np.concatenate([[0], np.cumsum((gam[1:] + gam[:-1]) / 2 * np.diff(y))])
theta = 0.5 * np.arctan2(2, gam)
xf = np.concatenate([[0], np.cumsum(np.diff(y) / np.tan((theta[1:] + theta[:-1]) / 2))])
for x0 in range(-80, 60, 14):
    m = (x0 + xf > -30) & (x0 + xf < 75)
    a.plot((x0 + xf)[m], y[m], color=BLUE, lw=1)
a.plot(np.concatenate([[0], disp, [disp[-1]]]), np.concatenate([[-17], y, [17]]), color=RED, lw=2.6)
for yy in (-10, 10):
    a.plot([-30, 75], [yy, yy], color=INK, lw=1, ls="--")
arrow(a, (52, 14), (16, 0)); arrow(a, (-6, -14), (-16, 0))
a.text(44, 14, "dyke", color=RED, va="center", ha="right", fontsize=9.5)
a.text(20, -14, "wall", fontsize=9.5, va="center")
a.plot([-28, -8], [15, 15], color=INK, lw=2); a.text(-18, 15.8, "20 m", ha="center", fontsize=9)
a.set(xlim=(-30, 75), ylim=(-18, 19)); bare(a)
# S-C fabric
bare(b)
b.plot([0, 10, 10, 0, 0], [0, 0, 8, 8, 0], color=INK, lw=0.8)
for yy in (2, 4, 6):
    b.plot([0, 10], [yy, yy], color=INK, lw=2)
s = np.linspace(0, 1, 13)
for yy in (0, 2, 4, 6):
    for x0 in np.arange(-2.2, 9.6, 1.25):
        X = x0 + 3.4 * s + 0.42 * np.sin(2 * np.pi * s)
        Y = yy + 2 * s
        m = (X >= 0) & (X <= 10)
        cx = np.hypot(X - 5, (Y - 5)) < 1.15
        if yy == 4 and cx.any():
            continue
        b.plot(X[m], Y[m], color=BLUE, lw=1)
xc = np.array([-2.0, -1.0, -0.45, 0.1, 0.55, 2.0, 1.0, 0.45, -0.1, -0.55])
yc = np.array([-0.62, -0.5, -0.62, -0.6, -0.3, 0.62, 0.5, 0.62, 0.6, 0.3])
b.fill(5 + xc, 5 + yc, facecolor="#d9d3c4", edgecolor=INK, lw=1.3)
b.plot([6.3, 9.95], [7.8, 6.4], color=RED, lw=1.5, ls="--")
b.text(10.2, 6.2, "C′", color=RED, fontsize=11); b.text(10.2, 1.85, "C", fontsize=11); b.text(10.2, 0.8, "S", color=BLUE, fontsize=11)
arrow(b, (3.5, 8.7), (3.5, 0)); arrow(b, (6.5, -0.7), (-3.5, 0))
b.set(xlim=(-0.3, 11.2), ylim=(-1.2, 9.2))
fig.tight_layout()
save(fig)
