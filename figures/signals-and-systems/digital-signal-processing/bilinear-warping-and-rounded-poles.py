import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

fig, (a, b) = plt.subplots(1, 2, figsize=(9.2, 4.3))

# Left: second-order Butterworth, 1 kHz, sampled at 8 kHz
FS, FC = 8.0, 1.0  # kHz
f = np.linspace(0.05, 3.95, 45)
warped = np.tan(np.pi * f / FS) / np.tan(np.pi * FC / FS)
a.plot(f, -10 * np.log10(1 + (f / FC) ** 4), color=INK, ls="--", lw=1.5, label="analogue")
a.plot(f, -10 * np.log10(1 + warped ** 4), color=BLUE, lw=1.9, label="digital")
a.plot([1], [-10 * np.log10(2)], "o", color=RED, ms=6)
a.annotate("1 kHz, $-3$ dB", (1, -3), xytext=(1.35, -2.5), color=RED, fontsize=10)
a.set(xlabel="frequency (kHz)", ylabel="gain (dB)", xlim=(0, 4), ylim=(-50, 3), yticks=[-40, -20, 0])
a.legend(loc="lower left", frameon=False)

# Right: fourth-order Butterworth, 100 Hz at 8 kHz, coefficients rounded to 12 fractional bits
k = np.tan(np.pi * 100 / 8000)
s = k * np.exp(1j * np.pi * np.array([5, 7, 9, 11]) / 8)
p = (1 + s) / (1 - s)
q = 2.0 ** -12
r = np.roots(np.round(np.poly(p).real / q) * q)
sos = [np.round(np.poly([p[i], p[3 - i]]).real / q) * q for i in (0, 1)]
rs = np.concatenate([np.roots(c) for c in sos])
th = np.linspace(-0.2, 0.2, 15)
b.plot(np.cos(th), np.sin(th), color=INK, lw=1.2)
b.plot(p.real, p.imag, "x", color=INK, ms=9, mew=1.8, label="exact")
b.plot(rs.real, rs.imag, "o", mfc="none", color=BLUE, ms=13, label="rounded, sections")
b.plot(r.real, r.imag, "s", color=RED, ms=6, label="rounded, direct")
b.text(0.978, 0.128, "unit circle", ha="right", fontsize=10)
b.set(xlabel=r"Re $z$", ylabel=r"Im $z$", xlim=(0.85, 1.05), ylim=(-0.15, 0.15), xticks=[0.9, 1], yticks=[-0.1, 0, 0.1])
b.set_aspect("equal")
b.legend(loc="upper left", bbox_to_anchor=(1.02, 0.75), frameon=False, fontsize=9)
fig.tight_layout()
save(fig)
