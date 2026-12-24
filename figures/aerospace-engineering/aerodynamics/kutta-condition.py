import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, arrow, bare, save

# Joukowski map z = w + 1/w of a circle through w = 1: exact potential flow, speed 1 far away.
plt.rcParams["path.simplify_threshold"] = 0.3
LEVELS = 0.3 * np.array([k for k in range(-10, 11) if k])
AL = np.radians(10)
C0 = complex(-0.1, 0.08)
A = abs(1 - C0)
BETA = np.arcsin(C0.imag / A)
KUTTA = 4 * np.pi * A * np.sin(AL + BETA)  # clockwise circulation


def psi(w, gam):
    s = (w - C0) * np.exp(-1j * AL)
    return (s + A**2 / s + 1j * gam / (2 * np.pi) * np.log(s / A)).imag


r = A * np.exp(np.linspace(0.004, 1.5, 60))
t = np.linspace(-np.pi, np.pi, 181)
RR, TT = np.meshgrid(r, t)
w = C0 + RR * np.exp(1j * TT)
z = (w + 1 / w) * np.exp(-1j * AL)
body = C0 + A * np.exp(1j * np.linspace(0, 2 * np.pi, 181) - 1j * BETA)
b = (body + 1 / body) * np.exp(-1j * AL)

fig, axs = plt.subplots(2, 1, figsize=(6.4, 6.2), layout="constrained")
for ax, gam, name in ((axs[0], 0, "no circulation: flow turns round the sharp edge"),
                      (axs[1], KUTTA, "Kutta condition: flow leaves the edge smoothly")):
    bare(ax)
    # the grid starts just outside the body, where psi = 0, to avoid noise in the zero contour
    f = psi(w, gam)
    for levels, color, lw in ((LEVELS, BLUE, 1), ([0], RED, 1.8)):
        cs = ax.contour(z.real, z.imag, f, levels=levels, linewidths=0)
        lines = [q for level in cs.allsegs for q in level if np.any(np.all(np.abs(q) < (3.4, 1.55), axis=1))]
        cs.remove()
        for q in lines:  # drawn as plain lines, which matplotlib simplifies to fewer points
            ax.plot(q[:, 0], q[:, 1], color=color, lw=lw)
    ax.fill(b.real, b.imag, facecolor="#d9d2c5", edgecolor=INK, lw=1.4, zorder=4)
    ax.set(xlim=(-3.4, 3.4), ylim=(-1.55, 1.55))
    ax.set_title(name, fontsize=11)
save(fig)
