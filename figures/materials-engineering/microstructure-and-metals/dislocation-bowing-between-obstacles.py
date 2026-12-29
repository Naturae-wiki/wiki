import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, bare, save

# Segment of length L = 1 pinned at both ends; radius R = L tau_c / (2 tau), tau_c = G b / L
fig, ax = plt.subplots(figsize=(7, 4.2))
ax.plot([-0.5, 0.5], [0, 0], color=INK, ls=":")
ax.text(0, -0.02, r"$\tau=0$", ha="center", va="top", fontsize=11)
for r, ls, col in [(0.5, "--", BLUE), (0.85, "-.", BLUE), (1.0, "-", RED)]:
    R = 0.5 / r
    half = np.arcsin(r)
    t = np.linspace(-half, half, 41)
    y = R * np.cos(t) - R * np.cos(half)
    ax.plot(R * np.sin(t), y, color=col, ls=ls)
    lab = r"$\tau=\tau_c=Gb/L$" if r == 1 else rf"$\tau={r}\,\tau_c$"
    ax.text(0, y.max() + 0.012, lab, ha="center", va="bottom", fontsize=11, color=col)
ax.plot([-0.5, 0.5], [0, 0], "o", color=INK, ms=13)
ax.annotate("", (0.5, -0.12), (-0.5, -0.12), arrowprops=dict(arrowstyle="<->", color=INK))
ax.text(0, -0.13, "$L$", ha="center", va="top")
ax.text(0.56, 0, "obstacle", va="center", fontsize=11)
ax.set(xlim=(-0.62, 0.85), ylim=(-0.2, 0.6))
bare(ax)
save(fig)
