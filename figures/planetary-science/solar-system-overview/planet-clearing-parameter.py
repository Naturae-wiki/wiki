"""Mass against semi-major axis for the eight planets and five dwarf planets, with lines of equal
clearing parameter (mass squared over orbital period). Data: OpenStax Astronomy 2e, Appendix F.
Used by planetary-science/solar-system-overview/classification-of-solar-system-bodies."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

planets = {"Mercury": (0.39, 0.055), "Venus": (0.72, 0.815), "Earth": (1.0, 1.0), "Mars": (1.52, 0.11),
           "Jupiter": (5.20, 318), "Saturn": (9.54, 95.2), "Uranus": (19.19, 14.5), "Neptune": (30.06, 17.2)}
dwarfs = {"Ceres": (2.77, 0.0002), "Pluto": (39.5, 0.0024), "Haumea": (43.1, 0.0007),
          "Makemake": (45.8, 0.0005), "Eris": (68.0, 0.0028)}

plt.rcParams["svg.fonttype"] = "none"
fig, ax = plt.subplots(figsize=(6.4, 4.4))
a = np.array([0.2, 150])
for lam, lab in [(1, "Λ = Λ of Earth"), (1e-4, "10⁻⁴"), (1e-8, "10⁻⁸")]:
    ax.plot(a, np.sqrt(lam) * a ** 0.75, color="#8a837c", lw=1, ls="--")
    xl, ha = (0.23, "left") if lam == 1 else (150, "right")
    ax.text(xl, np.sqrt(lam) * xl ** 0.75 * 0.35, lab, color="#5a544e", fontsize=11, ha=ha)
poff = {"Venus": (0.5, 1.7), "Uranus": (0.45, 0.25), "Neptune": (1.15, 1.5), "Earth": (1.15, 0.45)}
for n, (x, m) in planets.items():
    ax.plot(x, m, "o", color=BLUE, ms=7)
    fx, fy = poff.get(n, (1.12, 0.62))
    ax.text(x * fx, m * fy, n, fontsize=11, color=INK)
for n, (x, m) in dwarfs.items():
    ax.plot(x, m, "s", color=RED, ms=6, mfc="white", mew=1.6)
off = {"Pluto": (0.55, 2.0), "Haumea": (1.12, 0.95), "Makemake": (0.5, 0.35), "Eris": (0.8, 2.3), "Ceres": (1.12, 0.62)}
for n, (x, m) in dwarfs.items():
    fx, fy = off[n]
    ax.text(x * fx, m * fy, n, fontsize=11, color=RED)
ax.set_xscale("log"); ax.set_yscale("log")
ax.set_xlim(0.2, 150); ax.set_ylim(3e-5, 3e3)
ax.set_xlabel("semi-major axis (AU)"); ax.set_ylabel("mass (Earth masses)")
ax.plot([], [], "o", color=BLUE, label="planet"); ax.plot([], [], "s", color=RED, mfc="white", label="dwarf planet")
ax.legend(loc="upper right", frameon=False, fontsize=11)
save(fig)
