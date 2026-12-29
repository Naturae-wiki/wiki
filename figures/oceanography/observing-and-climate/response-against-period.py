"""Amplitude of C dT/dt = F - lam T for a periodic forcing, against period, for three heat capacities."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

lam, year = 1.2, 3.156e7
rc = 1025 * 3990 * 0.71
P = np.logspace(-2, 4.5, 90)
fig, a = plt.subplots(figsize=(6.6, 3.9))
for C, c, ls, lab, x, y in ((1.013e5 / 9.81 * 1004, OCHRE, "--", "atmosphere", 0.016, 0.115),
                            (rc * 70, BLUE, "-", "mixed layer\n70 m", 1.6, 0.017),
                            (rc * 3700, RED, "-.", "whole\nocean", 55, 0.0065)):
    a.loglog(P, 1 / np.hypot(lam, 2 * np.pi * C / (P * year)), color=c, ls=ls)
    a.text(x, y, lab, color=c, va="center")
a.axhline(1 / lam, color=INK, ls=":", lw=1.2)
a.set_ylim(2e-3, 1.6)
a.set_xlim(1e-2, 3e4)
a.set_xticks([0.01, 0.1, 1, 10, 100, 1000, 10000], ["0.01", "0.1", "1", "10", "100", "1000", "10 000"])
a.set_xlabel("period (years)")
a.set_ylabel("amplitude (K per W/m²)")
a.minorticks_off()
fig.tight_layout()
save(fig)
