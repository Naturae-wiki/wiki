"""Schechter function with the DESI r-band reference parameters (left) and what it implies for
the share of light and for the make-up of a flux-limited catalogue (right).

Used by content/extragalactic-astronomy/galaxy-evolution-and-surveys/galaxy-luminosity-function.md
"""
import sys
from math import gamma
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, save

plt.rcParams["svg.fonttype"] = "none"
plt.rcParams["font.family"] = "sans-serif"
h, alpha = 0.7, -1.28
phis = 10**-2.06 * h**3
c = 0.4 * np.log(10)
dm = np.linspace(-2.1, 7.7, 60)          # M - M*
x = 10**(-0.4 * dm)

fig, (a, b) = plt.subplots(1, 2, figsize=(9.2, 4.1))
a.semilogy(dm, c * phis * x**(alpha + 1) * np.exp(-x), color=INK)
s = dm > -1.6
a.semilogy(dm[s], c * phis * x[s]**(alpha + 1), "--", color=BLUE, lw=1.4)
a.semilogy(dm, c * phis * np.exp(-x), ":", color=RED, lw=1.8)
a.axvline(0, color=INK, lw=0.7)
a.text(0.15, 2.4e-6, "knee, M = M*", fontsize=11)
a.text(2.2, 1.3e-2, "power law alone", color=BLUE, fontsize=11, ha="center")
a.text(5.4, 1.45e-3, "exponential alone", color=RED, fontsize=11, ha="center")
a.text(5.9, 4.4e-3, "Schechter", color=INK, fontsize=11, ha="center")
a.set_ylim(1.5e-6, 4e-2)
a.set_xlim(-2.2, 7.8)
a.minorticks_off()
a.set_xlabel("M − M* (magnitudes, fainter to the right)")
a.set_ylabel("galaxies per Mpc³ per magnitude")
a.set_title("(a) in a fixed volume")

light = c * x**(alpha + 2) * np.exp(-x) / gamma(alpha + 2)
seen = c * x**(alpha + 2.5) * np.exp(-x) / gamma(alpha + 2.5)
b.plot(dm, light, "--", color=OCHRE)
b.plot(dm, seen, color=GREEN)
b.axvline(0, color=INK, lw=0.7)
b.text(1.25, 0.41, "catalogue with\na flux limit", color=GREEN, fontsize=11)
b.text(2.9, 0.19, "light emitted", color=OCHRE, fontsize=11)
b.set_xlim(-2.2, 7.8)
b.set_ylim(0, 0.53)
b.set_xlabel("M − M* (magnitudes, fainter to the right)")
b.set_ylabel("fraction per magnitude")
b.set_title("(b) shares")
fig.tight_layout(w_pad=2)
save(fig)
