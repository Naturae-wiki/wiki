import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, save

# Left: closed-loop gains. Right: output frequency after the divider goes from 100 to 101.
fig, (b, c) = plt.subplots(1, 2, figsize=(9.5, 3.9))
z = 2**-.5
x = np.logspace(-1, 1.3, 40); s = 1j * x
H = (2 * z * s + 1) / (s * s + 2 * z * s + 1)
b.semilogx(x * 10, 20 * np.log10(abs(H)), color=BLUE, lw=2); b.semilogx(x * 10, 20 * np.log10(abs(1 - H)), "--", color=RED, lw=2)
b.text(1.2, 3.5, "$H$: reference", color=BLUE); b.text(2.6, -29, "$1-H$: VCO", color=RED)
b.set(xlabel="frequency (kHz)", ylabel="gain (dB)", ylim=(-40, 8), xlim=(1, 200), yticks=[-40, -20, 0])
b.set_xticks([1, 10, 100], ["1", "10", "100"]); b.minorticks_off()

w = 2 * np.pi * 9950.4; t = np.linspace(0, 200e-6, 55)
for z, st, col in ((.3, "--", RED), (.7036, "-", BLUE)):
    r = (1 - z * z)**.5; wd = w * r
    e = np.exp(-z * w * t) * (np.cos(wd * t) - z / r * np.sin(wd * t))
    c.plot(t * 1e6, 101 - e, st, color=col, lw=2)
c.axhline(101, color=INK, lw=.8, ls=":")
c.annotate(r"$\zeta=0.30$", (47, 101.45), (75, 101.52), color=RED, va="center")
c.annotate(r"$\zeta=0.70$", (60, 101.1), (22, 100.5), color=BLUE)
c.set(xlabel="time (µs)", ylabel="output frequency (MHz)", xticks=[0, 50, 100, 150, 200], yticks=[100, 100.5, 101, 101.5], xlim=(0, 200), ylim=(99.95, 101.7))
fig.tight_layout(); save(fig)
