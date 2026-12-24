"""Exact Bode plot and straight-line sketch of H = 100 (1+s/1000)/((1+s/10)(1+s/10000))."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

w = np.logspace(0, 6, 91)
H = 100 * (1 + 1j * w / 1e3) / ((1 + 1j * w / 10) * (1 + 1j * w / 1e4))


def gain_line(w):
    term = lambda c: 20 * np.log10(np.maximum(w / c, 1))
    return 40 - term(10) + term(1e3) - term(1e4)


def phase_line(w):
    term = lambda c: 45 * np.clip(np.log10(w / c) + 1, 0, 2)
    return -term(10) + term(1e3) - term(1e4)


fig, (a, b) = plt.subplots(2, 1, figsize=(7, 6.4), sharex=True, layout="constrained")
corners = np.array([1, 10, 1e3, 1e4, 1e6])
a.semilogx(corners, gain_line(corners), "--", color=RED, lw=1.6, label="straight lines")
a.semilogx(w, 20 * np.log10(abs(H)), color=BLUE, lw=2.2, label="exact")
a.set(ylabel="gain (dB)", ylim=(-45, 50), yticks=range(-40, 41, 20))
for c, m, t in [(10, "x", "pole"), (1e3, "o", "zero"), (1e4, "x", "pole")]:
    y = gain_line(np.array([c]))[0]
    a.plot(c, y, m, color=INK, ms=8, mfc="none", mew=1.8)
    a.annotate(t, (c, y), xytext=(4, 9), textcoords="offset points", color=INK)
a.text(130, 22, "−20 dB/decade", color=INK)
a.text(1.3e5, -18, "−20 dB/decade", color=INK)
a.legend(loc="lower left", frameon=False)
breaks = np.array([1, 10, 100, 1e3, 1e4, 1e5, 1e6])
b.semilogx(breaks, phase_line(breaks), "--", color=RED, lw=1.6)
b.semilogx(w, np.degrees(np.angle(H)), color=BLUE, lw=2.2)
b.set(ylabel="phase (degrees)", xlabel="angular frequency ω (rad/s)", ylim=(-100, 10),
      yticks=[-90, -45, 0], xlim=(1, 1e6))
for ax in (a, b):
    ax.minorticks_off()
    ax.grid(True, color=INK, alpha=0.15, lw=0.7)
save(fig)
