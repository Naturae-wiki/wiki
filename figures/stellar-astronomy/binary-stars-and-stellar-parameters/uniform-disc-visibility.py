"""Fringe visibility of a uniform stellar disc against interferometer baseline, |2 J1(x)/x| with
x = pi theta B / lambda, at a wavelength of 700 nm, for angular diameters of 5.7 mas (the
Sirius example) and 2.8 mas. The first null falls at B = 1.22 lambda / theta.
Used by stellar-astronomy/binary-stars-and-stellar-parameters/measuring-stellar-radii.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save
from scipy.special import j1

plt.rcParams["svg.fonttype"] = "none"
lam = 700e-9
mas = np.pi / 180 / 3600 / 1000
B = np.linspace(0.01, 100, 120)
fig, ax = plt.subplots(figsize=(7, 3.8))
for th, col, ls, lab in [(5.7, BLUE, "-", "5.7 mas"), (2.8, RED, "--", "2.8 mas")]:
    x = np.pi * th * mas * B / lam
    ax.plot(B, np.abs(2 * j1(x) / x), color=col, ls=ls, lw=2, label=f"disc diameter {lab}")
    b0 = 1.22 * lam / (th * mas)
    ax.plot([b0], [0], "o", color=col, ms=6)
ax.annotate("first null of solid curve, 31 m", xy=(31, 0.01), xytext=(80, 0.4), fontsize=12, ha="center", color=INK, arrowprops=dict(arrowstyle="->", color=INK, lw=1))
ax.set_xlabel("baseline B (m), wavelength 700 nm")
ax.set_ylabel("fringe visibility")
ax.set_xlim(0, 100)
ax.set_ylim(0, 1.05)
ax.set_xticks([0, 25, 50, 75, 100])
ax.set_yticks([0, 0.5, 1])
ax.legend(frameon=False, fontsize=11, loc="upper right")
fig.tight_layout()
save(fig)
