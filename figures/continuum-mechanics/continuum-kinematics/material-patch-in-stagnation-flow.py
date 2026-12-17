"""A square patch of material in the steady stagnation-point flow v = (kx, -ky), k = 0.5 1/s.
Thin lines are streamlines (xy = const). The patch, followed in the Lagrangian description,
is shown at t = 0, 1 and 2 s; the cross is a fixed point of space (Eulerian probe)."""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, save

k = 0.5
fig, ax = plt.subplots(figsize=(6.0, 4.2))

xs = np.geomspace(0.06, 4.2, 30)
for c in (0.25, 0.5, 1.0, 1.5, 2.0, 3.0):
    ax.plot(xs, c / xs, "-", color="0.75", lw=0.7)

# square patch 0.5 <= X <= 1, 1.5 <= Y <= 2, mapped by x = X e^{kt}, y = Y e^{-kt}
s = np.array([0.0, 1.0])  # the map is linear in each axis, so corners suffice
X = np.concatenate([0.5 + 0.5 * s, np.full(2, 1.0), 1.0 - 0.5 * s, np.full(2, 0.5)])
Y = np.concatenate([np.full(2, 1.5), 1.5 + 0.5 * s, np.full(2, 2.0), 2.0 - 0.5 * s])
for t, col, ls in ((0, INK, "-"), (1, BLUE, "--"), (2, RED, "-.")):
    ax.fill(X * np.exp(k * t), Y * np.exp(-k * t), fill=False, ec=col, ls=ls, lw=1.4)
    ax.text(1.0 * np.exp(k * t) + 0.08, 2.0 * np.exp(-k * t) + 0.05, f"t = {t} s", color=col)

ax.plot([2.0], [1.0], "x", color=GREEN, ms=9, mew=2)
ax.text(2.1, 1.08, "fixed point", color=GREEN)

ax.set_xlim(0, 4.2)
ax.set_ylim(0, 2.4)
ax.set_xlabel("x (m)")
ax.set_ylabel("y (m)")
ax.set_aspect("equal")
ax.set_xticks([0, 1, 2, 3, 4])
ax.set_yticks([0, 1, 2])
ax.minorticks_off()
save(fig)

out = Path(__file__).with_suffix(".svg")
svg = out.read_text()
start = svg.find("<!DOCTYPE")
if start >= 0:
    svg = svg[:start] + svg[svg.find(">", start) + 2:]
svg = re.sub(r"\b(\d{2,}\.\d{2})\d+", r"\1", svg)  # page coordinates only, not glyph scales
out.write_text(svg)
