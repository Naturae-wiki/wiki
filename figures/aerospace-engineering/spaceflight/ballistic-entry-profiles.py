"""Ballistic entry, exponential atmosphere: speed against altitude for two bodies, and deceleration and heating of the blunt one."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, arrow, bare, save

vE, H, r0, sg = 7500.0, 7200.0, 1.225, np.sin(np.radians(20))
h = np.linspace(0, 80e3, 81)
rho = r0 * np.exp(-h / H)


def v(b, rho):
    return vE * np.exp(-rho * H / (2 * b * sg))


fig, (ax, bx) = plt.subplots(1, 2, figsize=(10.4, 4.4), sharey=True)
for b, c, ls, nm in [(100, INK, "-", "blunt"), (2000, BLUE, "--", "slender")]:
    ax.plot(v(b, rho) / 1e3, h / 1e3, color=c, ls=ls, label=nm)
    ra, rq = b * sg / H, b * sg / 3 / H
    ax.plot(v(b, ra) / 1e3, H * np.log(r0 / ra) / 1e3, "o", color=RED, ms=7)
    ax.plot(v(b, rq) / 1e3, H * np.log(r0 / rq) / 1e3, "^", color=RED, ms=8)
ax.plot([], [], "^", color=RED, ms=8, label="peak heating")
ax.plot([], [], "o", color=RED, ms=7, label="peak deceleration")
ax.set_xlim(0, 8)
ax.set_xticks([0, 2, 4, 6, 8])
ax.set_yticks([0, 20, 40, 60, 80])
ax.set_ylim(0, 80)
ax.set_xlabel("speed, km/s")
ax.set_ylabel("altitude, km")
ax.legend(frameon=False, loc="upper left")
b, rn = 100, 0.6
a = rho * v(b, rho)**2 / (2 * b)
q = 1.74e-4 * np.sqrt(rho / rn) * v(b, rho)**3
bx.plot(a / a.max(), h / 1e3, color=INK, label="deceleration")
bx.plot(q / q.max(), h / 1e3, color=RED, ls="--", label="heat flux")
bx.set_xlim(0, 1.1)
bx.set_xlabel("fraction of peak value")
bx.set_xticks([0, 0.5, 1])
bx.legend(frameon=False, loc="lower right")
fig.tight_layout()
save(fig)
