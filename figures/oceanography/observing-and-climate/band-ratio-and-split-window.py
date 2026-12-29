"""Blue/green ratio against chlorophyll (minimal model) and the split-window correction."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, (a, b) = plt.subplots(1, 2, figsize=(8.2, 3.5))
ratio = lambda C: 1.5 * (0.06 + 0.01 * C) / (0.01 + 0.05 * C)
C = np.logspace(-1.5, 1.5, 80)
a.loglog(C, ratio(C), color=GREEN)
for c, t in ((0.1, "6.1"), (1, "1.75"), (10, "0.47")):
    a.plot(c, ratio(c), "o", color=INK)
    a.text(c * 1.25, ratio(c) * 1.08, t)
a.set_yticks([0.5, 1, 2, 5, 10], ["0.5", "1", "2", "5", "10"])
a.set_xticks([0.1, 1, 10], ["0.1", "1", "10"])
a.minorticks_off()
a.set_xlabel("chlorophyll (mg/m³)")
a.set_ylabel("blue / green reflectance")
a.text(0, 1.03, "(a)", transform=a.transAxes, va="bottom")

Ts, Ta = 293.0, 280.0
q1 = np.linspace(0, 0.4, 30)
q2 = 1.6 * q1
T1, T2 = Ts - q1 * (Ts - Ta), Ts - q2 * (Ts - Ta)
b.plot(q1, T1, color=BLUE)
b.plot(q1, T2, color=OCHRE, ls="--")
b.plot(q1, T1 + (1 / 0.6) * (T1 - T2), color=RED, lw=2.6)
b.plot([0.2, 0.2], [290.4, 288.84], "o", color=INK)
b.text(0.39, 292.75, "corrected", color=RED, ha="right", va="top")
b.text(0.29, 289.75, "11 µm", color=BLUE)
b.text(0.13, 287.6, "12 µm", color=OCHRE)
b.set_ylim(284, 294)
b.set_xlabel("fraction absorbed at 11 µm")
b.set_ylabel("temperature (K)")
b.text(0, 1.03, "(b)", transform=b.transAxes, va="bottom")
fig.tight_layout()
save(fig)
