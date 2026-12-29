"""Top: sketches of the Dunham textures. Bottom: sketch section of a rimmed carbonate platform. Not to scale."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, save

from matplotlib.patches import Rectangle
fig, (a, b) = plt.subplots(2, 1, figsize=(9.4, 5.6), gridspec_kw=dict(hspace=0.02, height_ratios=[1.15, 1]))
MUD = "#cdbf9f"
hexg = [(0.31 + 0.46 * i + 0.23 * (j % 2), 0.28 + 0.46 * j) for j in range(4) for i in range(4 - j % 2)]
pts = {"mudstone": [(0.5, 1.3), (1.45, 0.55)], "wackestone": [(0.4, 0.45), (1.0, 0.95), (1.62, 1.45), (1.6, 0.45), (0.42, 1.48)],
       "packstone": hexg, "grainstone": hexg}
note = {"mudstone": "grains < 10%", "wackestone": "grains > 10%", "packstone": "grains touch",
        "grainstone": "almost no mud", "boundstone": "bound in place"}
for k, n in enumerate(note):
    x = 2.55 * k
    a.add_patch(Rectangle((x, 0), 2, 1.95, fc="white" if n == "grainstone" else MUD, ec=INK, lw=1.2))
    if n != "boundstone":
        u, v = np.array(pts[n]).T
        a.plot(x + u, v, "o", ms=19, mfc="#eef2f4", mec=INK, mew=0.9)
    else:
        for u, h in ((0.35, 1.5), (1.0, 1.75), (1.65, 1.4)):
            for d in (-0.22, 0, 0.22):
                a.plot([x + u, x + u + d], [0.02, h - abs(d)], color="#eef2f4", lw=7, solid_capstyle="round")
                a.plot([x + u, x + u + d], [0.02, h - abs(d)], color=INK, lw=0.8)
    a.text(x + 1, 2.1, n, ha="center", fontsize=10.5); a.text(x + 1, -0.12, note[n], ha="center", va="top", fontsize=9)
a.set_xlim(-0.1, 12.3); a.set_ylim(-0.6, 2.5); a.set_aspect("equal"); a.axis("off")

X = [0, 1.6, 2.2, 5.6, 6.2, 6.7, 7.1, 9.2, 10.4, 12.2]; Y = [0.25, 0.1, -0.25, -0.3, -0.12, -0.03, -0.25, -1.45, -1.72, -1.8]
b.fill_between(X, Y, -2.1, color="#e9e1cd", lw=0); b.plot(X, Y, color=INK, lw=1.4)
b.plot([1.72, 12.2], [0, 0], color=BLUE, lw=1.2); b.text(12.2, 0.07, "sea level", ha="right", fontsize=9.5, color=BLUE)
b.fill([6.05, 6.3, 6.7, 7.1, 7.35, 6.6], [-0.17, -0.1, -0.03, -0.25, -0.4, -0.75], color=RED, alpha=0.75, lw=0)
for x, y, t in ((0.8, 0.62, "tidal flat\nmudstone, dolomite"), (3.9, 0.62, "lagoon\nmudstone to grainstone"), (6.7, 0.62, "reef\nboundstone")):
    b.text(x, y, t, ha="center", va="center", fontsize=9.5)
b.annotate("slope:\ncoarse debris", (8.2, -0.88), (9.0, -0.62), fontsize=9.5, va="center", arrowprops=dict(arrowstyle="-", lw=0.8))
b.text(11.2, -1.55, "basin: fine mud", ha="center", fontsize=9.5)
b.text(3.4, -1.2, "older limestone", ha="center", va="center", fontsize=9.5)
b.set_xlim(-0.6, 12.3); b.set_ylim(-2.1, 1.0); b.axis("off")
save(fig)
