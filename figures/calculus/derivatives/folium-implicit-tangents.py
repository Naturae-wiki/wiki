"""Folium x^3 + y^3 = 6 x y, x = 6t/(1+t^3), y = 6t^2/(1+t^3), with two tangents."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, ax = plt.subplots(figsize=(5.4, 5.0))
# polar form: r = 6 cos a sin a / (cos^3 a + sin^3 a), smooth for -pi/4 < a < 3 pi/4
a = np.linspace(-np.pi / 4 + .22, 3 * np.pi / 4 - .22, 190)
r = 6 * np.cos(a) * np.sin(a) / (np.cos(a)**3 + np.sin(a)**3)
x, y = r * np.cos(a), r * np.sin(a)
assert np.allclose(x**3 + y**3, 6 * x * y)
ax.axhline(0, color=INK, lw=.6); ax.axvline(0, color=INK, lw=.6)
ax.plot(x, y, color=INK, lw=2.2)
for (p, q), col, w in (((3, 3), RED, 1.3), ((4 / 3, 8 / 3), BLUE, 1.5)):
    m = (2 * q - p**2) / (q**2 - 2 * p)
    t = np.array([-w, w])
    ax.plot(p + t, q + m * t, color=col, lw=1.8)
    ax.plot(p, q, "o", color=col, ms=6)
ax.text(3.2, 3.15, "$(3,3)$, slope $-1$", color=RED)
ax.text(-0.2, 2.5, "$(4/3,\\,8/3)$\nslope $4/5$", color=BLUE, ha="right")
ax.set_aspect("equal")
ax.set_xlim(-3.4, 5.6); ax.set_ylim(-3.4, 4.7)
ax.set_xticks(range(-3, 6)); ax.set_yticks(range(-3, 5))
ax.set_xlabel("$x$"); ax.set_ylabel("$y$")
save(fig)
