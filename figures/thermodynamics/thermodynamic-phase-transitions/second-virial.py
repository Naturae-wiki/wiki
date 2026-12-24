"""Second virial coefficient vs T (van der Waals form). Used by content/thermodynamics/thermodynamic-phase-transitions/virial-equation-of-state.md.

Run: python figures/thermodynamics/thermodynamic-phase-transitions/second-virial.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

T = np.linspace(0.5, 8, 300)  # in units of T_c
B = 1 - (27 / 8) / T          # B/b for a van der Waals gas
fig, ax = plt.subplots(figsize=(5.5, 3.2))
ax.plot(T, B, color=BLUE)
ax.axhline(0, color=INK, lw=0.6)
ax.axvline(27 / 8, color=INK, lw=0.6, ls=":")
ax.text(27 / 8 + 0.1, -2.5, "Boyle temperature")
ax.text(0.8, -4.5, "attraction", color=RED)
ax.text(5.5, -0.7, "repulsion", color=BLUE)
ax.set(xlabel="$T / T_c$", ylabel="$B / b$", ylim=(-6, 1.2))
save(fig)
