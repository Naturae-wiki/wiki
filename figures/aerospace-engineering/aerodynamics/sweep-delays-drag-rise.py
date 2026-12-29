import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, arrow, bare, save

fig, (ax, bx) = plt.subplots(1, 2, figsize=(7.6, 4.0), layout="constrained", width_ratios=[1, 1.15])
L = np.radians(30)
bare(ax)
# plan view, flight upwards: air comes from the top; a swept panel of constant chord
s, c = 2.6, 1.0
e = np.array([np.cos(L), -np.sin(L)])
p = np.array([[0, 0], s * e, s * e + [0, -c], [0, -c]])
ax.fill(p[:, 0], p[:, 1], facecolor="#e8e2d6", edgecolor=INK, lw=1.4)
o = 1.15 * e
V = 1.5
n = np.array([-np.sin(L), -np.cos(L)])
start = o + [0, V]
arrow(ax, start, (0, -V), RED)
arrow(ax, start, V * np.cos(L) * n, BLUE)
arrow(ax, start + V * np.cos(L) * n, V * np.sin(L) * e, INK, lw=1.4)
ax.text(o[0] + 0.08, o[1] + 0.95, r"$V$", color=RED)
ax.text(o[0] - 0.42, o[1] + 0.98, r"$V\cos\Lambda$", color=BLUE, ha="right")
ax.text(o[0] - 0.45, o[1] - 0.1, r"$V\sin\Lambda$", ha="center", va="top")
ax.plot([0, 2.4], [0, 0], color=INK, lw=0.9, ls=":")
t = np.linspace(-L, 0, 12)
ax.plot(2.05 * np.cos(t), 2.05 * np.sin(t), color=INK, lw=1)
ax.text(2.12, -0.62, r"$\Lambda$")
ax.set(xlim=(-0.6, 2.6), ylim=(-2.4, 1.05))


def drag(m, lam, k=0.87):
    q = np.cos(lam)
    mdd = (k - 0.12 / q - 0.05 / q**2) / q
    return 20 * np.maximum(0, m - mdd + (0.1 / 80)**(1 / 3))**4, mdd


m = np.linspace(0.55, 0.86, 45)
for lam, color, ls, pos, name in ((0, INK, "-", (0.625, 0.0095), "unswept"), (L, RED, "--", (0.795, 0.0055), r"$\Lambda = 30°$")):
    d, mdd = drag(m, lam)
    keep = d < 0.0135
    bx.plot(m[keep], 1e3 * d[keep], color=color, ls=ls)
    bx.plot(mdd, 1e3 * drag(mdd, lam)[0], "o", color=color, ms=6)
    bx.text(pos[0], 1e3 * pos[1], name, color=color)
bx.set(xlim=(0.55, 0.88), ylim=(0, 13), xticks=[0.6, 0.7, 0.8], xlabel=r"flight Mach number $M$",
       ylabel=r"wave drag $1000\,C_{D\mathrm{w}}$")
save(fig)
