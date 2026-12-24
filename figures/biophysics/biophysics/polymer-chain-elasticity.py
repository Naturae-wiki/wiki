"""Left: a freely jointed chain and its end-to-end vector. Right: force-extension curves of
the freely jointed chain and the worm-like chain for double-stranded DNA (P = 50 nm, b = 2P)."""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, arrow, bare, save

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4.2), gridspec_kw={"width_ratios": [1, 1.25]})

# Freely jointed chain: N random unit steps in 3D, drawn in projection on the x-y plane.
rng = np.random.default_rng(7)
N = 60
v = rng.normal(size=(N, 3))
v /= np.linalg.norm(v, axis=1)[:, None]
r = np.vstack([np.zeros(3), np.cumsum(v, axis=0)])
ax1.plot(r[:, 0], r[:, 1], "-", color=INK, lw=1.2)
arrow(ax1, r[0, :2], r[-1, :2] - r[0, :2], color=RED, lw=2)
ax1.plot(*r[0, :2], "s", color=BLUE, ms=6)
mid = 0.5 * (r[0, :2] + r[-1, :2])
ax1.text(mid[0] + 0.6, mid[1] - 0.6, r"$\vec R$", color=RED, fontsize=14)
ax1.text(r[1, 0] + 0.3, r[1, 1] + 0.3, r"$b$", fontsize=12)
bare(ax1)

# Force-extension: kT = 4.11 pN nm at 298 K, P = 50 nm, Kuhn length b = 2P.
kT, P = 4.11, 50.0
b = 2 * P
z = np.linspace(0.001, 0.97, 60)          # relative extension x / L
F_wlc = kT / P * (0.25 / (1 - z) ** 2 - 0.25 + z)  # Marko-Siggia interpolation

# FJC: z = coth(y) - 1/y with y = F b / kT; invert numerically.
y = np.logspace(-3, 3, 4000)
zy = 1 / np.tanh(y) - 1 / y
F_fjc = np.interp(z, zy, y * kT / b)
F_hooke = 3 * kT / (2 * P) * z               # small-force (Gaussian) limit, same for both

ax2.plot(z, F_wlc, "-", color=BLUE, lw=2, label="worm-like chain")
ax2.plot(z, F_fjc, "--", color=RED, lw=2, label="freely jointed chain")
ax2.plot(z, F_hooke, ":", color=INK, lw=1.5, label="Gaussian spring")
ax2.set_yscale("log")
ax2.minorticks_off()
ax2.set_xlim(0, 1)
ax2.set_ylim(1e-3, 20)
ax2.axhline(kT / P, color=GREEN, lw=0.8)
ax2.text(0.02, kT / P * 1.15, r"$k_\mathrm{B}T/P$", color=GREEN, fontsize=11)
ax2.set_xlabel(r"relative extension $x/L$")
ax2.set_ylabel(r"force $f$ (pN)")
ax2.legend(loc="upper left", fontsize=9, bbox_to_anchor=(0.0, 0.93))

fig.tight_layout()
save(fig)

# Keep the SVG small: drop the DOCTYPE line (the wiki checks reject it) and round coordinates.
out = Path(__file__).with_suffix(".svg")
svg = out.read_text()
start = svg.find("<!DOCTYPE")
if start >= 0:
    svg = svg[:start] + svg[svg.find(">", start) + 2:]
svg = re.sub(r"\b(\d{2,}\.\d{2})\d+", r"\1", svg)  # page coordinates only, not glyph scales
out.write_text(svg)
