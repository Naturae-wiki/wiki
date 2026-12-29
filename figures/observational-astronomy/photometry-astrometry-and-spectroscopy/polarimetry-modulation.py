"""Astronomical polarimetry: left, the intensity transmitted by an ideal analyser at angle psi,
I(psi)/I = (1 + q cos 2psi + u sin 2psi)/2, for light with p = 20 percent at angle 30 degrees
(exaggerated for visibility); right, the same light as a point in the normalised q-u plane, where
the distance from the origin is p and the polar angle is twice the polarization angle. Used by
observational-astronomy/photometry-astrometry-and-spectroscopy/astronomical-polarimetry."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, BLUE, RED, GREEN, save

p, th = 0.20, np.radians(30)
q, u = p * np.cos(2 * th), p * np.sin(2 * th)
psi = np.linspace(0, 180, 37)
I = 0.5 * (1 + q * np.cos(2 * np.radians(psi)) + u * np.sin(2 * np.radians(psi)))

fig, (a, b) = plt.subplots(1, 2, figsize=(7.6, 3.4), gridspec_kw={"width_ratios": [1.6, 1]})
a.plot(psi, I, color=BLUE, lw=2)
a.axhline(0.5, color=INK, lw=1, ls=":", label="unpolarized level")
a.legend(loc="lower left", fontsize=12, frameon=True, framealpha=1, edgecolor="white", facecolor="white")
a.axvline(30, color=RED, lw=1, ls="--")
a.text(34, 0.612, "maximum at θ = 30°", fontsize=12, color=RED, va="bottom")
a.set_xlabel("analyser angle ψ (degrees)")
a.set_ylabel("transmitted I(ψ) / I")
a.set_xticks([0, 45, 90, 135, 180])
a.set_yticks([0.4, 0.5, 0.6])
a.set_ylim(0.36, 0.65)

c = plt.Circle((0, 0), p, fill=False, color=INK, lw=0.8, ls=":")
b.add_patch(c)
b.axhline(0, color=INK, lw=0.8)
b.axvline(0, color=INK, lw=0.8)
b.annotate("", xy=(q, u), xytext=(0, 0), arrowprops=dict(arrowstyle="-|>", color=GREEN, lw=2))
b.text(q / 2 + 0.03, u / 2 - 0.02, "p", fontsize=13, color=GREEN)
ang = np.linspace(0, 2 * th, 10)
b.plot(0.05 * np.cos(ang), 0.05 * np.sin(ang), color=INK, lw=1)
b.text(0.06, 0.012, "2θ", fontsize=12)
b.set_xlim(-0.25, 0.25)
b.set_ylim(-0.25, 0.25)
b.set_aspect("equal")
b.set_xticks([-0.2, 0, 0.2])
b.set_yticks([-0.2, 0, 0.2])
b.set_xlabel("q = Q/I")
b.set_ylabel("u = U/I")
fig.tight_layout()
save(fig)
