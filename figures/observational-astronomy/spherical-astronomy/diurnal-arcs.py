"""Altitude against hour angle for stars of several declinations seen from latitude 38 degrees north,
computed from sin h = sin(phi) sin(delta) + cos(phi) cos(delta) cos(H).
Used by content/observational-astronomy/spherical-astronomy/diurnal-motion.md."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, save

phi = np.radians(38)
H = np.linspace(-12, 12, 49)
fig, ax = plt.subplots(figsize=(7.2, 3.8))
styles = [(60, GREEN, "-"), (20, BLUE, "--"), (0, INK, "-."), (-20, RED, ":"), (-45, OCHRE, "-")]
for dec, c, ls in styles:
    d = np.radians(dec)
    h = np.degrees(np.arcsin(np.sin(phi) * np.sin(d) + np.cos(phi) * np.cos(d) * np.cos(np.radians(15 * H))))
    ax.plot(H, h, color=c, ls=ls, lw=1.8, label=f"δ = {dec:+d}°")
ax.axhline(0, color=INK, lw=1)
ax.text(8.4, 5, "horizon", fontsize=12)
ax.set_xlim(-12, 12); ax.set_ylim(-90, 95)
ax.set_xticks([-12, -6, 0, 6, 12]); ax.set_yticks([-45, 0, 45, 90])
ax.legend(loc="upper left", bbox_to_anchor=(1.01, 1), fontsize=12, frameon=False)
ax.set_xlabel("hour angle H (h); negative = east of meridian")
ax.set_ylabel("altitude (degrees)")
save(fig)
