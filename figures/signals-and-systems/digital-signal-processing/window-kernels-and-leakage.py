import re
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

N, fs = 100, 1000
n = np.arange(N)
rect, hann = np.ones(N), 0.5 - 0.5 * np.cos(2 * np.pi * n / N)
db = lambda a: 20 * np.log10(np.maximum(np.abs(a), 1e-6))
fig, (a, b) = plt.subplots(2, 1, figsize=(7, 7))

# Top: transforms of the two windows, normalised to their peaks
u = np.linspace(-6, 6, 145)
E = np.exp(-2j * np.pi * np.outer(u / N, n))
a.plot(u, db(E @ rect / N), color=RED, lw=1.3, ls="--", label="rectangular")
a.plot(u, db(E @ hann / hann.sum()), color=BLUE, lw=1.8, label="Hann")
a.set(xlabel="offset from the tone, in bins", ylabel="level (dB)", xlim=(-6, 6), ylim=(-90, 12), xticks=range(-6, 7, 2))
a.legend(loc="upper right", frameon=False, fontsize=9)

# Bottom: DFT of a strong tone between bins plus a weak tone
x = np.cos(2 * np.pi * 125 * n / fs) + 0.01 * np.cos(2 * np.pi * 230 * n / fs)
k = np.arange(36)
for w, c, m, ls, lab in ((rect, RED, "s", "--", "rectangular"), (hann, BLUE, "o", "-", "Hann")):
    b.plot(k * fs / N, db(2 * np.fft.fft(x * w)[k] / w.sum()), color=c, marker=m, ls=ls, ms=4, lw=1, label=lab)
b.annotate("weak tone, 230 Hz", (230, -39), (262, -14), color=INK, fontsize=9,
           arrowprops=dict(arrowstyle="-", color=INK, lw=0.8))
b.set(xlabel="frequency (Hz)", ylabel="amplitude (dB)", xlim=(0, 350), ylim=(-90, 12))
a.set_yticks([0, -30, -60, -90])
b.set_yticks([0, -30, -60, -90])
b.legend(loc="upper right", frameon=False, fontsize=9)
fig.tight_layout()
save(fig)

# Two decimals are enough for the coordinates: this makes the SVG much smaller
svg = Path(__file__).with_suffix(".svg")
text = re.sub(r"\d+\.\d{3,}", lambda m: f"{float(m[0]):.2f}" if float(m[0]) >= 1 else m[0], svg.read_text())
svg.write_text(re.sub(r"\n\s+", "\n", text))
