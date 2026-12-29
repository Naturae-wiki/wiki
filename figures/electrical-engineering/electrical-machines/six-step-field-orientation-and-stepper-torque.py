"""Six-step commutation, rotor-frame phasors and stepper torque curves."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig = plt.figure(figsize=(8.4, 7))
gs = fig.add_gridspec(2, 2, height_ratios=[1.15, 1], width_ratios=[1.35, 1], hspace=.38, wspace=.15)
ax = fig.add_subplot(gs[0, 0])
xe = np.array([0, 30, 150, 210, 330, 360]); ye = np.array([0, 1, 1, -1, -1, 0])
for k, (nm, c) in enumerate(zip("abc", (RED, BLUE, GREEN))):
    off = -2.8 * k; ph = 120 * k
    x = np.unique(np.concatenate([[0, 360], (xe[1:-1] + ph) % 360])); y = np.interp((x - ph) % 360, xe, ye)
    ax.plot(x, y + off, color=c, lw=1.8)
    g = np.arange(0, 361, 1); q = (g - ph) % 360
    cur = np.where((q >= 30) & (q < 150), .6, np.where((q >= 210) & (q < 330), -.6, 0))
    keep = np.r_[True, (np.diff(cur) != 0) | (np.r_[np.diff(cur)[1:], 1] != 0)]
    ax.plot(g[keep], cur[keep] + off, color=INK, lw=1.3, ls="--"); ax.text(-12, off, nm, ha="right", va="center", color=c, fontsize=12)
    ax.axhline(off, color=INK, lw=.5)
ax.vlines(range(30, 360, 60), -7, 1.5, color=INK, lw=.5, ls=":")
ax.set_xlim(0, 360); ax.set_ylim(-7, 1.5); ax.set_xticks([30, 90, 150, 210, 270, 330]); ax.set_yticks([]); ax.grid(False)
ax.set_xlabel("electrical angle (°)"); ax.set_title("Six-step", fontsize=10)

b = fig.add_subplot(gs[0, 1]); th = np.radians(25)
d, q = np.array([np.cos(th), np.sin(th)]), np.array([-np.sin(th), np.cos(th)])
k = .16
arrow(b, (0, 0), 2.1 * d, color=GREEN, lw=2.5); b.text(*(2.1 * d + [.08, .05]), "λ, d axis", color=GREEN)
E = 12.566 * k * q; VR = .5 * k * q; X = -1.2566 * k * d
arrow(b, (0, 0), E, color=BLUE); arrow(b, (0, 0), 1.15 * q, color=RED, lw=3)
b.text(*(1.0 * q + [-.12, -.05]), "iq", color=RED, ha="right"); b.text(*(.8 * E + [.12, 0]), "back-EMF", color=BLUE)
b.plot(*zip([0, 0], 2.7 * q), color=INK, lw=.6, ls=":"); b.text(*(2.75 * q), "q axis", ha="center")
arrow(b, (0, 0), E + VR + X, color=INK, lw=1.4); b.text(*(E + VR + X + [-.08, 0]), "v", ha="right")
b.plot([0, .9], [0, 0], color=INK, lw=.8); t = np.linspace(0, th, 12); b.plot(.7 * np.cos(t), .7 * np.sin(t), color=INK, lw=.8)
b.text(.78, .1, "θe"); b.set_xlim(-1.9, 2.9); b.set_ylim(-.2, 2.8); bare(b); b.set_title("Field-oriented", fontsize=10)

c = fig.add_subplot(gs[1, :]); x = np.linspace(-1.8, 7.2, 41)
for n, (co, ls) in enumerate([(INK, "-"), (RED, "--"), (BLUE, "-.")]):
    c.plot(x, .4 * np.sin(np.radians(90 * n - 50 * x)), color=co, ls=ls, lw=1.8); c.plot(1.8 * n, 0, "o", color=co, ms=6)
    c.text(1.8 * n - 1.75 if n == 0 else 1.8 * n - 1.8, .43, f"step {n}", color=co, fontsize=9, ha="left" if n == 0 else "center")
    c.plot(1.8 * n - .2896, .1, "s", color=co, ms=6)
c.axhline(0, color=INK, lw=.7); c.axhline(.1, color=OCHRE, lw=1.2, ls=":"); c.text(4.35, .12, "load torque", color=OCHRE, fontsize=9)
c.set_xlim(-1.8, 7.2); c.set_ylim(-.45, .52); c.set_xticks([0, 1.8, 3.6, 5.4, 7.2], ["0", "1.8", "3.6", "5.4", "7.2"]); c.set_yticks([-.4, 0, .4], ["-0.4", "0", "0.4"])
c.set_xlabel("rotor angle (°)"); c.set_ylabel("torque (N m)")
save(fig)
