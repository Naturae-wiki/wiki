import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, arrow, bare, save

# Parabolic camber line, h/c = 0.02, at alpha = 4 degrees. Heights are enlarged 4 times in the top panel.
H = 0.02
AL = np.radians(4)
fig, axs = plt.subplots(2, 1, figsize=(6.4, 6.0), layout="constrained", height_ratios=[1, 1.5])

ax = axs[0]
bare(ax)
x = np.linspace(0, 1, 20)
z = 4 * 4 * H * x * (1 - x)
ax.plot(x, z, color=INK, lw=2)
ax.plot([0, 1], [0, 0], color=INK, lw=1, ls="-.")
for xi in np.linspace(0.08, 0.92, 7):
    zi = 16 * H * xi * (1 - xi)
    u = np.radians(np.linspace(200, -70, 14))  # clockwise
    ax.plot(xi + 0.03 * np.cos(u), zi + 0.03 * np.sin(u), color=BLUE, lw=1.4)
    ax.annotate("", xy=(xi + 0.03 * np.cos(u[-1]) - 0.012, zi + 0.03 * np.sin(u[-1]) - 0.002),
                xytext=(xi + 0.03 * np.cos(u[-2]), zi + 0.03 * np.sin(u[-2])),
                arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=1, shrinkA=0, shrinkB=0, mutation_scale=8))
    ax.plot(xi, zi, ".", color=BLUE)
arrow(ax, (-0.3, -0.03), (0.22, 0.22 * np.tan(np.radians(16))), RED)
ax.text(-0.3, 0.06, r"$V$", color=RED, ha="center")
ax.text(0.5, 0.135, r"vortex sheet $\gamma(x)$ on the camber line", ha="center", color=BLUE)
ax.text(0.5, -0.05, r"chord line", ha="center")
ax.set(xlim=(-0.36, 1.08), ylim=(-0.09, 0.19))

ax = axs[1]
t = np.linspace(0.16, np.pi, 34)
s = (1 - np.cos(t)) / 2
flat = 2 * AL * (1 + np.cos(t)) / np.sin(np.minimum(t, np.pi - 1e-9))
flat[-1] = 0
camb = 8 * H * np.sin(t)
ax.plot(s, flat + camb, color=INK, lw=2.2)
ax.plot(s, flat, color=BLUE, ls="--")
ax.plot(s, camb, color=RED, ls="-.")
ax.text(0.33, 0.37, "total", color=INK)
ax.annotate("angle of attack\n(flat plate)", xy=(0.12, flat[np.argmin(abs(s - 0.12))]), xytext=(0.19, 0.62), color=BLUE,
            arrowprops=dict(arrowstyle="-", color=BLUE, lw=0.8))
ax.text(0.62, 0.17, "camber", color=RED)
ax.set(xlim=(0, 1), ylim=(0, 0.9), xticks=[0, 0.25, 0.5, 0.75, 1], yticks=[0, 0.4, 0.8], xlabel=r"position along the chord $x/c$", ylabel=r"sheet strength $\gamma/V$")
save(fig)
