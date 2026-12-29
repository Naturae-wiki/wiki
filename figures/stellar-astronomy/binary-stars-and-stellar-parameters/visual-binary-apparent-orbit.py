"""True relative orbit of a binary (e = 0.5, illustrative) and its projection on the sky for an
inclination of 60 degrees. The primary sits at the focus of the true ellipse but not at the focus of
the apparent one; it still divides the projected major axis in the ratio e. Used by
stellar-astronomy/binary-stars-and-stellar-parameters/visual-binaries."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

a, e, inc, w = 1.0, 0.5, np.radians(60), np.radians(40)   # semi-major axis, eccentricity, inclination, argument of periastron
E = np.linspace(0, 2 * np.pi, 181)
x, y = a * (np.cos(E) - e), a * np.sqrt(1 - e**2) * np.sin(E)      # orbit plane, primary at origin
X, Y = x * np.cos(w) - y * np.sin(w), x * np.sin(w) + y * np.cos(w)  # rotate periastron direction
Ys = Y * np.cos(inc)                                                # tilt about the X axis (line of nodes)
pX, pY = (a * (1 - e)) * np.cos(w), (a * (1 - e)) * np.sin(w)       # periastron
cX, cY = -a * e * np.cos(w), -a * e * np.sin(w)                     # centre of true ellipse

fig, ax = plt.subplots(figsize=(6.4, 4.6))
ax.plot(X, Y, color="#8a837c", ls="--", lw=1.4, label="true orbit (in its own plane)")
ax.plot(X, Ys, color=BLUE, lw=2.2, label="apparent orbit on the sky, i = 60°")
ax.plot([pX, -a * (1 + e) * np.cos(w)], [pY * np.cos(inc), -a * (1 + e) * np.sin(w) * np.cos(inc)], color=RED, lw=1.2)
ax.plot(0, 0, "*", ms=16, color=INK)
ax.plot(cX, cY * np.cos(inc), "o", ms=5, color=RED)
ax.plot(pX, pY * np.cos(inc), "s", ms=6, color=RED)
ax.plot([-1.75, 1.35], [0, 0], color=INK, lw=0.8, ls=":")
ax.text(-0.12, 0.13, "primary", fontsize=12, ha="center")
ax.text(cX - 0.1, cY * np.cos(inc) - 0.08, "centre C", fontsize=12, ha="right")
ax.text(pX + 0.06, pY * np.cos(inc) + 0.02, "periastron P", fontsize=12)
ax.text(1.0, 0.06, "line of nodes", fontsize=12)
ax.set_xlim(-1.8, 1.4); ax.set_ylim(-1.35, 1.35)
ax.set_aspect("equal"); ax.axis("off")
ax.legend(loc="upper left", fontsize=11, frameon=False)
save(fig)
