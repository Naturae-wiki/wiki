"""Chicxulub rings to scale, and a simulated Signor-Lipps effect."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, OCHRE, save

fig, (a, b) = plt.subplots(1, 2, figsize=(8.6, 4.3), gridspec_kw=dict(width_ratios=[1, 1.1], wspace=0.28))

# (a) plan view, radii in km
th = np.linspace(0, 2 * np.pi, 31)
def ring(r, **k):
    a.plot(r * np.cos(th), r * np.sin(th), **k)
a.fill(np.r_[85 * np.cos(th), 70 * np.cos(th[::-1])], np.r_[85 * np.sin(th), 70 * np.sin(th[::-1])],
       color=OCHRE, alpha=0.45, lw=0)
ring(130, color=INK, lw=1.4, ls="--")
ring(40, color=RED, lw=2.4)
a.plot(5 * np.cos(th), 5 * np.sin(th), color=INK, lw=1)
a.fill(5 * np.cos(th), 5 * np.sin(th), color=INK)
a.text(0, 13, "impactor", ha="center", fontsize=9)
a.text(0, -58, "peak ring", ha="center", fontsize=9, color=RED)
a.text(0, -105, "main rim", ha="center", fontsize=9)
a.text(0, -149, "outer faults", ha="center", fontsize=9)
a.plot([30, 130], [-176, -176], color=INK, lw=2)
a.text(80, -171, "100 km", ha="center", fontsize=9)
a.set_aspect("equal"); a.axis("off"); a.set_xlim(-135, 135); a.set_ylim(-180, 140)
a.set_title("(a) Chicxulub in plan")

# (b) each of six species lives up to height 0; finds are a Poisson process with mean spacing h
rng = np.random.default_rng(8)
h = np.array([0.8, 1.2, 1.8, 2.4, 3.0, 3.6])
for i, m in enumerate(h, 1):
    z = -np.cumsum(rng.exponential(m, 200)); z = z[z > -10]
    b.plot([i, i], [-10, z[0]], color=BLUE, lw=1.2)
    b.plot([i, i], [z[0], 0], color=INK, lw=0.9, ls=":")
    b.plot(np.full(len(z), i), z, "o", color=BLUE, ms=2.6)
    b.plot(i, z[0], "o", color=RED, ms=6)
b.axhline(0, color=INK, lw=2)
b.text(6.3, 0.25, "all six die out", ha="right", fontsize=9)
b.set_ylim(-10, 1.2); b.set_xlim(0.5, 6.5)
b.set_yticks([-10, -6, -3, 0]); b.set_xticks([1, 6]); b.set_xticklabels(["common", "rare"])
b.set_ylabel("height in section (m)"); b.set_title("(b) Simulated fossil finds")
save(fig)
