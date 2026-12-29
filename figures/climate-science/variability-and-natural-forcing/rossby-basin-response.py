import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

# Amplitude of the thermocline response at the western boundary to wind forcing F(x)cos(wt)
c, L = 0.025, 5.0e6
yr = 3.156e7
P = np.logspace(np.log10(2.6), 2, 190)
k = 2 * np.pi / (P * yr) / c
uni = np.abs(np.sinc(k * L / 2 / np.pi))               # |int e^{-ikx} dx| / L
q = 2 * np.pi / L
den = q**2 - k**2
sin = np.abs(q * 2 * np.sin(k * L / 2) / den) / L      # |int sin(qx) e^{-ikx} dx| / L
fig, ax = plt.subplots(figsize=(6.8, 3.9))
ax.semilogx(P, uni, color=BLUE)
ax.semilogx(P, sin, color=RED)
T = L / c / yr
ax.axvline(T, color=INK, lw=0.8, ls=":")
ax.text(T * 1.05, 0.95, "crossing time $L/c$", color=INK)
ax.text(33, 0.78, "uniform wind", color=BLUE)
ax.text(24, 0.27, "one-wave wind", color=RED)
ax.set_xticks([3, 5, 10, 20, 50, 100], ["3", "5", "10", "20", "50", "100"])
ax.minorticks_off()
ax.set_xlim(2.6, 100)
ax.set_ylim(0, 1.05)
ax.set_xlabel("forcing period (years)")
ax.set_ylabel(r"response $|H|\,c/(F_0L)$")
save(fig)
