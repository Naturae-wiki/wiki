import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, OCHRE, arrow, bare, save

# Sample of the worked example: volume in cm^3, masses in g
V, M, MS, G = 200.0, 380.0, 316.0, 2.68
vs, vw = MS / G, M - MS
va = V - vs - vw
fig, (a, b) = plt.subplots(1, 2, figsize=(9.2, 4.2), gridspec_kw=dict(width_ratios=[1, 1.35]))
y = 0
for name, v, m, col in [("solids", vs, MS, OCHRE), ("water", vw, vw, BLUE), ("air", va, 0, "white")]:
    a.bar(0, v, bottom=y, width=1, color=col, alpha=0.35)
    a.bar(0, v, bottom=y, width=1, fill=False, edgecolor=INK, lw=1.4)
    a.text(0, y + v / 2, name, ha="center", va="center")
    a.text(-0.58, y + v / 2, f"{v:.1f}", ha="right", va="center")
    a.text(0.58, y + v / 2, f"{m:.0f}", ha="left", va="center")
    y += v
a.text(-0.58, 209, "volume (cm³)", ha="right")
a.text(0.58, 209, "mass (g)", ha="left")
a.set(xlim=(-1.6, 1.5), ylim=(-3, 222))
a.axis("off")

d1, p1 = [0.063, 0.125, 0.25, 0.5, 1, 2, 4, 8], [4, 10, 22, 46, 70, 90, 98, 100]
d2, p2 = [0.063, 0.125, 0.25, 0.5, 1], [0, 2, 10, 90, 100]
b.semilogx(d1, p1, "-o", color=RED, ms=4)
b.semilogx(d2, p2, "--s", color=BLUE, ms=4)
b.text(2.4, 80, "well graded", color=RED)
b.text(0.40, 85, "uniform", color=BLUE, ha="right")
for y0 in (10, 60):
    b.axhline(y0, color=INK, lw=0.7, ls=":")
for x in (0.002, 0.063, 2):
    b.axvline(x, color=INK, lw=0.8)
for x, s in ((0.0011, "clay"), (0.0112, "silt"), (0.355, "sand"), (11.2, "gravel")):
    b.text(x, 104, s, ha="center")
b.set(xlim=(0.0006, 63), ylim=(0, 102), xlabel="grain size (mm)", ylabel="mass finer (%)")
b.set_xticks([0.001, 0.01, 0.1, 1, 10], ["0.001", "0.01", "0.1", "1", "10"])
b.minorticks_off()
for d, p, n in ((d1, p1, "well"), (d2, p2, "uniform")):
    q = [10 ** np.interp(k, p, np.log10(d)) for k in (10, 30, 60)]
    print(n, q, "Cu", q[2] / q[0], "Cc", q[1] ** 2 / q[0] / q[2])
fig.tight_layout()
save(fig)
