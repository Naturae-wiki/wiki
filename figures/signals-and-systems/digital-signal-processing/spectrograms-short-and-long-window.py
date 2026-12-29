import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, arrow, bare, save

FS, F1, F2 = 8000, 1000, 1060            # Hz
n = np.arange(int(0.5 * FS))
x = np.cos(2 * np.pi * F1 * n / FS) + np.cos(2 * np.pi * F2 * n / FS)
for t0 in (0.24, 0.26):
    x[int(t0 * FS)] += 25


def stft(length, hop, nfft):
    w = 0.5 - 0.5 * np.cos(2 * np.pi * np.arange(length) / length)
    starts = np.arange(int(0.14 * FS) - length // 2, int(0.36 * FS) - length // 2 + 1, hop)
    s = np.array([np.fft.rfft(w * x[i:i + length], nfft) for i in starts]).T
    return (starts + length / 2) / FS, np.fft.rfftfreq(nfft, 1 / FS), 2 * np.abs(s) / w.sum()


fig, axes = plt.subplots(1, 2, figsize=(6.8, 3.7), sharey=True)
for ax, length in zip(axes, (64, 512)):
    t, f, s = stft(length, 16, 1024)
    keep = (f >= 700) & (f <= 1700)
    db = np.clip(20 * np.log10(s[keep] + 1e-9), -30, 6)
    im = ax.imshow(db, origin="lower", aspect="auto", cmap="Greys", interpolation="none",
                   extent=(t[0] * 1000 - 140, t[-1] * 1000 - 140, 0.7, 1.7), vmin=-30, vmax=6)
    ax.set_title(f"window {length * 1000 // FS} ms", loc="left")
    ax.set(xlabel="time (ms)", xticks=(0, 100, 200))
axes[0].set_ylabel("frequency (kHz)")
axes[0].set_yticks((0.8, 1.0, 1.2, 1.4, 1.6))
fig.tight_layout()
fig.colorbar(im, ax=axes, label="level (dB)", ticks=(-30, -18, -6, 6), pad=0.02)
save(fig)
