import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, arrow, save

fig, (a, b) = plt.subplots(1, 2, figsize=(10, 4), width_ratios=[1.2, 1])
x = np.linspace(0, 2.25, 60)
y = lambda s: np.sin(2*np.pi*s)
a.axhline(0, color=INK, lw=0.8, ls=":")
a.plot(x, y(x), color=INK, lw=2)
s = 0.125
a.plot(x, y(x + s), color=INK, lw=1.4, ls="--")
th = np.linspace(0, 1.6*np.pi, 16)
for xc, sg, col in ((0.25, -1, RED), (0.75, 1, BLUE), (1.25, -1, RED), (1.75, 1, BLUE)):
    yc = -0.38*sg
    px, py = xc + 0.1*np.cos(sg*th + 2.2), yc + 0.2*np.sin(sg*th + 2.2)
    a.plot(px, py, color=col, lw=1.8)
    a.annotate("", (px[-1], py[-1]), (px[-2], py[-2]), arrowprops=dict(arrowstyle="-|>", color=col, lw=1.8))
    a.text(xc, -sg*1.22, r"$\zeta<0$" if sg < 0 else r"$\zeta>0$", ha="center", va="center", color=col, fontsize=11)
for xc, d in ((0.5, -1), (1.0, 1), (1.5, -1), (2.0, 1)):
    arrow(a, (xc, -0.27*d), (0, 0.54*d), color=INK, lw=2.2)
arrow(a, (1.27, 1.55), (-0.32, 0), color=INK, lw=1.4)
a.text(1.32, 1.55, "wave moves west relative to the air", va="center", ha="left", fontsize=9)
a.set(xlim=(0, 2.25), ylim=(-1.5, 1.75), xlabel="east", ylabel="north")
a.set_xticks([])
a.set_yticks([])
a.grid(False)

U, beta = 15., 1.619e-11
L = np.linspace(1000, 9000, 33)
d = beta*(L*1e3/2/np.pi)**2
b.plot(L/1e3, U - d, color=BLUE)
b.plot(L/1e3, U + d, color=RED, ls="--")
b.axhline(0, color=INK, lw=0.8)
b.axhline(U, color=INK, lw=0.8, ls=":")
Ls = 2*np.pi*np.sqrt(U/beta)/1e6
b.plot(Ls, 0, "o", color=INK)
b.text(Ls + 0.15, 2, "stationary", fontsize=9)
b.text(6.2, 33, "group velocity", color=RED, fontsize=10, ha="right", va="bottom")
b.text(6.6, -9.5, "phase speed", color=BLUE, fontsize=10, ha="right")
b.text(8.95, U + 0.6, "mean wind U", fontsize=9, ha="right", va="bottom")
b.set(xlabel="wavelength (1000 km)", ylabel="eastward speed (m/s)", xlim=(1, 9), ylim=(-20, 50))
b.set_xticks([2, 4, 6, 8])
b.set_yticks([-20, 0, 20, 40])
fig.tight_layout()
save(fig)
