"""Left: load torque and motor torque over a cycle, with the speed below. Right: forces on a rim element."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, OCHRE, arrow, bare, save

W, wm, Cs = 6000.0, 2*np.pi*4, 0.10
Tm = W/(2*np.pi)
I = W*5/6/(Cs*wm**2)
fig = plt.figure(figsize=(9.6, 4.6))
g = fig.add_gridspec(2, 2, width_ratios=[1.5, 1], hspace=0.18, wspace=0.12)
ax, bx, cx = fig.add_subplot(g[0, 0]), fig.add_subplot(g[1, 0]), fig.add_subplot(g[:, 1])
x = [0, 150, 150, 210, 210, 360]
ax.plot(x, [0, 0, 6*Tm/1e3, 6*Tm/1e3, 0, 0], color=RED)
ax.axhline(Tm/1e3, color=BLUE, ls="--")
ax.fill_between([150, 210], Tm/1e3, 6*Tm/1e3, color=RED, alpha=0.2, lw=0)
ax.text(218, 3.4, r"area $\Delta E$", fontsize=12)
ax.text(8, 1.3, "motor", color=BLUE, fontsize=12)
ax.text(100, 4.6, "load", color=RED, fontsize=12)
ax.set_ylabel(r"torque (kN$\,$m)")
ax.set_ylim(-0.3, 6.5)
th = np.linspace(0, 360, 121)
dE = np.where(th < 150, Tm*np.radians(th), np.where(th < 210, Tm*np.radians(150) - 5*Tm*np.radians(th - 150),
              Tm*np.radians(th - 360)))
wmax = wm*(1 + Cs/2)
w = np.sqrt(wmax**2 + 2*(dE - dE.max())/I)
bx.plot(th, w*30/np.pi, color=INK)
bx.axhline(240, color=INK, lw=0.8, ls=":")
bx.set_ylabel("speed (rpm)")
bx.set_xlabel("shaft angle (degrees)")
for q in (ax, bx):
    q.set_xlim(0, 360)
    q.set_xticks([0, 60, 120, 150, 210, 240, 300, 360] if 0 else [0, 90, 150, 210, 270, 360])
ax.set_xticklabels([])
h = np.radians(24)
t = np.linspace(np.pi/2 - h, np.pi/2 + h, 20)
full = np.linspace(np.pi/2 - 2.0*h, np.pi/2 + 2.0*h, 40)
for r in (2.85, 3.15):
    cx.plot(r*np.cos(full), r*np.sin(full), color=INK, lw=0.7, ls=":")
cx.fill(np.r_[3.15*np.cos(t), 2.85*np.cos(t[::-1])], np.r_[3.15*np.sin(t), 2.85*np.sin(t[::-1])],
        color=BLUE, alpha=0.3, ec=INK, lw=1.5)
for s in (1, -1):
    e = np.array([s*np.sin(h), np.cos(h)])*3
    cx.plot([0, e[0]*0.95], [0, e[1]*0.95], color=INK, lw=0.8)
    arrow(cx, e, (s*1.1*np.cos(h), -1.1*np.sin(h)), color=RED)
    cx.text(e[0] + s*1.25, e[1] - 0.8, r"$\sigma S$", fontsize=14, color=RED, ha="center")
q = np.linspace(np.pi/2 - h, np.pi/2 + h, 15)
cx.plot(0.9*np.cos(q), 0.9*np.sin(q), color=INK, lw=1)
cx.text(0, 1.05, r"$\mathrm{d}\theta$", fontsize=13, ha="center")
cx.text(-1.05, 1.45, "$r$", fontsize=14)
arrow(cx, (0, 2.75), (0, -0.9), color=OCHRE)
cx.text(0.12, 2.1, "$a$", fontsize=14)
cx.plot(0, 0, "o", color=INK, ms=5)
cx.set_xlim(-2.9, 2.9)
cx.set_ylim(-0.3, 3.7)
bare(cx)
save(fig)
