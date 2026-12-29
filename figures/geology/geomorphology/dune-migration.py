import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

# Left: dune advancing without change of shape. Right: migration speed c = Q/H.
fig, (ax, bx) = plt.subplots(1, 2, figsize=(10, 3.3), gridspec_kw=dict(width_ratios=[1.35, 1]))
H = 1.0
a, b = H / np.tan(np.radians(12)), H / np.tan(np.radians(33))
dx = 0.95
x0 = np.array([0, a, a + b])
z0 = np.array([0, H, 0])
ax.fill(x0, z0, facecolor="#ecdfc4", edgecolor="none")
for k in (0.7, 1.4, 2.1, 2.8, 3.5):     # buried slip faces = cross-beds, clipped at the stoss side
    xb = x0[2] - k
    # intersection of slip face z=(xb-x)tan33 with stoss z=x tan12
    s, t = np.tan(np.radians(33)), np.tan(np.radians(12))
    xi = xb * s / (s + t)
    ax.plot([xi, xb], [xi * t, 0], color=INK, lw=0.7)
ax.plot(x0, z0, color=INK, lw=1.8)
ax.plot(x0 + dx, z0, color=RED, lw=1.8, ls="--")
ax.plot([-0.9, 8.3], [0, 0], color=INK, lw=1)
arrow(ax, (a, H + 0.1), (dx, 0), color=RED, lw=1.6)
ax.text(a + dx / 2, H + 0.2, r"$c\,\Delta t$", color=RED, ha="center")
arrow(ax, (-0.7, 1.35), (1.7, 0))
ax.text(1.1, 1.35, "wind", va="center")
ax.text(1.1, 0.52, "windward side\n10° to 20°", ha="center", va="bottom")
ax.text(7.05, 0.6, "slip face\nabout 33°", ha="left", va="center", color=RED)
ax.annotate("", (a, 0.0), (a, H), arrowprops=dict(arrowstyle="<->", color=BLUE, lw=1.3, shrinkA=0, shrinkB=0))
ax.text(a + 0.12, 0.42, "$H$", color=BLUE)
ax.set_ylim(-0.15, 1.75)
ax.set_xlim(-0.9, 8.6)
bare(ax)
h = np.linspace(1.5, 40, 50)
for Q, ls, col in ((150, "-", RED), (50, "--", BLUE)):
    bx.plot(h, Q / h, color=col, ls=ls, lw=2)
bx.text(11, 21, r"$Q = 150\ \mathrm{m^2/yr}$", color=RED)
bx.text(2.2, 3, r"$50$", color=BLUE)
bx.scatter([5], [30], color=RED, zorder=3)
bx.set_xlim(0, 40)
bx.set_ylim(0, 60)
bx.set_xticks([0, 10, 20, 30, 40])
bx.set_yticks([0, 20, 40, 60])
bx.set_xlabel("dune height $H$ (m)")
bx.set_ylabel("migration speed (m/yr)")
fig.tight_layout()
save(fig)
