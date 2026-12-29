"""Spectral radiance leaving a sunlit airless surface at 1 au: reflected sunlight (Sun as a 5772 K
blackbody, illustrative albedo 0.1, Lambertian surface) against thermal emission (emissivity 0.95) for
surface temperatures of 390 K (illustrative lunar noon) and 250 K. Reflection dominates at short
wavelengths and thermal emission at long ones, crossing near 3 and 5 micrometres.
Used by planetary-science/surfaces-and-impacts/remote-sensing-of-planetary-surfaces."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, OCHRE, save

plt.rcParams["svg.fonttype"] = "none"
h, c, k = 6.626e-34, 2.998e8, 1.381e-23
B = lambda l, T: 2 * h * c**2 / l**5 / np.expm1(h * c / (l * k * T))
l = np.logspace(np.log10(0.3e-6), np.log10(50e-6), 70)
refl = 0.1 * B(l, 5772) * (6.957e8 / 1.496e11) ** 2
fig, ax = plt.subplots(figsize=(6.2, 3.7))
um = l * 1e6
ax.plot(um, refl * 1e-6, color=OCHRE, lw=2)
ax.plot(um, 0.95 * B(l, 390) * 1e-6, color=RED, lw=2)
ax.plot(um, 0.95 * B(l, 250) * 1e-6, color=BLUE, lw=2, ls="--")
ax.text(0.35, 2.5e2, "reflected sunlight", color=OCHRE, fontsize=12)
ax.text(8, 2.5e2, "emitted, 390 K", color=RED, fontsize=12)
ax.text(48, 6e-2, "emitted, 250 K", color=BLUE, fontsize=12, ha="right")
ax.set_xscale("log"); ax.set_yscale("log")
ax.set_xlim(0.3, 50); ax.set_ylim(1e-3, 1e3)
ax.set_xticks([0.5, 1, 2, 5, 10, 20, 50]); ax.set_xticklabels(["0.5", "1", "2", "5", "10", "20", "50"])
ax.set_yticks([1e-2, 1, 1e2]); ax.set_yticklabels(["0.01", "1", "100"]); ax.minorticks_off()
ax.set_xlabel("wavelength (µm)")
ax.set_ylabel("radiance (W m⁻² sr⁻¹ µm⁻¹)")
fig.tight_layout()
save(fig)
