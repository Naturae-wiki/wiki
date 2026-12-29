"""Mean temperature rise from accretion energy, 3GM/(5R c_p) = (4 pi/5) G rho R^2 / c_p, against body
radius for two densities, assuming all the energy is retained and c_p = 1000 J/(kg K), with a
Vesta-sized body and the Earth marked. A dashed line marks an illustrative 1000 K warming. Shown on the
page
planetary-science/planetary-interiors/planetary-differentiation."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, OCHRE, save

G, cp = 6.674e-11, 1000.0
R = np.array([1e4, 1e7])                    # 10 km to 10,000 km (a straight line on log axes)
fig, ax = plt.subplots(figsize=(6.4, 4.0))
for rho, col, lab in [(3000, BLUE, "density 3000 kg/m³"), (5500, RED, "density 5500 kg/m³")]:
    ax.loglog(R / 1e3, 0.8 * np.pi * G * rho * R**2 / cp, color=col, lw=2, label=lab)
ax.axhline(1000, color=INK, lw=1, ls="--")
ax.text(12, 1300, "illustrative 1000 K warming", fontsize=12, color=INK)
ax.plot([250], [0.8 * np.pi * G * 3000 * 2.5e5**2 / cp], "o", color=BLUE)
ax.annotate("Vesta-sized body", (250, 31), (40, 120), fontsize=12, arrowprops=dict(arrowstyle="-", color=INK, lw=0.8))
ax.plot([6378], [3 * G * 5.974e24 / (5 * 6.378e6) / cp], "s", color=RED)
ax.annotate("Earth", (6378, 3.75e4), (1500, 1.2e5), fontsize=12, arrowprops=dict(arrowstyle="-", color=INK, lw=0.8))
ax.set_xlabel("radius (km)")
ax.set_ylabel("temperature rise (K)")
ax.set_xticks([10, 100, 1000, 10000], ["10", "100", "1000", "10 000"])
ax.set_ylim(1e-2, 1e6)
ax.set_yticks([1e-2, 1, 1e2, 1e4, 1e6])
ax.minorticks_off()
ax.legend(loc="lower right", fontsize=12)
save(fig)
