import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, OCHRE, arrow, bare, save

fig, (a, b, c) = plt.subplots(1, 3, figsize=(10.4, 3.7), gridspec_kw=dict(width_ratios=[1, 1.15, 1.05]))
# map view of a bed
bare(a)
a.plot([0, 10, 10, 0, 0], [0, 0, 8, 8, 0], color=INK, lw=0.8)
xs = [1.6, 4.1, 6.3, 8.7]
for x in xs:
    a.plot([x, x], [0, 8], color=INK, lw=2)
edges = [0] + xs + [10]
for i, ys in enumerate([(2.1, 5.6), (1.2, 3.9, 6.8), (2.8, 5.2), (1.5, 4.4, 6.5), (3.3, 6.1)]):
    for y in ys:
        a.plot([edges[i], edges[i + 1]], [y, y], color=RED, lw=1.5, ls="--")
arrow(a, (-0.4, 4), (-1.7, 0)); arrow(a, (10.4, 4), (1.7, 0))
a.text(5, 8.5, "bed from above", ha="center", fontsize=9.5)
a.set(xlim=(-2.4, 12.4), ylim=(-1, 9.4))
# plume on a joint face
bare(b)
b.plot([0, 12, 12, 0, 0], [0, 0, 5, 5, 0], color=INK, lw=1.2)
b.plot([1.2], [2.5], "o", color=RED, ms=6)
b.add_patch(plt.Circle((1.2, 2.5), 0.85, fill=False, ls=":", color=INK, lw=1))
b.plot([2.05, 11.6], [2.5, 2.5], color=BLUE, lw=1)
u = np.linspace(0, 1, 5)
for x0 in np.arange(2.2, 9.6, 1.0):
    for sg in (1, -1):
        b.plot(x0 + 2.0 * u**0.75, 2.5 + sg * 1.95 * u**1.25, color=BLUE, lw=1.1)
for x0 in np.arange(1.0, 11.6, 1.05):
    b.plot([x0, x0 + 0.45], [4.65, 5], color=INK, lw=1); b.plot([x0, x0 + 0.45], [0.35, 0], color=INK, lw=1)
arrow(b, (4, -0.75), (4.5, 0), color=INK, lw=1.4)
b.text(6.2, -1.6, "growth", ha="center", fontsize=9)
b.text(6, 5.5, "joint face", ha="center", fontsize=9.5)
b.text(0.2, -1.0, "origin", color=RED, fontsize=9)
b.plot([0.95, 1.15], [-0.45, 2.3], color=RED, lw=0.7)
b.text(12.2, 2.35, "axis", color=BLUE, fontsize=9)
b.set(xlim=(-0.3, 13.6), ylim=(-2.3, 6.3))
# growth threshold
L = np.geomspace(0.003, 10, 12)
c.loglog(L, 1 / np.sqrt(np.pi * L), color=INK, lw=2)
c.set(xlabel="half-length of crack $a$ (m)", ylabel=r"needed $p-\sigma_3$ (MPa)", xticks=[0.01, 0.1, 1, 10], yticks=[0.1, 1, 10], ylim=(0.1, 12))
c.set_xticklabels(["0.01", "0.1", "1", "10"]); c.set_yticklabels(["0.1", "1", "10"]); c.minorticks_off()
c.text(0.35, 2.2, "grows", fontsize=9.5); c.text(0.006, 0.6, "does not\ngrow", fontsize=9.5)
fig.tight_layout()
save(fig)
