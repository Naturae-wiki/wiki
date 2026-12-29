import re
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

fs, fc, M = 8000, 1000, 66
n = np.arange(M + 1)
ideal = 2 * fc / fs * np.sinc(2 * fc / fs * (n - M / 2))
fig, (a, b) = plt.subplots(2, 1, figsize=(7, 7))

h = ideal * np.hamming(M + 1)
h /= h.sum()
a.axhline(0, color=INK, lw=0.8)
# stems as one broken line, to keep the SVG small
a.plot(np.repeat(n, 3), np.ravel(np.column_stack([0 * h, h, np.nan * h])), color=BLUE, lw=3, solid_capstyle="butt")
a.axvline(M / 2, color=INK, lw=0.8, ls=":")
a.text(M / 2 + 1.2, 0.27, "axis of symmetry", fontsize=9)
a.set(xlabel="index n", ylabel="coefficient h[n]", xlim=(-1, 67), ylim=(-0.07, 0.3))

f = np.linspace(0, 4000, 201)
E = np.exp(-2j * np.pi * np.outer(f / fs, n))
for w, c, ls, lw, lab in ((np.ones(M + 1), RED, "--", 1.1, "rectangular"), (np.hamming(M + 1), BLUE, "-", 1.7, "Hamming")):
    g = ideal * w
    b.plot(f, 20 * np.log10(np.maximum(abs(E @ g / g.sum()), 1e-6)), color=c, ls=ls, lw=lw, label=lab)
b.plot([1200, 1200, 4000], [6, -50, -50], color=INK, lw=1)
b.text(1260, -13, "below -50 dB", fontsize=9)
b.set(xlabel="frequency (Hz)", ylabel="gain (dB)", xlim=(0, 4000), ylim=(-90, 8))
b.set_yticks([0, -30, -60, -90])
a.set_xticks([0, 33, 66])
b.legend(loc="upper right", frameon=False, fontsize=9)
fig.tight_layout()
save(fig)

# Two decimals are enough for the coordinates: this makes the SVG much smaller
svg = Path(__file__).with_suffix(".svg")
text = re.sub(r"\d+\.\d{3,}", lambda m: f"{float(m[0]):.2f}" if float(m[0]) >= 1 else m[0], svg.read_text())
svg.write_text(re.sub(r"\n\s+", "\n", text))
