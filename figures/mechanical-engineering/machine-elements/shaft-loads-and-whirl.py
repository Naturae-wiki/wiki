import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

# Left: stepped shaft (mm) with bending moment and torque; right: whirl of a disc with offset centre of mass.
T = 30e3 / (1500 * 2 * np.pi / 60)
F = 2 * T / 0.12 / np.cos(np.radians(20))
M = F * 0.4 / 4
fig = plt.figure(figsize=(9, 4.9))
gs = fig.add_gridspec(3, 2, width_ratios=[1.25, 1], height_ratios=[1.7, 1, 0.8], hspace=0.35, wspace=0.28)
a = fig.add_subplot(gs[0, 0]); b = fig.add_subplot(gs[1, 0], sharex=a); c = fig.add_subplot(gs[2, 0], sharex=a)
d = fig.add_subplot(gs[:, 1])
for x0, x1, D in [(-60, 160, 40), (160, 240, 45), (240, 415, 40)]:
    a.fill([x0, x1, x1, x0], [-D/2, -D/2, D/2, D/2], fc="#ddd6cc", ec=INK, lw=1.2)
for s in (1, -1):
    a.fill([180, 220, 220, 180], [s*22.5, s*22.5, s*60, s*60], fc="white", ec=INK, lw=1)
    for x in (0, 400):
        a.fill([x-9, x+9, x+9, x-9], [s*20, s*20, s*42, s*42], fc=BLUE, ec=INK, alpha=0.6, lw=1)
a.plot([-60, 415], [0, 0], color=INK, lw=0.7, ls="-.")
a.annotate("shoulder", (160, 21), (85, 55), ha="center", arrowprops=dict(arrowstyle="->", color=INK))
a.text(0, -62, "bearing", ha="center")
a.text(175, 68, "gear, keyed", ha="left"); a.text(-62, 25, "$T$ in", ha="left")
a.set_ylim(-72, 82); a.set_xlim(-65, 430); a.set_aspect("equal", adjustable="box"); a.axis("off")
b.fill_between([0, 200, 400], [0, M, 0], color=RED, alpha=0.2); b.plot([-60, 0, 200, 400, 415], [0, 0, M, 0, 0], color=RED)
b.plot([160, 200], [M*0.8, M], "o", color=RED, ms=4)
b.text(150, M*0.8, "271", ha="right"); b.text(211, M*0.97, "339", ha="left")
b.set_ylabel("$M$"); b.set_ylim(0, 400); b.set_yticks([0, 300]); b.tick_params(labelbottom=False)
c.fill_between([-60, 200], [T, T], color=BLUE, alpha=0.2); c.plot([-60, 200, 200, 415], [T, T, 0, 0], color=BLUE)
c.text(70, T*0.4, "191", ha="center"); c.set_ylabel("$T$"); c.set_ylim(0, 240); c.set_yticks([0, 200])
c.set_xticks([0, 400]); c.set_xlabel("$x$ (mm)")
u = np.linspace(0, 0.905, 28); d.plot(u, u**2/(1-u**2), color=INK)
u = 1 + np.geomspace(0.12, 2, 30); d.plot(u, u**2/(u**2-1), color=INK)
d.axvline(1, color=RED, ls="--", lw=1); d.axhline(1, color=BLUE, ls=":", lw=1.3)
d.plot([1.5], [1.8], "o", color=INK, ms=5); d.text(1.57, 1.85, "example, 1.8")
d.text(0.82, 4.65, "critical", color=RED, ha="right"); d.text(2.98, 0.72, "$|r| = e$", color=BLUE, ha="right")
d.set_xlim(0, 3); d.set_ylim(0, 5); d.set_xticks([0, 1, 3]); d.set_yticks([0, 1, 3, 5])
d.set_xlabel(r"speed ratio $\omega/\omega_\mathrm{c}$"); d.set_ylabel("$|r|/e$")
save(fig)
