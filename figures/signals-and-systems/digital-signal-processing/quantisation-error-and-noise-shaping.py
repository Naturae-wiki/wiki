import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

fig, (a, b) = plt.subplots(1, 2, figsize=(9.2, 4.2))

# Left: a sine rounded to multiples of one step
n = np.arange(21)
x = 3.4 * np.sin(2 * np.pi * n / 20)
y = np.round(x)
a.plot(n, x, color=INK, lw=1.4, label="input")
a.step(n, y, where="mid", color=BLUE, lw=1.6, label="rounded")
a.vlines(n, -5.5, -5.5 + (y - x), color=RED, lw=2)
a.axhline(-5.5, color=RED, lw=0.8)
a.text(20, -4.75, "error", color=RED, ha="right")
a.set(xlabel="sample number", ylabel=r"value / $\Delta$", ylim=(-6.4, 4.4), yticks=[-3, 0, 3], xticks=[0, 10, 20])
a.legend(loc="upper right", frameon=False)

# Right: in-band noise relative to sampling at the Nyquist rate
R = 2.0 ** np.arange(0, 9)
shaped = -10 * np.log10(2 / R * (1 - np.sinc(1 / R)))
b.plot(R, 10 * np.log10(R), "o-", color=INK, lw=1.5, label="no shaping")
b.plot(R, shaped, "s-", color=BLUE, lw=1.8, label="first-order shaping")
b.axhline(0, color=INK, lw=0.7, ls=":")
b.set_xscale("log", base=2)
b.set_xticks([1, 4, 16, 64, 256], ["1", "4", "16", "64", "256"])
b.set(xlabel="oversampling ratio $R$", ylabel="SNR improvement (dB)", ylim=(-8, 72), yticks=[0, 30, 60])
b.legend(loc="upper left", fontsize=10, frameon=False)
fig.tight_layout()
save(fig)
