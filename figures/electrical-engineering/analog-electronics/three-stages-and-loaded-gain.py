"""Signal circuits of the three single-transistor stages, and their overall gain against the load."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, OCHRE, save

fig = plt.figure(figsize=(10.5, 6.2), layout="constrained")
gs = fig.add_gridspec(2, 3, height_ratios=[1, 1.25])


def draw(ax, kind, title):
    seg = []                     # all wires of a panel become one path
    w = lambda *p: seg.extend([*p, (np.nan, np.nan)])
    gnd = lambda x, y: (w((x, y), (x, y - 0.15)), w((x - 0.25, y - 0.15), (x + 0.25, y - 0.15)), w((x - 0.13, y - 0.27), (x + 0.13, y - 0.27)))

    def res(x, y, s):            # resistor hanging from (x, y) to signal ground
        w((x, y), (x, y - 0.3)); w((x, y - 1.1), (x, y - 1.3)); gnd(x, y - 1.3)
        w((x - 0.13, y - 1.1), (x + 0.13, y - 1.1), (x + 0.13, y - 0.3), (x - 0.13, y - 0.3), (x - 0.13, y - 1.1))
        ax.text(x + 0.22, y - 0.7, s, va="center", fontsize=9)

    def port(x, y, s, col, side):
        ax.plot(x, y, "o", mfc="white", mec=col, ms=6, mew=1.6, zorder=5)
        ax.text(x + 0.14 * side, y, s, color=col, ha="left" if side > 0 else "right", va="center", fontsize=11)
    ax.plot([1.5, 1.5], [1.65, 2.35], color=INK, lw=3)
    w((1.5, 2.15), (1.9, 2.45), (1.9, 2.8)); w((1.9, 1.55), (1.9, 1.2))
    ax.annotate("", xy=(1.9, 1.55), xytext=(1.5, 1.85), arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.4, shrinkA=0, shrinkB=0))
    w((1.0, 2), (1.5, 2))
    if kind in "eb":
        w((1.9, 2.8), (3.7, 2.8)); res(2.9, 2.8, r"$R_C\parallel R_L$"); port(3.7, 2.8, "out", RED, 1)
    if kind == "e":
        port(1.0, 2, "in", BLUE, -1); gnd(1.9, 1.2)
    if kind == "c":
        port(1.0, 2, "in", BLUE, -1); w((1.9, 2.8), (2.4, 2.8), (2.4, 2.65)); gnd(2.4, 2.65)
        w((1.9, 1.2), (3.7, 1.2)); res(2.9, 1.2, r"$R_E\parallel R_L$"); port(3.7, 1.2, "out", RED, 1)
    if kind == "b":
        w((1.0, 2), (1.0, 1.8)); gnd(1.0, 1.8)
        w((0.6, 1.2), (1.9, 1.2)); port(0.6, 1.2, "in", BLUE, -1); res(1.9, 1.2, "$R_E$")
    ax.plot(*zip(*seg), color=INK, lw=1.4)
    ax.set(xlim=(0, 4.6), ylim=(-0.5, 3.05)); ax.set_aspect("equal"); ax.axis("off"); ax.set_title(title, fontsize=10)


for i, (k, s) in enumerate((("e", "common emitter"), ("c", "common collector"), ("b", "common base"))):
    draw(fig.add_subplot(gs[0, i]), k, s)

IC, VT, b, ro = 1.28633e-3, 0.025852, 100, 81359.0
gm = IC / VT; rp = b / gm; RC, RE, RB, RS = 4700.0, 1000.0, 470e3 / 57, 1000.0
par = lambda *r: 1 / sum(1 / x for x in r)
RL = np.logspace(1, 5, 17)
R = par(RC, ro, RL); rin = par(RB, rp); ce = gm * R * rin / (rin + RS)
R = par(RE, ro, RL); A = (b + 1) * R / (rp + (b + 1) * R); rin = par(RB, rp + (b + 1) * R); cc = A * rin / (rin + RS)
# common base with r_o: collector node equation, then current balance at the emitter
R = par(RC, RL); A = (gm + 1 / ro) / (1 / ro + 1 / R); yin = 1 / RE + 1 / rp + A / R; cb = A / (1 + RS * yin)
ax = fig.add_subplot(gs[1, :])
for y, col, ls, s, x, dy in ((ce, BLUE, "-", "common emitter", 9e2, 2.0), (cc, RED, "--", "common collector", 1.2e4, 0.35), (cb, OCHRE, "-.", "common base", 1.2e4, 1.7)):
    ax.loglog(RL, y, color=col, ls=ls, lw=2)
    ax.text(x, np.interp(x, RL, y) * dy, s, color=col, ha="right" if s[7] == "e" else "left", fontsize=10)
ax.axhline(1, color=INK, lw=0.8, ls=":")
ax.set(xlabel=r"load resistance $R_L$ ($\Omega$)", ylabel="overall gain (size)", xlim=(10, 1e5), ylim=(0.005, 300))
ax.set_yticks([0.01, 0.1, 1, 10, 100], ["0.01", "0.1", "1", "10", "100"]); ax.set_xticks([10, 100, 1e3, 1e4, 1e5], ["10", "100", "1 k", "10 k", "100 k"]); ax.minorticks_off()
if __name__ == "__main__":
    print([float(np.exp(np.interp(np.log(r), np.log(RL), np.log(y)))) for r in (1e2, 1e3, 1e4) for y in (ce, cc, cb)])
save(fig)
