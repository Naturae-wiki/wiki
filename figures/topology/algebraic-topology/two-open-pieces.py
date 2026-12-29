import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, (l, r) = plt.subplots(1, 2, figsize=(7.5, 3.3))
t = np.linspace(0, 2 * np.pi, 121)
c = np.linspace(-0.5, 0.5, 31)
# U: left circle and a short arc of the right one; V: the mirror image
l.plot(-1 + np.cos(t), np.sin(t), color=RED, lw=2)
l.plot(1 + np.cos(t), np.sin(t), color=BLUE, lw=2)
l.plot(1 - np.cos(c), np.sin(c), color=RED, lw=5, alpha=0.45)
l.plot(-1 + np.cos(c), np.sin(c), color=BLUE, lw=5, alpha=0.45)
l.plot([0], [0], "o", color=INK, ms=5)
l.text(-1, 0, "$a$", color=RED, ha="center", va="center")
l.text(1, 0, "$b$", color=BLUE, ha="center", va="center")
bare(l)
r.fill([-1, 1, 1, -1], [-1, -1, 1, 1], color=RED, alpha=0.12, lw=0)
r.fill(0.65 * np.cos(t), 0.65 * np.sin(t), color=BLUE, alpha=0.2, lw=0)
r.plot(0.4 * np.cos(t), 0.4 * np.sin(t), color=INK, lw=1.5)
arrow(r, (0.4, -0.03), (0, 0.08), color=INK)
r.plot([0], [0], "o", mfc="white", color=INK, ms=6)
# word a b a^-1 b^-1 read counterclockwise from the lower left corner
for p, q, col, name, pos in (((-1, -1), (1, -1), RED, "$a$", (0, -1.2)), ((1, -1), (1, 1), BLUE, "$b$", (1.2, 0)),
                             ((-1, 1), (1, 1), RED, "$a$", (0, 1.2)), ((-1, -1), (-1, 1), BLUE, "$b$", (-1.2, 0))):
    r.plot([p[0], q[0]], [p[1], q[1]], color=col, lw=2)
    d = ((q[0] - p[0]) / 2, (q[1] - p[1]) / 2)
    arrow(r, p, (d[0] * 1.1, d[1] * 1.1), color=col)
    r.text(*pos, name, color=col, ha="center", va="center")
r.text(0.2, 0.12, "$w$", ha="center", va="center")
r.text(-0.82, 0.8, "$U$", color=RED, ha="center", va="center")
r.text(-0.52, 0, "$V$", color=BLUE, ha="center", va="center")
bare(r)
fig.tight_layout()
save(fig)
