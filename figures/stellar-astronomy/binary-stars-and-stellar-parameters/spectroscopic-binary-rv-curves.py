"""Radial-velocity curves of a double-lined spectroscopic binary, computed from Kepler's equation.

Left: the circular orbit of the worked example (P = 10 d, K1 = 50 km/s, K2 = 80 km/s,
systemic velocity 20 km/s). Right: the same amplitudes with e = 0.5 and omega = 60 degrees,
showing the skewed curve of an eccentric orbit.
Used by stellar-astronomy/binary-stars-and-stellar-parameters/spectroscopic-binaries.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save


def rv(phase, K, e, w, gamma):
    M = 2 * np.pi * phase
    E = M.copy()
    for _ in range(50):
        E = M + e * np.sin(E)
    nu = 2 * np.arctan2(np.sqrt(1 + e) * np.sin(E / 2), np.sqrt(1 - e) * np.cos(E / 2))
    return gamma + K * (np.cos(nu + w) + e * np.cos(w))


ph = 0.5 - 0.5 * np.cos(np.pi * np.linspace(0, 1, 31))  # denser near periastron
fig, axes = plt.subplots(1, 2, figsize=(8, 3.4), sharey=True)
for ax, e, w, title in [(axes[0], 0.0, 0.0, "circular, e = 0"), (axes[1], 0.5, np.radians(60), "eccentric, e = 0.5")]:
    ax.plot(ph, rv(ph, 50, e, w, 20), color=BLUE, lw=2, label="star 1 (K = 50 km/s)")
    ax.plot(ph, rv(ph, -80, e, w, 20), color=RED, lw=2, ls="--", label="star 2 (K = 80 km/s)")
    ax.axhline(20, color=INK, lw=0.8, ls=":")
    ax.set_title(title, fontsize=12)
    ax.set_xlabel("orbital phase")
    ax.set_xticks([0, 0.5, 1])
axes[0].set_ylabel("radial velocity (km/s)")
axes[0].text(0.5, 140, "dotted: systemic velocity", fontsize=11, color=INK, ha="center")
axes[0].set_yticks([-100, -50, 0, 50, 100, 150])
axes[0].set_ylim(-110, 160)
axes[1].legend(loc="upper right", fontsize=10, frameon=False)
fig.tight_layout()
save(fig)
