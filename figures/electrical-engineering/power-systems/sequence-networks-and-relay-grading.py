"""Sequence networks for an earth fault, their phasors, and graded relay curves."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig = plt.figure(figsize=(8.4, 7)); g = fig.add_gridspec(2, 2, height_ratios=[1, 2], width_ratios=[1, 1.15], hspace=.12, wspace=.3)
a = fig.add_subplot(g[0, :])
W = []
L = lambda *p: W.extend([*p, (np.nan, np.nan)])
for k, (nm, z) in enumerate([("positive", "Z1 = j0.14"), ("negative", "Z2 = j0.14"), ("zero", "Z0 = j0.12")]):
    x = 3 * k
    a.add_patch(plt.Rectangle((x + .9, .85), .9, .3, fill=False, ec=INK, lw=1.5)); a.text(x + 1.35, 1.28, z, ha="center", fontsize=9)
    a.text(x + 1.35, .4, nm, ha="center", fontsize=9, color=BLUE)
    L((x + 1.8, 1), (x + 2.3, 1)); a.plot(x + 2.3, 1, "o", color=RED, ms=4)
    if k == 0:
        a.add_patch(plt.Circle((.1, 1), .26, fill=False, ec=INK, lw=1.5)); a.text(.1, 1, "E", ha="center", va="center"); L((.36, 1), (.9, 1)); L((-.16, 1), (-.5, 1), (-.5, -.3))
    else: L((x - .7, 1), (x + .9, 1))
L((8.3, 1), (8.7, 1), (8.7, .75)); a.add_patch(plt.Rectangle((8.57, .05), .26, .7, fill=False, ec=INK, lw=1.5)); a.text(8.95, .4, "3Zf", va="center")
L((8.7, .05), (8.7, -.3), (-.5, -.3)); arrow(a, (4.6, -.3), (-.6, 0), color=RED); a.text(4.3, -.18, "I1 = I2 = I0", ha="center", color=RED, fontsize=9)
a.plot(*zip(*W), color=INK, lw=1.4)
a.set_xlim(-.8, 9.6); a.set_ylim(-.5, 1.6); bare(a)

b = fig.add_subplot(g[1, 0]); r = 3; op = np.exp(2j * np.pi / 3)
for j, (nm, y0) in enumerate(zip("abc", (0, -3, -9.8))):
    b.text(-3.6, y0, nm, ha="right", va="center")
    v = [r * op**(-j), r * op**j, r + 0j]; pts = np.concatenate([[0], np.cumsum(v)]); mid = pts[:3].mean()
    for s, (c, ls) in enumerate([(BLUE, "-"), (OCHRE, "--"), (GREEN, ":")]):
        p, q = pts[s], pts[s + 1]; m = (p + q) / 2
        b.annotate("", xy=(q.real, y0 + q.imag), xytext=(p.real, y0 + p.imag), arrowprops=dict(arrowstyle="-|>", color=c, lw=2, ls=ls, shrinkA=0, shrinkB=0))
        n = -.7j if j == 0 else .7 * (m - mid) / abs(m - mid)
        b.text(m.real + n.real, y0 + m.imag + n.imag, "120"[s], color=c, ha="center", va="center", fontsize=10)
b.text(.6, -4.2, "sum 0", va="center", fontsize=9); b.text(.6, -8.6, "sum 0", va="center", fontsize=9); b.text(4.5, .9, "sum 7.5 p.u.", ha="center", fontsize=9)
b.set_xlim(-4.4, 9.3); b.set_ylim(-10.9, 1.8); bare(b)

c = fig.add_subplot(g[1, 1]); f = lambda I, Is, T: .14 * T / ((I / Is)**.02 - 1)
IA, IB = np.geomspace(.52, 8.248, 25), np.geomspace(.26, 3.666, 25)
c.loglog(IA, f(IA, .4, .175), color=BLUE, lw=2); c.loglog(IB, f(IB, .2, .1), color=RED, lw=2, ls="--")
c.axvline(3.666, color=INK, lw=.8, ls=":"); c.axvline(8.248, color=INK, lw=.8, ls=":")
ta, tb = f(3.666, .4, .175), f(3.666, .2, .1); print(ta, tb, ta - tb, f(8.248, .4, .175))
c.annotate("", xy=(3.666, ta), xytext=(3.666, tb), arrowprops=dict(arrowstyle="<->", color=INK)); c.text(3.4, .335, "0.31 s", ha="right", fontsize=9)
c.text(1.05, 1.5, "relay A", color=BLUE, fontsize=9); c.text(.24, .42, "relay B", color=RED, fontsize=9)
c.text(3.55, 4.6, "fault\nat B", ha="right", va="center", fontsize=9); c.text(8, 4.6, "fault\nat A", ha="right", va="center", fontsize=9)
c.set_xlim(.2, 10); c.set_ylim(.15, 7); c.set_xticks([.2, .5, 1, 2, 5, 10], ["0.2", "0.5", "1", "2", "5", "10"]); c.set_yticks([.2, .5, 1, 2, 5], ["0.2", "0.5", "1", "2", "5"]); c.minorticks_off()
c.set_xlabel("fault current (kA)"); c.set_ylabel("operating time (s)")
save(fig)
