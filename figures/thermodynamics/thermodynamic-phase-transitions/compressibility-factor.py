"""Z = pV/(nRT) vs p from the van der Waals model of N2. Used by content/thermodynamics/thermodynamic-phase-transitions/real-gases.md.

Run: python figures/thermodynamics/thermodynamic-phase-transitions/compressibility-factor.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

R, a, b = 8.314, 0.137, 3.87e-5
fig, ax = plt.subplots(figsize=(5.5, 3.4))
for T, col in [(150, BLUE), (200, GREEN), (300, OCHRE), (600, RED)]:
    v = np.logspace(np.log10(b * 1.2), -1.5, 600)
    p = R * T / (v - b) - a / v**2
    ok = (p > 0) & (p < 4e7) & (np.gradient(p, v) < 0)
    ax.plot(p[ok] / 1e6, (p * v / (R * T))[ok], color=col, label=f"{T} K")
ax.axhline(1, color=INK, lw=0.6, ls=":")
ax.set(xlabel="$p$ (MPa)", ylabel="$Z$", xlim=(0, 40), ylim=(0.2, 2.0))
ax.legend()
save(fig)
