"""Tidal despinning time of a Moon-like satellite around the Earth as a function of orbital
distance, from tau = I omega Q a^6 / (1.5 k2 G M^2 R^5), with an assumed initial spin period of
12 h, k2 = 0.03 and Q = 100 (illustrative values). The dot is the page's worked example.
Used by content/planetary-science/magnetospheres-and-tides/tidal-locking-and-spin-orbit-resonance.md
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

G, ME, RE = 6.674e-11, 5.97e24, 6.371e6
m, R = 0.0123 * ME, 3476e3 / 2
I, w, k2, Q = 0.4 * m * R**2, 2 * np.pi / (12 * 3600), 0.03, 100
a = np.geomspace(5, 100, 30) * RE
tau = I * w * Q * a**6 / (1.5 * k2 * G * ME**2 * R**5) / 3.156e7
fig, ax = plt.subplots(figsize=(6, 3.6))
ax.loglog(a / RE, tau, color=BLUE, lw=2)
a0 = 3.844e8
t0 = I * w * Q * a0**6 / (1.5 * k2 * G * ME**2 * R**5) / 3.156e7
ax.plot([a0 / RE], [t0], "o", color=RED)
ax.annotate("present lunar distance", (a0 / RE, t0), xytext=(6.5, 1e8), color=INK, fontsize=12,
            arrowprops=dict(arrowstyle="-", color=INK, lw=0.8))
ax.axhline(4.5e9, color=INK, lw=0.8, ls="--")
ax.text(5.5, 1.2e9, "age of the solar system", fontsize=12)
ax.set_xlabel("orbital distance (Earth radii)")
ax.set_ylabel("despinning time (years)")
ax.set_xticks([5, 10, 20, 50, 100]); ax.set_xticklabels(["5", "10", "20", "50", "100"])
ax.set_yticks([1e2, 1e4, 1e6, 1e8, 1e10])
save(fig)
