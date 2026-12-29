import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

H = 993.0  # m, depth of 1000 dbar
fig, (a, b) = plt.subplots(1, 2, figsize=(9.4, 4.5), gridspec_kw=dict(width_ratios=[1.35, 1]))
x, z = np.meshgrid(np.linspace(0, 100, 21), np.linspace(0, H, 45))
sig = 27.5 - 2.5 * np.exp(-z / 400) - 1.0 * (x / 100) * (1 - z / H)
c = a.contour(x, z, sig, levels=[24.5, 25, 25.5, 26, 26.5, 27], colors=BLUE, linewidths=1.3)
a.clabel(c, fmt="%.1f", fontsize=9)
a.plot([0, 100], [-30, -130], color=INK, lw=2.5)
a.text(48, -120, "sea surface (+0.48 m)", ha="right", va="center")
for s, n in ((0, "A"), (100, "B")):
    a.plot([s, s], [0, H], color=INK, lw=1, ls=":")
    a.text(s, H + 25, n, ha="center", va="top")
a.plot(70, 95, "o", ms=15, mfc="white", mec=RED, mew=1.8)
a.plot(70, 95, "x", ms=8, color=RED, mew=1.8)
a.text(76, 95, "north", color=RED, va="center", bbox=dict(fc="white", ec="none", pad=1))
a.set_xlim(-4, 104)
a.set_ylim(H + 100, -190)
a.set_yticks([0, 200, 400, 600, 800, 1000])
a.set_xlabel("distance eastwards (km)")
a.set_ylabel("depth (m)")

f = 2 * 7.292e-5 * np.sin(np.radians(35))
d = np.linspace(0, H, 60)
v = 0.5 * (1 / 1027**2) * 1e7 * (1 - d / H) ** 2 / (f * 1e5)
b.plot(100 * v, d, color=RED)
b.plot(100 * v + 5, d, color=RED, ls="--", lw=1.4)
b.text(3, 260, "relative to\n1000 dbar", color=RED)
b.text(33, 520, "with a\nreference current", color=RED)
b.set_xlim(0, 66)
b.set_ylim(1000, 0)
b.set_xlabel("northward current (cm/s)")
b.set_ylabel("depth (m)")
fig.tight_layout()
save(fig)
