"""The observer's meridian seen edge-on, for latitude 51.5 degrees north: the celestial pole
stands at altitude phi above the north point, the celestial equator crosses the meridian at
altitude 90 - phi in the south, and a star of declination delta transits at 90 - phi + delta.
Used by content/astrophysics/observational-foundations/celestial-coordinates.md.

Run: python figures/astrophysics/observational-foundations/meridian-section.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save  # noqa: E402,F401

PHI = 51.5        # observer's latitude, degrees
DEC = -16.7       # declination of Sirius, degrees


def point(alt_deg, side, r=1.0):
    """Point on the meridian at altitude alt_deg above the north (side=-1) or south (+1) point."""
    a = np.radians(alt_deg)
    return np.array([side * r * np.cos(a), r * np.sin(a)])


def angle_arc(ax, a0, a1, r, color, label, label_r=None, fs=12, label_at=None):
    """Arc between two directions given as screen angles in degrees, with a label."""
    t = np.radians(np.linspace(a0, a1, 24))
    ax.plot(r * np.cos(t), r * np.sin(t), color=color, lw=1.6)
    tm = np.radians(label_at if label_at is not None else (a0 + a1) / 2)
    lr = label_r or r + 0.12
    ax.text(lr * np.cos(tm), lr * np.sin(tm), label, color=color, ha="center", va="center", fontsize=fs)


fig, ax = plt.subplots(figsize=(6.4, 4.6))
bare(ax)

ax.add_patch(plt.Circle((0, 0), 1, fill=False, color=INK, lw=1.0))

# Horizon.
ax.plot([-1.15, 1.15], [0, 0], color=INK, lw=1.4)
ax.text(-1.2, 0, "N", ha="right", va="center", fontsize=12)
ax.text(1.2, 0, "S", ha="left", va="center", fontsize=12)
ax.text(-0.95, -0.08, "horizon", fontsize=10, va="top")

# Zenith.
ax.plot([0, 0], [0, 1.0], color=INK, lw=0.8, ls=":")
ax.plot([0], [1], "o", color=INK, ms=4)
ax.text(0, 1.07, "zenith", ha="center", va="bottom")

# Celestial pole axis and celestial equator.
pole = point(PHI, -1)
ax.plot([-pole[0], pole[0]], [-pole[1], pole[1]], color=BLUE, lw=1.6)
ax.plot(*pole, "o", color=BLUE, ms=5)
ax.text(pole[0] - 0.05, pole[1] + 0.06, "north celestial pole", color=BLUE, ha="right", va="bottom")
eq = point(90 - PHI, +1)
ax.plot([-eq[0], eq[0]], [-eq[1], eq[1]], color=BLUE, lw=1.6, ls="--")
ax.text(eq[0] + 0.05, eq[1] + 0.02, "celestial\nequator", color=BLUE, ha="left", va="bottom")

# Star on the meridian.
alt = 90 - PHI + DEC
star = point(alt, +1)
ax.plot([0, star[0]], [0, star[1]], color=INK, lw=0.9)
ax.plot(*star, "*", color=INK, ms=15)
ax.text(star[0] + 0.07, star[1] - 0.02, "Sirius\non the meridian", ha="left", va="center", fontsize=10)

# Angles: phi at the north point, 90 - phi at the south point, delta below the equator.
angle_arc(ax, 180 - PHI, 180, 0.32, RED, r"$\varphi$")
angle_arc(ax, 0, 90 - PHI, 0.82, GREEN, r"$90^\circ-\varphi$", label_r=0.66, fs=10, label_at=7)
angle_arc(ax, alt, 90 - PHI, 0.5, OCHRE, r"$\delta$", label_r=0.6)
angle_arc(ax, 90, 180 - PHI, 0.22, INK, r"$90^\circ-\varphi$", label_r=0.42, fs=9, label_at=100)

ax.plot([0], [0], "o", color=INK, ms=5)
ax.text(0.03, -0.06, "observer", fontsize=10, va="top", ha="left")
ax.set_xlim(-1.35, 1.6)
ax.set_ylim(-1.05, 1.2)
save(fig)
