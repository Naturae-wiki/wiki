"""Two projections of the same mock sample, for the page
extragalactic-astronomy/distances-and-scaling-relations/faber-jackson-relation-and-fundamental-plane.

110 mock early-type galaxies are drawn from the three-dimensional Gaussian fitted to the DESI DR1 sample
(arXiv:2512.03226, fiducial fit: a, b, means and the three widths; same axes as in the page's code).
Left: luminosity against velocity dispersion (Faber-Jackson). Right: the fundamental plane seen edge-on.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

plt.rcParams["svg.fonttype"] = "none"  # real text keeps the file small
a, b, mean = 1.17, -0.803, np.array([0.257, 2.132, 2.458])
V = np.array([[1, -a, -b], [1, 0, 1 / b], [-1 / b, -(1 + b * b) / (a * b), 1]])
V /= np.linalg.norm(V, axis=1)[:, None]
rng = np.random.default_rng(4)
r, s, i = (mean + (rng.normal(size=(110, 3)) * [0.0582, 0.456, 0.227]) @ V).T
c = mean @ [1, -a, -b]

fig, (p, q) = plt.subplots(1, 2, figsize=(8.6, 4.1))
kw = dict(marker="o", ls="", ms=3.2, mew=0, alpha=0.75)
C = V.T @ np.diag(np.array([0.0582, 0.456, 0.227])**2) @ V
g = np.array([2, 0, 1])
slope = g @ C[:, 1] / C[1, 1]
L0 = np.log10(2 * np.pi) + 6
x = np.array([1.75, 2.55])
p.plot(s, L0 + 2 * r + i, color=BLUE, **kw)
p.plot(x, L0 + g @ mean + slope * (x - mean[1]), color=INK, lw=1.6)
x4 = np.array([1.95, 2.36])
p.plot(x4, L0 + g @ mean + 4 * (x4 - mean[1]), color=RED, lw=1.6, ls="--")
p.text(2.24, 10.72, "slope 4", ha="right", color=RED, fontsize=12, va="center")
p.text(2.50, 10.24, f"slope {slope:.1f}", color=INK, fontsize=12, va="center")
p.set(xlim=(1.65, 2.72), ylim=(8.4, 11.1), xticks=np.log10([50, 100, 200, 400]), xticklabels=["50", "100", "200", "400"],
      yticks=[9, 10, 11], yticklabels=["10⁹", "10¹⁰", "10¹¹"],
      xlabel="velocity dispersion σ (km/s)", ylabel="luminosity (h⁻² L_sun)", title="Faber-Jackson")
q.plot(a * s + b * i + c, r, color=BLUE, **kw)
q.plot([-0.5, 1.1], [-0.5, 1.1], color=INK, lw=1.6)
lg = np.log10([0.5, 1, 2, 5, 10])
q.set(xlim=(-0.55, 1.15), ylim=(-0.55, 1.15), xticks=lg, yticks=lg, xticklabels=["0.5", "1", "2", "5", "10"],
      yticklabels=["0.5", "1", "2", "5", "10"], xlabel="radius predicted from σ and I (kpc/h)",
      ylabel="true radius (kpc/h)", title="Fundamental plane, edge-on")
q.text(0.5, 0.95, "equal", fontsize=12, ha="right")
q.annotate("", xy=(0.88, 0.9), xytext=(0.52, 0.985), arrowprops=dict(arrowstyle="-", color=INK, lw=1))
fig.tight_layout(w_pad=3)
save(fig)
