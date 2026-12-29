"""Energy of the electrons, of the magnetic field and their sum against field strength, for the
worked example of the page radio-galaxies (two lobes, 1.5e36 W between 10 MHz and 100 GHz)."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

A, L, V, mu0 = 40.9, 1.47e36, 7.38e63, 4e-7 * np.pi
B = np.logspace(-10, -8, 41)
We, Wb = A * L * B**-1.5, V * B**2 / (2 * mu0)
B0 = (1.5 * A * L * mu0 / V) ** (2 / 7)
W0 = A * L * B0**-1.5 + V * B0**2 / (2 * mu0)
fig, ax = plt.subplots(figsize=(6.6, 4))
ax.loglog(B * 1e9, We, "--", color=BLUE)
ax.loglog(B * 1e9, Wb, ":", color=RED, lw=2.4)
ax.loglog(B * 1e9, We + Wb, color=INK, lw=2.2)
ax.plot(B0 * 1e9, W0, "o", color=INK)
ax.annotate("minimum\n0.81 nT, 4.5 × 10$^{51}$ J", (B0 * 1e9, W0), (B0 * 1e9, 2.6e52), ha="center",
            arrowprops=dict(arrowstyle="-", color=INK, shrinkB=5))
ax.text(.125, 1.1e52, "electrons", color=BLUE)
ax.text(.33, 1.0e50, "magnetic field", color=RED)
ax.text(4.2, 1.5e53, "sum", ha="right")
ax.set_xlim(.1, 10)
ax.set_ylim(2e49, 5e53)
ax.set_xlabel("field strength (nT)")
ax.set_ylabel("energy in the lobes (J)")
ax.set_xticks([.1, 1, 10], ["0.1", "1", "10"])
ax.minorticks_off()
fig.tight_layout()
save(fig)
