"""High-frequency circuit of the common-emitter stage and its gain from 1 Hz to 1 GHz for two loads."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, OCHRE, save

fig, (ax, bx) = plt.subplots(2, 1, figsize=(9, 6.8), layout="constrained", gridspec_kw=dict(height_ratios=[1, 1.7]))
seg = []
w = lambda *p: seg.extend([*p, (np.nan, np.nan)])


def cap_v(x, s):
    w((x, 2), (x, 1.1)); w((x, 0.95), (x, 0)); w((x - 0.2, 1.1), (x + 0.2, 1.1)); w((x - 0.2, 0.95), (x + 0.2, 0.95)); ax.text(x + 0.27, 1.02, s, va="center", fontsize=12)


ax.add_patch(plt.Circle((0, 1), 0.3, fill=False, ec=BLUE, lw=1.6)); w((0, 0), (0, 0.7)); w((0, 1.3), (0, 2), (0.7, 2))
ax.text(-0.42, 1, r"$v_\mathrm{Th}$", color=BLUE, ha="right", va="center", fontsize=12)
w((0.7, 1.87), (1.5, 1.87), (1.5, 2.13), (0.7, 2.13), (0.7, 1.87)); ax.text(1.1, 2.25, "$R_1$", ha="center", fontsize=12)
w((1.5, 2), (3.7, 2)); cap_v(2.4, r"$C_\pi$"); w((3.7, 1.8), (3.7, 2.2)); w((3.85, 1.8), (3.85, 2.2)); ax.text(3.78, 2.32, r"$C_\mu$", ha="center", fontsize=12)
w((3.85, 2), (7.6, 2)); w((0, 0), (7.6, 0))
w((5.1, 2), (5.1, 1.35), (4.8, 1), (5.1, 0.65), (5.4, 1), (5.1, 1.35)); w((5.1, 0.65), (5.1, 0))
ax.annotate("", xy=(5.1, 0.72), xytext=(5.1, 1.3), arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.4)); ax.text(4.72, 1, "$g_mv_b$", ha="right", va="center", fontsize=12)
w((6.4, 2), (6.4, 1.4)); w((6.4, 0.6), (6.4, 0)); w((6.27, 0.6), (6.53, 0.6), (6.53, 1.4), (6.27, 1.4), (6.27, 0.6)); ax.text(6.63, 1, "$R_2$", va="center", fontsize=12)
ax.plot([3.2], [2], "o", color=INK, ms=4); ax.text(3.2, 2.15, "$v_b$", ha="center", fontsize=12)
ax.plot(7.6, 2, "o", mfc="white", mec=RED, ms=6, mew=1.6, zorder=5); ax.text(7.75, 2, r"$v_\mathrm{out}$", color=RED, va="center", fontsize=12)
ax.plot(*zip(*seg), color=INK, lw=1.4); ax.set(xlim=(-1.2, 8.4), ylim=(-0.1, 2.7)); ax.set_aspect("equal"); ax.axis("off")

gm = 1.28633e-3 / 0.025852; rp = 100 / gm; ro = 81359.0; RC, RE, RB, RS = 4700.0, 1000.0, 470e3 / 57, 1000.0; Cp, Cm = 30e-12, 3e-12
par = lambda *r: 1 / sum(1 / x for x in r)


def gain(f, RL):
    """Full stage: 10 uF coupling at input and output, 100 uF emitter bypass, C_pi, C_mu. Nodal analysis (base, emitter, collector, load)."""
    out = []
    for x in np.atleast_1d(f):
        s = 2j * np.pi * x
        ys = 1 / (RS + 1 / (s * 1e-5)); yp = 1 / rp + s * Cp; ye = 1 / RE + s * 1e-4; yl = s * 1e-5
        M = np.array([[ys + 1 / RB + yp + s * Cm, -yp, -s * Cm, 0],
                      [-yp - gm, yp + gm + ye + 1 / ro, -1 / ro, 0],
                      [gm - s * Cm, -gm - 1 / ro, 1 / RC + 1 / ro + s * Cm + yl, -yl],
                      [0, 0, -yl, yl + 1 / RL]])
        out.append(np.linalg.solve(M, [ys, 0, 0, 0])[3])
    return np.array(out)


f = np.logspace(0, 9, 43)
for RL, c, ls, y in ((1e4, BLUE, "-", 41.5), (1e3, RED, "--", 30)):
    bx.semilogx(f, 20 * np.log10(abs(gain(f, RL))), color=c, ls=ls, lw=2)
    bx.text(3e3, y, r"$R_L = %d$ k$\Omega$" % (RL / 1e3), color=c, ha="center", fontsize=11)
bx.axvspan(1, 57, color=INK, alpha=0.06, lw=0); bx.axvspan(5.089e5, 1e9, color=INK, alpha=0.06, lw=0)
for x, s in ((8, "coupling"), (3e3, "midband"), (2.5e7, "transistor")):
    bx.text(x, -26, s, ha="center", va="center", fontsize=10)
bx.set(xlabel="frequency (Hz)", ylabel="overall gain (dB)", xlim=(1, 1e9), ylim=(-35, 48))
bx.set_xticks([1, 1e2, 1e4, 1e6, 1e8], ["1", "100", "10 k", "1 M", "100 M"]); bx.minorticks_off(); bx.set_yticks([-20, 0, 20, 40])
if __name__ == "__main__":
    from scipy.optimize import brentq
    for RL in (1e4, 1e3):
        m = abs(gain(5e3, RL))[0]; g = lambda x: abs(gain(x, RL))[0] - m / 2 ** 0.5
        print(RL, m, "low", brentq(g, 5, 5e3), "high", brentq(g, 5e3, 1e8), "at 1 Hz", abs(gain(1, RL)), "1e7,1e8:", abs(gain([1e7, 1e8], RL)))
save(fig)
