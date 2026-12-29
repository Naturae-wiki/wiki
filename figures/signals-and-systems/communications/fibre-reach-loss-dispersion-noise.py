"""Reach of an unamplified fibre link against symbol rate, and signal-to-noise ratio of an amplified line."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

C, H, LAM, D = 299792458.0, 6.62607015e-34, 1550e-9, 17e-6      # D in s/m^2
fig, (a, b) = plt.subplots(1, 2, figsize=(11, 4.6))

r = np.logspace(9, 11, 5)                                        # symbol rate, Bd
disp = C / (D * LAM**2 * r**2) / 1e3                             # spread equal to one symbol, km
loss = (0 + 28 - 10 * np.log10(r / 1e10) - 3) / 0.20             # km
a.loglog(r / 1e9, loss, color=BLUE)
a.loglog(r / 1e9, disp, color=RED, ls="--")
a.text(1.1, 85, "loss limit", color=BLUE)
a.text(13, 2.5, "dispersion\nlimit", color=RED, ha="right")
a.plot([10, 10], [125, 73.4], "o", color=INK)
a.annotate("125 km", (10, 125), (17, 330), arrowprops=dict(arrowstyle="-", color=INK, lw=0.8))
a.annotate("73 km", (10, 73.4), (3, 25), arrowprops=dict(arrowstyle="-", color=INK, lw=0.8))
a.set(xlabel="symbol rate (GBd)", ylabel="reach (km)", xlim=(1, 100), ylim=(1, 1000), title="No amplifier")
a.set_xticks([1, 10, 100], ["1", "10", "100"])
a.set_yticks([1, 10, 100, 1000], ["1", "10", "100", "1000"])
a.minorticks_off()

N = np.array([1, 2, 5, 10, 15, 20, 30, 50])
hfr = 10 * np.log10(H * C / LAM * 32e9 * 1e3)                    # dBm
snr = 0 - 16 - 5 - 10 * np.log10(N) - hfr
b.semilogx(N * 80, snr, color=BLUE, marker="o", ms=4)
for y, s in ((9.80, "QPSK"), (16.54, "16-QAM"), (22.549, "64-QAM")):
    b.axhline(y, color=RED, ls="--", lw=1.2)
    b.text(85, y + 0.4, s + ": %.1f" % y, color=RED)
b.set(xlabel="length (km)", ylabel="SNR (dB)", xlim=(75, 4500), ylim=(5, 35),
      title="Amplifier every 80 km")
b.set_xticks([80, 400, 1200, 4000], ["80", "400", "1200", "4000"])
b.set_yticks([10, 20, 30])
b.minorticks_off()
fig.tight_layout()
save(fig)
