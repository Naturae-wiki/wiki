import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

FS = 8.0  # sampling rate in kHz
fig, (a, b) = plt.subplots(2, 1, figsize=(7, 6.4))

# Top: two tones that share the same samples
t = np.linspace(0, 1, 121)  # ms
n = np.arange(9)
a.plot(t, np.cos(2 * np.pi * 5 * t), color=RED, ls="--", lw=1.4, label="5 kHz input")
a.plot(t, np.cos(2 * np.pi * 3 * t), color=BLUE, lw=1.8, label="3 kHz alias")
a.plot(n / FS, np.cos(2 * np.pi * 5 * n / FS), "o", color=INK, ms=6, label="samples")
a.set(xlabel="time (ms)", ylabel="value", xlim=(-0.02, 1.02), ylim=(-1.15, 1.6), yticks=[-1, 0, 1])
a.legend(loc="upper center", ncol=3, frameon=False, fontsize=9)

# Bottom: zero-order hold gain, and the lines it leaves for a 1 kHz tone
f = np.linspace(0, 20, 101)
b.plot(f, np.abs(np.sinc(f / FS)), color=BLUE, lw=1.8, label="hold")
b.plot([0, 4, 4, 20], [1, 1, 0, 0], color=INK, ls="--", lw=1.3, label="ideal")
lines = np.array([1, 7, 9, 15, 17])
b.vlines(lines, 0, np.abs(np.sinc(lines / FS)), color=RED, lw=2.4, label="output, 1 kHz tone")
b.plot(lines, np.abs(np.sinc(lines / FS)), "s", color=RED, ms=5)
b.set(xlabel="frequency (kHz)", ylabel="gain", xlim=(0, 20), ylim=(0, 1.12), yticks=[0, 0.5, 1], xticks=[0, 4, 8, 12, 16, 20])
b.legend(loc="upper right", frameon=False, fontsize=9)
fig.tight_layout()
save(fig)
