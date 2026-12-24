import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

x = np.array([1, 2, 0, -1])
fig, (a, b) = plt.subplots(2, 1, figsize=(7, 6.4))

# Top: the transform of the sequence and its samples with and without zero padding
nu = np.linspace(0, 1, 161)
X = sum(v * np.exp(-2j * np.pi * nu * n) for n, v in enumerate(x))
a.plot(nu, np.abs(X), color=BLUE, lw=1.6, label="discrete-time transform")
a.plot(np.arange(16) / 16, np.abs(np.fft.fft(x, 16)), "o", mfc="none", color=INK, ms=6, label="padded to 16")
a.plot(np.arange(4) / 4, np.abs(np.fft.fft(x)), "s", color=RED, ms=8, label="4-point DFT")
a.set(xlabel="cycles per sample, $k/N$", ylabel="magnitude", xlim=(-0.02, 1.02), ylim=(-0.15, 4.3))
a.legend(loc="upper center", ncol=3, frameon=False, fontsize=9)

# Bottom: linear and circular convolution with h = (1, 1)
lin = np.convolve(x, [1, 1])
cir = np.fft.ifft(np.fft.fft(x) * np.fft.fft([1, 1], 4)).real
b.axhline(0, color=INK, lw=0.8)
b.vlines(np.arange(5) - 0.08, 0, lin, color=BLUE, lw=2)
b.plot(np.arange(5) - 0.08, lin, "o", color=BLUE, ms=7, label="linear")
b.vlines(np.arange(4) + 0.08, 0, cir, color=RED, lw=2, ls="--")
b.plot(np.arange(4) + 0.08, cir, "s", color=RED, ms=7, label="circular, $N = 4$")
b.set(xlabel="index $n$", ylabel="output", xticks=range(5), xlim=(-0.4, 4.5), ylim=(-1.5, 3.6))
b.legend(loc="upper right", frameon=False, fontsize=9)
fig.tight_layout()
save(fig)
