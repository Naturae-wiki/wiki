import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, arrow, bare, save

# Velocity triangle and force at a wing section, in the plane of the stream and the lift.
# The induced angle is drawn at 14 degrees so that it can be seen.
AI = np.radians(14)
fig, ax = plt.subplots(figsize=(7.4, 3.7), layout="constrained")
bare(ax)
V = 1.7
w = V * np.tan(AI)
arrow(ax, (-V, 0), (V, 0), color=INK)
arrow(ax, (-V, w), (0, -w), color=RED)
arrow(ax, (-V, w), (V, -w), color=BLUE)
ax.text(-0.8, -0.05, r"free stream $V$", ha="center", va="top")
ax.text(-V - 0.05, w / 2, r"downwash $w$", ha="right", va="center", color=RED)
ax.text(-0.95, 0.31, "local stream", ha="center", va="bottom", color=BLUE, rotation=-14)
t = np.linspace(np.pi - AI, np.pi, 12)
ax.plot(0.75 * np.cos(t), 0.75 * np.sin(t), color=INK, lw=1)
ax.text(-0.83, 0.085, r"$\alpha_\mathrm{i}$", ha="right", va="center")
# force perpendicular to the local stream, and its components
F = 1.25
fx, fy = F * np.sin(AI), F * np.cos(AI)
arrow(ax, (0, 0), (fx, fy), color=BLUE)
arrow(ax, (0, 0), (0, fy), color=INK)
arrow(ax, (0, fy), (fx, 0), color=RED)
t = np.linspace(np.pi / 2 - AI, np.pi / 2, 12)
ax.plot(0.7 * np.cos(t), 0.7 * np.sin(t), color=INK, lw=1)
ax.text(0.7 * np.sin(AI / 2), 0.77, r"$\alpha_\mathrm{i}$", ha="center", va="bottom")
ax.text(-0.05, 0.95, r"lift $L'$", ha="right", va="center")
ax.text(fx / 2, fy + 0.05, r"induced drag $D'_\mathrm{i}$", ha="center", va="bottom", color=RED)
ax.text(0.27, 0.75, "section force,\nperpendicular to\nthe local stream", va="center", color=BLUE)
ax.plot(0, 0, "o", color=INK, ms=6)
ax.text(0.06, -0.05, "wing section", va="top")
ax.set(xlim=(-2.45, 1.25), ylim=(-0.25, 1.45))
save(fig)
