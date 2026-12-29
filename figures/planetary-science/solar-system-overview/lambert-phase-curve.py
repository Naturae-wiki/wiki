"""Disc-integrated phase function of a Lambert sphere, Phi(alpha) = (sin a + (pi - a) cos a) / pi,
normalised to 1 at full phase, with the half-lit (quarter) phase at 90 degrees marked and its
fading in magnitudes noted. Used by
content/planetary-science/solar-system-overview/albedo-and-phase-curves.md."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

a = np.radians(np.linspace(0, 170, 35))
phi = (np.sin(a) + (np.pi - a) * np.cos(a)) / np.pi
fig, ax = plt.subplots(figsize=(6.0, 3.6))
ax.plot(np.degrees(a), phi, color=BLUE, lw=2.2)
ax.plot([90], [1 / np.pi], "o", color=RED)
ax.annotate("quarter phase: 1/π = 0.32\n(fainter by 1.24 mag)", xy=(90, 1 / np.pi), xytext=(100, 0.6),
            fontsize=11, arrowprops=dict(arrowstyle="-", color=RED, lw=1))
ax.text(8, 0.08, "Lambert sphere", fontsize=11, color=INK)
ax.set_xlim(0, 180); ax.set_ylim(0, 1.05)
ax.set_xticks([0, 45, 90, 135, 180]); ax.set_yticks([0, 0.5, 1])
ax.set_xlabel("phase angle α (degrees)"); ax.set_ylabel("Φ(α)")
save(fig)
