"""Zeeman signal of a model Fe I 617.33 nm line (Gaussian, depth 0.6, width 10 pm at half depth)
in a field along the line of sight: intensity, circular polarization, and the signal of a
one-wavelength magnetograph against field strength. Used by solar-magnetography.md."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

SIGMA, DEPTH = 10 / 2.3548, 0.6                      # pm, fraction of the continuum
K = 9.27401e-24 / (6.62607e-34 * 2.99792e8)          # mu_B/hc in 1/(m T)
shift = lambda B: K * 2.5 * 617.3343e-9**2 * B * 1e12  # pm, B in tesla
line = lambda x: DEPTH * np.exp(-x**2 / (2 * SIGMA**2))


def stokes(x, B):
    a, b = line(x - shift(B)), line(x + shift(B))
    return 1 - (a + b) / 2, (b - a) / 2


plt.rcParams.update({"svg.fonttype": "none", "font.size": 12, "axes.labelsize": 12, "xtick.labelsize": 12, "ytick.labelsize": 12,
                     "axes.titlesize": 12.5, "legend.fontsize": 12})
fig, ax = plt.subplots(1, 3, figsize=(10.4, 3.7))
x = np.linspace(-30, 30, 81)
for B, c, s, n in ((0, INK, ":", "no field"), (0.03, BLUE, "-", "0.03 T"), (0.3, RED, "--", "0.3 T")):
    i, v = stokes(x, B)
    ax[0].plot(x, i, s, color=c, label=n)
    ax[1].plot(x, v, s, color=c, label=n)
ax[0].set(title="Intensity $I$", ylim=(0.3, 1.38), yticks=[0.4, 0.6, 0.8, 1])
ax[1].set(title="Circular polarization $V$", ylim=(-0.36, 0.62), yticks=[-0.3, 0, 0.3])
for a in ax[:2]:
    a.set(xlabel="distance from line centre (pm)", xticks=[-20, 0, 20])
ax[0].legend(loc="upper center", ncol=2, frameon=False, columnspacing=1, handlelength=1.6)
ax[1].legend(loc="upper left", ncol=2, frameon=False, columnspacing=1, handlelength=1.6)
B = np.linspace(0, 0.4, 41)
ax[2].plot(B, stokes(-SIGMA, B)[1], color=INK, label="exact")
b = np.array([0, 0.12])
ax[2].plot(b, DEPTH * np.exp(-0.5) / SIGMA * shift(b), "--", color=BLUE, label="weak-field formula")
ax[2].set(title="$V$ at one fixed wavelength", xlabel="field along the line of sight (T)", ylim=(0, 0.72),
          yticks=[0, 0.2, 0.4], xticks=[0, 0.1, 0.2, 0.3, 0.4])
ax[2].legend(loc="upper right", frameon=False)
fig.tight_layout()
save(fig)
