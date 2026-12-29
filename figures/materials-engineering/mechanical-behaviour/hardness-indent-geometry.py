import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, bare, save

fig, axs = plt.subplots(1, 3, figsize=(10.5, 4), gridspec_kw=dict(width_ratios=[1, 1, 1.15]))
dim = dict(arrowstyle="<->", color=INK, lw=1.2, shrinkA=0, shrinkB=0)

# Brinell, D = 10 and d = 5.18 (mm)
ax = axs[0]
D, d = 10, 5.18
h = (D - np.sqrt(D**2 - d**2)) / 2
yc = D / 2 - h
t = np.linspace(0, 2 * np.pi, 73)
ax.plot(D / 2 * np.cos(t), yc + D / 2 * np.sin(t), color=BLUE)
half = np.arcsin(d / D)
u = np.linspace(-half, half, 21)
ax.fill(np.r_[-7, D / 2 * np.sin(u), 7, 7, -7], np.r_[0, yc - D / 2 * np.cos(u), 0, -4, -4], color="0.85", lw=0)
ax.plot([-7, -d / 2], [0, 0], color=INK); ax.plot([d / 2, 7], [0, 0], color=INK)
ax.plot(D / 2 * np.sin(u), yc - D / 2 * np.cos(u), color=RED, lw=3)
ax.annotate("", (-D / 2, yc), (D / 2, yc), arrowprops=dim)
ax.text(0, yc + 0.2, "$D$", ha="center", va="bottom")
ax.annotate("", (-d / 2, -1.6), (d / 2, -1.6), arrowprops=dim)
for s in (-1, 1):
    ax.plot([s * d / 2] * 2, [0, -1.9], color=INK, lw=0.7)
ax.text(0, -1.8, "$d$", ha="center", va="top")
ax.set_title("Brinell: ball"); bare(ax)
ax.set(xlim=(-7, 7), ylim=(-4, 10))

# Vickers, section through the middle of two opposite faces; half width 1
ax = axs[1]
w, H = 3.0, 3.0 / np.tan(np.radians(68))
S = 2.0
ax.fill([-7, -w, 0, w, 7, 7, -7], [0, 0, -H, 0, 0, -4, -4], color="0.85", lw=0)
ax.plot([-7, -w], [0, 0], color=INK); ax.plot([w, 7], [0, 0], color=INK)
ax.plot([-w * S, 0, w * S], [H * (S - 1), -H, H * (S - 1)], color=BLUE)
ax.plot([-w, 0, w], [0, -H, 0], color=RED, lw=3)
v = np.radians(np.linspace(22, 158, 20))
ax.plot(1.6 * np.cos(v), -H + 1.6 * np.sin(v), color=INK, lw=1)
ax.text(0, 0.6, r"$136^\circ$", ha="center", va="bottom")
# plan view of the square indent
q = 5.9
ax.plot([-w, w, w, -w, -w], [q - w, q - w, q + w, q + w, q - w], color=RED)
ax.plot([-w, w], [q + w, q - w], color=INK, lw=0.7)
ax.annotate("", (-w, q - w), (w, q + w), arrowprops=dim)
ax.text(-0.9, q + 0.1, "$d$", ha="right", va="center")
ax.text(3.4, q, "from\nabove", va="center", fontsize=10)
ax.set_title("Vickers: pyramid"); bare(ax)
ax.set(xlim=(-7, 7), ylim=(-4, 10))

# Rockwell C: depth history, h = 0.160 mm gives HRC 20
ax = axs[2]
x = [0, 0.5, 1.2, 1.7, 2.4, 2.9, 4]
y = [0.02, 0.02, 0.23, 0.23, 0.18, 0.18, 0.18]
ax.plot(x, y, color=BLUE)
ax.plot([0.5, 4], [0.02, 0.02], color=INK, ls=":", lw=1.2)
ax.annotate("", (3.4, 0.02), (3.4, 0.18), arrowprops=dim)
ax.text(3.3, 0.1, "$h$", ha="right", va="center")
ax.text(0.05, 0.012, "preload", fontsize=10, va="bottom")
ax.text(1.45, 0.236, "full load", fontsize=10, ha="center", va="top")
ax.text(3.3, 0.187, "preload again", fontsize=10, ha="center", va="top")
ax.set(xlim=(0, 4), ylim=(0.27, -0.02), xticks=[], xlabel="time", ylabel="depth (mm)", title="Rockwell C: cone")
fig.tight_layout()
save(fig)
