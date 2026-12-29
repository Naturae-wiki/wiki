"""Shock radius of a supernova remnant against time on log-log axes: free expansion at
10,000 km/s, the Sedov-Taylor solution and a radiative snowplough with radius growing as
t^(2/7), for 10^44 J in gas of one hydrogen atom per cubic centimetre and 1.4 solar masses of ejecta.
Used by content/stellar-astronomy/evolved-stars/supernova-remnants.md."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, save

E, mH, k, pc, yr = 1e44, 1.67e-27, 1.38e-23, 3.086e16, 3.156e7
rho, Mej, vej = 1.4e6 * mH, 1.4 * 1.99e30, 1e7
t1 = (3 * Mej / (4 * np.pi * rho)) ** (1 / 3) / vej
v5 = np.sqrt(5e5 * 16 * k / (3 * 0.6 * mH))
t5 = (0.4 * (E / rho) ** 0.2 / v5) ** (5 / 3)
sedov = lambda t: (E * t**2 / rho) ** 0.2
ta = np.geomspace(10 * yr, t1, 12)
tb = np.geomspace(t1, t5, 20)
tc = np.geomspace(t5, 1e6 * yr, 12)

fig, ax = plt.subplots(figsize=(6.4, 4))
ax.loglog(ta / yr, vej * ta / pc, color=RED, lw=2.2, ls="--")
ax.loglog(tb / yr, sedov(tb) / pc, color=BLUE, lw=2.2)
ax.loglog(tc / yr, sedov(t5) * (tc / t5) ** (2 / 7) / pc, color=GREEN, lw=2.2, ls="-.")
ax.set_xlabel("age (years)")
ax.set_ylabel("shock radius (pc)")
ax.set_xlim(10, 1e6)
ax.set_ylim(0.1, 100)
ax.text(12, 4, "free expansion\nR = vt", color=RED, fontsize=12)
ax.text(600, 1.6, "Sedov-Taylor\nR ∝ t^(2/5)", color=BLUE, fontsize=12)
ax.text(5e4, 5, "radiative\nR ∝ t^(2/7)", color=GREEN, fontsize=12)
for tt, lab in ((t1, "%.0f yr" % (t1 / yr)), (t5, "%.0e yr" % (t5 / yr))):
    ax.axvline(tt / yr, color=INK, lw=0.8, ls=":")
ax.text(t1 / yr * 1.15, 50, "200 yr", fontsize=12)
ax.text(t5 / yr * 1.15, 50, "38,000 yr", fontsize=12)
ax.minorticks_off()
save(fig)
