"""Scale analysis of the vertical momentum equation for a mid-latitude weather system.

Scales: horizontal speed U = 10 m/s, vertical speed W = 1 cm/s, horizontal length L = 1000 km,
depth H = 10 km, Omega = 7.29e-5 rad/s, g = 9.81 m/s2, kinematic viscosity of air 1.5e-5 m2/s.
Each bar is the order of magnitude, in m/s2, of one term: the vertical pressure gradient force
and gravity are about 10 and balance (hydrostatic balance); all others are many orders smaller.
Used by content/meteorology/observation-and-forecasting/primitive-equations.md.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

U, W, L, H, Om, g, nu = 10.0, 0.01, 1e6, 1e4, 7.29e-5, 9.81, 1.5e-5
terms = [("pressure gradient", g), ("gravity", g), ("Coriolis, 2Ωu cos φ", 2 * Om * U),
         ("curvature, u²/a", U**2 / 6.371e6), ("acceleration, Dw/Dt", U * W / L),
         ("molecular friction", nu * W / H**2)]
fig, ax = plt.subplots(figsize=(6.4, 3.6))
y = np.arange(len(terms))[::-1]
v = [np.log10(t[1]) for t in terms]
ax.barh(y, [x + 16 for x in v], left=-16, color=[RED, RED, BLUE, BLUE, BLUE, BLUE], height=0.6)
ax.set_yticks(y)
ax.set_yticklabels([t[0] for t in terms])
ax.set_xlim(-16, 2)
ax.set_xticks([-15, -10, -5, 0])
ax.set_xticklabels(["10⁻¹⁵", "10⁻¹⁰", "10⁻⁵", "1"])
ax.set_xlabel("size of term (m/s²)")
labels = ["9.8", "9.8", "1.5×10⁻³", "1.6×10⁻⁵", "1.0×10⁻⁷", "1.5×10⁻¹⁵"]
for yi, vi, lab in zip(y, v, labels):
    ax.text(vi + 0.3, yi, lab, va="center", fontsize=12)
ax.set_xlim(-16, 4)
print([f"{t[1]:.1e}" for t in terms])
save(fig)
