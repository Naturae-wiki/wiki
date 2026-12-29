"""Feedback loop, open- and closed-loop gain, and phase of a three-pole amplifier."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, OCHRE, save

fig = plt.figure(figsize=(9, 8), layout="constrained")
gs = fig.add_gridspec(3, 1, height_ratios=[0.75, 1.5, 1])
ax = fig.add_subplot(gs[0]); bx = fig.add_subplot(gs[1]); cx = fig.add_subplot(gs[2], sharex=bx)
ar = dict(arrowstyle="-|>", color=INK, lw=1.6, shrinkA=0, shrinkB=0)
go = lambda a, b: ax.annotate("", xy=b, xytext=a, arrowprops=ar)
ax.add_patch(plt.Circle((2, 2), 0.25, fill=False, ec=INK, lw=1.6))
ax.add_patch(plt.Rectangle((3.6, 1.6), 1.3, 0.8, fill=False, ec=BLUE, lw=1.8)); ax.text(4.25, 2, "$A$", color=BLUE, ha="center", va="center", fontsize=14)
ax.add_patch(plt.Rectangle((3.6, 0.3), 1.3, 0.8, fill=False, ec=RED, lw=1.8)); ax.text(4.25, 0.7, "$b$", color=RED, ha="center", va="center", fontsize=14)
go((0.6, 2), (1.75, 2)); go((2.25, 2), (3.6, 2)); go((4.9, 2), (7.6, 2)); go((6.3, 0.7), (4.9, 0.7)); go((2, 0.7), (2, 1.75))
ax.plot([6.3, 6.3], [2, 0.7], color=INK, lw=1.6); ax.plot([3.6, 2], [0.7, 0.7], color=INK, lw=1.6); ax.plot(6.3, 2, "o", color=INK, ms=5)
ax.text(1.55, 2.2, "+", ha="center", fontsize=12); ax.text(1.8, 1.45, "$-$", ha="center", fontsize=12)
ax.text(0.5, 2, r"$v_\mathrm{in}$", ha="right", va="center", fontsize=12); ax.text(2.9, 2.15, "$v_e$", ha="center", fontsize=12)
ax.text(7.7, 2, r"$v_\mathrm{out}$", va="center", fontsize=12); ax.text(2.8, 0.85, r"$b\,v_\mathrm{out}$", ha="center", fontsize=12)
ax.set(xlim=(-0.4, 8.6), ylim=(0.2, 2.6)); ax.set_aspect("equal"); ax.axis("off")

f = np.unique(np.r_[1e3, 1e5, np.logspace(5.4, 6.3, 12), np.logspace(6.36, 6.6, 21), np.logspace(6.7, 7.6, 6)])
k = np.logspace(3, 7.6, 32)
gain = lambda x: 1e4 / ((1 + 1j * x / 1e4) * (1 + 1j * x / 1e6) * (1 + 1j * x / 1e7))
A = gain(f)
bx.semilogx(k, 20 * np.log10(abs(gain(k))), color=INK, lw=2); bx.text(1.3e4, 80, "$|A|$", va="bottom")
for b, c, ls in ((0.01, BLUE, "--"), (0.1, RED, "-.")):
    bx.semilogx(f, 20 * np.log10(abs(A / (1 + b * A))), color=c, ls=ls, lw=2)
bx.text(1.2e3, 43, "b = 0.01", color=BLUE); bx.text(1.2e3, 23, "b = 0.1", color=RED)
bx.set(ylabel="gain (dB)", xlim=(1e3, 4e7), ylim=(-30, 92)); bx.set_yticks([0, 40, 80])
cx.semilogx(k, np.degrees(np.unwrap(np.angle(gain(k)))), color=INK, lw=2); cx.axhline(-180, color=INK, lw=1, ls=":")
for x, c, ls, m, s in ((7.844e5, BLUE, "--", "o", "48°"), (3.0145e6, RED, "-.", "s", "1.8°")):
    p = -sum(np.degrees(np.arctan(x / q)) for q in (1e4, 1e6, 1e7))
    for q in (bx, cx):
        q.axvline(x, color=c, lw=1, ls=ls)
    cx.plot(x, p, m, color=c, ms=7); cx.text(x * (0.85 if m == "o" else 1.2), p + (-6 if m == "o" else 16), s, color=c, ha="right" if m == "o" else "left", va="center")
cx.set(xlabel="frequency (Hz)", ylabel="phase (°)", ylim=(-280, 5)); cx.set_yticks([-180, -90, 0])
cx.set_xticks([1e3, 1e4, 1e5, 1e6, 1e7], ["1 k", "", "100 k", "", "10 M"]); cx.minorticks_off(); bx.minorticks_off(); bx.tick_params(labelbottom=False)
save(fig)
