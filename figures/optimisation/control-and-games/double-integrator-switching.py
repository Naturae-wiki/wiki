import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, ax = plt.subplots(figsize=(6.2, 4.2))
w = np.linspace(-2.9, 2.9, 121)
ax.plot(-w * abs(w) / 2, w, color=INK, lw=1.5, ls="--")
ax.text(-2.6, 2.45, "switching curve", color=INK, ha="left", va="center")


def path(x0, w0, color):
    """Full force until the switching curve x = -w|w|/2, then the opposite force."""
    u = -1 if x0 > -w0 * abs(w0) / 2 else 1
    c = x0 - u * w0**2 / 2               # first arc: x = c + u w^2/2
    ws = u * np.sqrt(-u * c)             # meets x = -u w^2/2
    a, b = np.linspace(w0, ws, 60), np.linspace(ws, 0, 60)
    xa, xb = c + u * a**2 / 2, -u * b**2 / 2
    ax.plot(xa, a, color=color)
    ax.plot(xb, b, color=color)
    ax.plot([x0], [w0], "o", color=color, ms=6)
    ax.plot([xb[0]], [ws], "s", color=color, ms=6)
    for x, y in ((xa, a), (xb, b)):
        ax.annotate("", xy=(x[32], y[32]), xytext=(x[28], y[28]),
                    arrowprops=dict(arrowstyle="-|>", color=color, lw=2))


path(4, 0, RED)
path(-3, 1, BLUE)
ax.text(3.85, -1.05, "$u=-1$", color=RED)
ax.text(0.15, -1.75, "$u=+1$", color=RED)
ax.text(-3.15, 1.6, "$u=+1$", color=BLUE, ha="right")
ax.text(0.15, 1.35, "$u=-1$", color=BLUE)
ax.plot([0], [0], "o", color=INK, ms=6)
ax.axhline(0, color=INK, lw=0.6)
ax.axvline(0, color=INK, lw=0.6)
ax.set(xlim=(-4.6, 5), ylim=(-2.9, 2.9), xlabel="position $x$", ylabel="velocity $w$")
save(fig)
