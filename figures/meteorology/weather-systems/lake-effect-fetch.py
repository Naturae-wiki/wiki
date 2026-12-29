import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, arrow, save

fig, (a, b) = plt.subplots(1, 2, figsize=(10, 3.8), width_ratios=[1.35, 1])
GREY = "#d9d4cc"
a.fill([0, 200, 200, 0], [0, 0, -0.35, -0.35], fc=BLUE, ec="none", alpha=0.55)
a.fill([-60, 0, 0, -60], [0, 0, -0.35, -0.35], fc="#b8ab97", ec="none")
a.fill([200, 215, 260, 290, 290, 200], [0, 0.05, 0.45, 0.5, -0.35, -0.35], fc="#b8ab97", ec="none")
x = np.linspace(0, 290, 30)
a.plot(np.r_[-60, x], np.r_[0.6, 0.6 + 1.7*np.minimum(x/220, 1)**0.8], color=INK, lw=1, ls="--")
for xc, base, top, w in ((80, 0.8, 1.15, 10), (120, 0.8, 1.45, 13), (165, 0.8, 1.75, 17), (222, 0.85, 2.15, 27)):
    t = np.linspace(0, 2*np.pi, 22)
    r = 1 + 0.06*np.sin(7*t)
    a.fill(xc + w*r*np.cos(t), (base + top)/2 + (top - base)/2*r*np.sin(t), fc=GREY, ec=INK, lw=0.9)
for xs in np.linspace(203, 245, 5):
    a.plot([xs, xs + 6], [0.88, 0.5], color=INK, ls=":", lw=1.2)
for xs in (30, 80, 130, 180):
    arrow(a, (xs, 0.04), (0, 0.5), color=RED, lw=1.8)
for y in (0.2, 0.45):
    arrow(a, (-55, y), (45, 0), color=BLUE, lw=2)
a.text(-57, 0.72, "cold, dry air", fontsize=9)
a.text(100, -0.18, "warmer lake", ha="center", va="center", fontsize=9, color="white")
a.text(20, 1.72, "capping inversion", fontsize=9, ha="left")
arrow(a, (60, 1.68), (12, -0.35), color=INK, lw=0.8)
a.text(252, 0.1, "snowbelt", ha="center", fontsize=9)
a.set(xlim=(-60, 290), ylim=(-0.35, 2.5), xlabel="distance across the lake (km)", ylabel="height (km)")
a.set_xticks([0, 100, 200])
a.set_yticks([0, 1, 2])
a.grid(False)

C, H, rho, dT, dq = 1.5e-3, 1500., 1.3, 15., 4.2e-3
x = np.linspace(0, 400, 12)
f = 1 - np.exp(-C*x*1e3/H)
b.plot(x, dT*f, color=RED)
b.plot(x, rho*H*dq*f, color=BLUE, ls="--")
b.text(265, 4.35, "warming (K)", color=RED, ha="right", fontsize=10)
b.text(235, 0.75, "water gained (kg/m$^2$)", color=BLUE, fontsize=10)
b.set(xlabel="fetch (km)", xlim=(0, 400), ylim=(0, 6), ylabel="change since the shore")
b.set_xticks([0, 200, 400])
b.set_yticks([0, 2, 4, 6])
fig.tight_layout()
save(fig)
