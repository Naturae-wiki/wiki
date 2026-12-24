"""A Barker-13 pulse in white noise with one unit of rms noise per sample, before and after the matched filter."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

s = np.array([1, 1, 1, 1, 1, -1, -1, 1, 1, -1, 1, -1, 1.0])
n, n0 = np.arange(70), 25
clean = np.zeros(70)
clean[n0:n0 + 13] = s
x = clean + np.random.default_rng(5).normal(0, 1, 70)
y, y0 = (np.convolve(v, s[::-1])[:70] for v in (x, clean))
print("peak", y[37], "at", y.argmax(), "largest other", np.delete(abs(y), 37).max(),
      "clean peak", y0[37], "clean other", np.delete(abs(y0), 37).max(), "max |x|", abs(x).max(), abs(x).argmax())
fig, ax = plt.subplots(3, 1, figsize=(8, 6.6), sharex=True)
ax[0].vlines(n, 0, clean, color=BLUE, lw=2)
ax[0].set(ylabel="pulse", ylim=(-1.6, 1.6))
ax[1].plot(n, x, color=INK, lw=1)
ax[1].set(ylabel="received", ylim=(-3.8, 3.8))
ax[2].plot(n, y, color=INK, lw=1.3, label="noisy")
ax[2].plot(n, y0, "--", color=RED, lw=1.6, label="pulse")
ax[2].axvline(37, color=BLUE, lw=0.8, ls=":")
ax[2].set(ylabel="output", xlabel="sample number", xlim=(-1, 70), xticks=[0, 25, 37, 50, 69])
ax[2].legend(loc="upper left")
for a in ax:
    a.axhline(0, color=INK, lw=0.5)
fig.tight_layout()
save(fig)
