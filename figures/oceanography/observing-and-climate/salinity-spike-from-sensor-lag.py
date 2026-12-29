"""Salinity error caused by a thermometer slower than the conductivity cell."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

tau, w = 0.1, 0.5                      # lag (s), speed (m/s)
z = np.linspace(18, 27, 9001)
T = np.interp(z, [20, 25], [18, 16])
dz = z[1] - z[0]


def lagged(temp):
    """First-order response, marching in the direction of travel."""
    out = temp.copy()
    q = 1 - np.exp(-dz / (tau * w))
    for i in range(1, len(temp)):
        out[i] = out[i - 1] + q * (temp[i] - out[i - 1])
    return out


down = -0.9 * (lagged(T) - T)
up = -0.9 * (lagged(T[::-1])[::-1] - T)
s = slice(None, None, 50)
fig, (a, b) = plt.subplots(1, 2, figsize=(7.6, 3.8), sharey=True, layout="constrained")
a.plot(T[s], z[s], color=RED)
a.set_xlabel("temperature (°C)")
a.set_ylabel("depth (m)")
a.set_ylim(27, 18)
b.plot(down[s], z[s], color=BLUE)
b.plot(up[s], z[s], "--", color=OCHRE)
b.axvline(0, color=INK, lw=0.6)
b.text(-0.0165, 22.5, "down", color=BLUE)
b.text(0.0165, 22.5, "up", color=OCHRE, ha="right")
b.set_xlabel("error of computed salinity")
b.set_xticks([-0.02, -0.01, 0, 0.01, 0.02])
save(fig)
