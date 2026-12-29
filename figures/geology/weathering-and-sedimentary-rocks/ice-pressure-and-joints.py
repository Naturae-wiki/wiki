import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

# Left: ice pressures. Confined water: melting curve of ice Ih (IAPWS form). Ice lens fed by water: rho_i L dT / T0.
dT = np.r_[0.075, 0.2, 0.5, 1, 1.5, np.linspace(2.5, 21.9, 12)]
th = (273.15 - dT) / 273.16
P = 611.657e-6 * (1 + 0.119539337e7 * (1 - th**3) + 0.808183159e5 * (1 - th**25.75)
                  + 0.33382686e4 * (1 - th**103.75))
lens = 917 * 3.34e5 / 273.15 / 1e6 * dT
fig, (ax, bx) = plt.subplots(1, 2, figsize=(10.4, 4.5), gridspec_kw=dict(width_ratios=[1, 1.15]))
ax.semilogy(-dT, P, color=RED)
ax.semilogy(-dT, lens, color=BLUE, ls="--")
ax.axhline(4, color=INK, lw=1.2, ls=":")
ax.text(-21.8, 4.35, "tensile strength of granite", va="bottom", fontsize=10)
ax.text(-15, 210, "water sealed in", color=RED, ha="center", va="bottom", fontsize=10)
ax.text(-13, 21, "ice lens fed\nby pore water", color=BLUE, ha="center", va="bottom", fontsize=10)
ax.set_xlim(-22, 0)
ax.set_ylim(1, 500)
ax.set_xticks([-20, -15, -10, -5, 0])
ax.set_yticks([1, 10, 100], ["1", "10", "100"])
ax.minorticks_off()
ax.set_xlabel("temperature (°C)")
ax.set_ylabel("ice pressure (MPa)")

# Right: sketch of a sheeted dome (left) and of a jointed cliff with talus (right).
x = np.linspace(-5, 5, 21)
top = lambda x: 4.2 - 0.13 * x**2
bx.fill_between(x, 0, top(x), color="#e6dcc8", lw=0)
bx.plot(x, top(x), color=INK, lw=2)
for d, w in ((0.18, 4.6), (0.42, 4.3), (0.78, 3.9), (1.3, 3.3), (2.05, 2.4)):
    s = np.linspace(-w, w, 15)
    bx.plot(s, 4.2 - d - 0.13 * s**2 * (1 - 0.13 * d), color=RED, lw=1.4)
bx.text(0, 4.95, "sheet joints under a dome", ha="center", fontsize=10)
bx.text(0, 1.0, "massive granite", ha="center", fontsize=10)
bx.fill([7.2, 12, 12, 7.2], [0, 0, 4.4, 4.4], color="#e6dcc8", lw=0)
bx.plot([7.2, 7.2, 12], [0, 4.4, 4.4], color=INK, lw=2)
for y in (0.9, 1.8, 2.7, 3.6):
    bx.plot([7.2, 12], [y, y], color=RED, lw=1.2)
for xx in (8.3, 9.5, 10.8):
    bx.plot([xx, xx], [0, 4.4], color=RED, lw=1.2)
bx.fill([4.9, 7.2, 7.2], [0, 0, 1.9], color="#cbbd9f", lw=0)
rng = np.random.default_rng(2)
for px, py, a in ((5.5, 0.15, 20), (6.0, 0.35, 60), (6.0, 0.05, 5), (6.5, 0.8, 30), (6.5, 0.3, 75), (6.85, 1.2, 10), (6.85, 0.65, 50), (6.9, 0.1, 25)):
    c, s = np.cos(np.radians(a)), np.sin(np.radians(a))
    q = np.array([[-.16, -.12], [.16, -.12], [.16, .12], [-.16, .12]]) @ np.array([[c, s], [-s, c]])
    bx.fill(q[:, 0] + px, q[:, 1] + py + 0.1, facecolor="white", edgecolor=INK, lw=0.8)
bx.text(9.6, 4.95, "jointed cliff", ha="center", fontsize=10)
bx.annotate("talus", xy=(6.35, 1.2), xytext=(5.75, 3.0), fontsize=10, ha="center", arrowprops=dict(arrowstyle="-", color=INK, lw=0.9))
bx.plot([-5, 12], [0, 0], color=INK, lw=1)
bx.set_xlim(-5.2, 12.1)
bx.set_ylim(-0.3, 5.5)
bare(bx)
fig.tight_layout()
save(fig)
