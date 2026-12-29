"""Overlapping chirp echoes of two targets 300 m apart, before and after the matched filter."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

T, B, c = 20.0, 2.0, 0.3  # us, MHz, km/us
t1, t2 = 0.0, 2.0  # delays of the two echoes, us (300 m)
s = lambda t: np.where((t >= 0) & (t <= T), np.exp(1j * np.pi * B / T * (t - T / 2) ** 2), 0)
fig, (a, b, d) = plt.subplots(3, 1, figsize=(8, 7.4), gridspec_kw=dict(height_ratios=[1, 0.35, 1.3]))
t = np.r_[-1, -0.001, np.linspace(0, 20, 201), 20.001, 23]
a.plot(t, s(t - t1).real, color=INK, lw=1.2)
a.set(xlim=(-1, 23), ylim=(-1.3, 1.3), ylabel="chirp", yticks=[-1, 0, 1], xticklabels=[])
for y, x, h, col in ((1.1, t1, "///", INK), (0.1, t2, "", BLUE)):
    b.add_patch(plt.Rectangle((x, y), T, 0.8, fc="white", ec=col, hatch=h, lw=1.2))
    b.text(x + T / 2, y + 0.4, "echo 1" if x == 0 else "echo 2", ha="center", va="center", bbox=dict(fc="white", ec="none", pad=1))
b.set(xlim=(-1, 23), ylim=(0, 2), yticks=[], xlabel=r"time after the first echo begins ($\mu$s)")

def comp(x):  # |x| < T, normalised compressed pulse with its phase (real for a centred chirp)
    w = np.clip(1 - abs(x) / T, 0, None)
    return w * np.sinc(B * x * w)
x = np.linspace(-6, 8, 197)
d.plot(x * c / 2 * 1000, abs(comp(x - t1) + comp(x - t2)), color=RED, lw=2)
tri = lambda x: np.clip(1 - abs(x) / T, 0, None)
z = np.array([-6, 0, 2, 8])
d.plot(z * 150, (tri(z) + tri(z - 2)) / 2, "--", color=BLUE, lw=1.6)
d.text(375, 0.72, "chirp", color=RED)
d.text(-880, 0.95, "plain pulse", color=BLUE)
d.set(xlim=(-900, 1200), ylim=(0, 1.1), xlabel="range relative to the first target (m)", ylabel="filter output", xticks=[-600, 0, 300, 900], yticks=[0, 1])
fig.tight_layout()
save(fig)
