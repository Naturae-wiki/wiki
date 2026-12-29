"""Flux of a knot relative to its rest-frame value (Doppler factor cubed) against viewing angle,
for a jet with Lorentz factor 10 and its receding twin. Used by blazars-and-superluminal-motion."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

G = 10
b = (1 - 1 / G**2) ** .5
t = np.concatenate([np.linspace(0, 20, 31), np.linspace(23, 90, 24)])
f = lambda s: (1 / (G * (1 - s * b * np.cos(np.radians(t))))) ** 3
fig, ax = plt.subplots(figsize=(6.6, 4))
ax.semilogy(t, f(1), color=RED, lw=2.4)
ax.semilogy(t, f(-1), "--", color=BLUE, lw=2.4)
ax.axhline(1, color=INK, lw=.8, ls=":")
ax.axvline(np.degrees(1 / G), color=INK, lw=.8)
ax.text(8, 1.6e4, "angle 1/Γ = 5.7°")
ax.text(39, .25, "approaching jet", color=RED)
ax.text(30, 4e-4, "receding jet", color=BLUE)
ax.text(89, 1.5, "no change", ha="right")
ax.set_xlim(0, 90)
ax.set_ylim(5e-5, 5e4)
ax.set_yticks([1e-4, 1e-2, 1, 1e2, 1e4])
ax.set_xticks([0, 30, 60, 90])
ax.minorticks_off()
ax.set_xlabel("angle between jet and line of sight (degrees)")
ax.set_ylabel("observed / emitted flux")
fig.tight_layout()
save(fig)
