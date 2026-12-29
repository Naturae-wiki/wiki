import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, arrow, save

fig, (a, b) = plt.subplots(1, 2, figsize=(10, 4), width_ratios=[1.45, 1])
GREY = "#d9d4cc"
for s in (1, -1):
    a.fill(s*np.array([22, 40, 60, 95, 330, 330, 120, 75, 55, 42]),
           [0.6, 0.6, 5, 11, 12.6, 14.4, 15.2, 14.6, 9, 4], fc=GREY, ec="none")
    for x, h in ((145, 9), (280, 6.5)):
        a.fill(s*np.array([x - 13, x + 13, x + 17, x - 9]), [0.8, 0.8, h, h], fc=GREY, ec="none")
        a.plot([s*x, s*x], [0.7, 0.1], color=INK, lw=1, ls=":")
    arrow(a, (s*320, 0.45), (-s*265, 0), color=BLUE, lw=2)
    arrow(a, (s*36, 1.2), (s*44, 11), color=RED, lw=2.2)
    arrow(a, (s*110, 13.6), (s*200, 0), color=RED, lw=2.2)
arrow(a, (0, 12.5), (0, -8.5), color=INK, lw=1.6, linestyle="--")
a.text(0, 13, "eye", ha="center", fontsize=9)
a.text(0, 16, "eyewall", ha="center", fontsize=9)
arrow(a, (-34, 15.9), (-26, -3.3), color=INK, lw=0.8)
arrow(a, (34, 15.9), (26, -3.3), color=INK, lw=0.8)
a.text(212, 9.1, "rainbands", ha="center", fontsize=9)
a.text(212, 15.3, "outflow", ha="center", fontsize=9)
a.text(212, 1.2, "inflow", ha="center", fontsize=9, color=BLUE)
a.set(xlim=(-340, 340), ylim=(0, 17), xlabel="radius (km)", ylabel="height (km)")
a.set_xticks([-300, -150, 0, 150, 300], ["300", "150", "0", "150", "300"])
a.set_yticks([0, 5, 10, 15])
a.grid(False)

rho, C, dk, Ts, To = 1.15, 1.2e-3, 14700., 300., 200.
v = np.linspace(0, 105, 22)
D = rho*C*v**3
W = (Ts - To)/Ts*(rho*C*v*dk + D)
vp = np.sqrt((Ts - To)/To*dk)
b.plot(v, W, color=RED, label="work")
b.plot(v, D, color=BLUE, ls="--", label="friction")
b.plot(vp, rho*C*vp**3, "o", color=INK)
b.annotate(f"$v_p$ = {vp:.0f} m/s", (vp, rho*C*vp**3), (38, 1120), fontsize=10, arrowprops=dict(arrowstyle="-", color=INK, lw=0.8))
b.set(xlabel="surface wind speed (m/s)", ylabel="power (W/m$^2$)", xlim=(0, 105), ylim=(0, 1500))
b.set_xticks([0, 50, 100])
b.set_yticks([0, 500, 1000])
b.legend(loc="upper left", fontsize=9)
fig.tight_layout()
save(fig)
