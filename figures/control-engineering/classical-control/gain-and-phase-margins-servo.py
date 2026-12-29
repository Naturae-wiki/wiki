"""Bode plot of 4/(s(0.5s+1)(0.1s+1)) with its margins, and closed-loop steps for three gains."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

fig = plt.figure(figsize=(11.5, 5.4))
g = fig.add_gridspec(2, 2)
m, p, t = fig.add_subplot(g[0, 0]), fig.add_subplot(g[1, 0]), fig.add_subplot(g[:, 1])


def L(w, k=4):
    s = 1j * w
    return k / (s * (0.5 * s + 1) * (0.1 * s + 1))


def phase(w):
    return -90 - np.degrees(np.arctan(0.5 * w) + np.arctan(0.1 * w))


w = np.logspace(np.log10(0.3), np.log10(30), 24)
wc, wp = 2.4541, 20 ** 0.5
m.semilogx(w, 20 * np.log10(abs(L(w))), color=BLUE)
p.semilogx(w, phase(w), color=BLUE)
m.axhline(0, color=INK, lw=0.8)
p.axhline(-180, color=INK, lw=0.8)
for ax in (m, p):
    ax.axvline(wc, color=INK, ls=":", lw=1.2)
    ax.axvline(wp, color=INK, ls="--", lw=1)
    ax.set_xlim(0.3, 30)
    ax.set_xticks([1, 10], ["1", "10"])
    ax.minorticks_off()
    ax.grid(False)
m.plot([wp, wp], [0, 20 * np.log10(abs(L(wp)))], color=RED, lw=5, solid_capstyle="butt")
p.plot([wc, wc], [-180, phase(wc)], color=RED, lw=5, solid_capstyle="butt")
m.text(wp * 1.12, 6, "gain margin 9.5 dB", color=RED)
p.text(wc / 1.12, -172, "phase margin 25°", color=RED, ha="right")
m.set(ylabel=r"$|L|$ (dB)", ylim=(-50, 30))
m.set_yticks([-40, 0])
p.set(ylabel="phase (°)", ylim=(-250, -90), xlabel="ω (rad/s)")
p.set_yticks([-240, -180, -120])

x = np.linspace(0, 6, 70)
for k, c, ls in ((2, BLUE, "-"), (4, INK, "--"), (8, RED, "-.")):
    den = np.array([1, 12, 20, 20 * k], float)
    r = np.roots(den)
    y = 1 + sum(20 * k / (q * np.polyval(np.polyder(den), q)) * np.exp(q * x) for q in r).real
    pm = {2: 43, 4: 25, 8: 9}[k]
    t.plot(x, y, color=c, ls=ls, label=f"gain {k}, margin {pm}°")
t.axhline(1, color=INK, lw=0.6)
t.set(xlabel="time (s)", ylabel="step response", xlim=(0, 6), ylim=(0, 2.3))
t.set_xticks([0, 2, 4, 6])
t.set_yticks([0, 1, 2])
m.tick_params(labelbottom=False)
t.legend(frameon=False, loc="upper right")
fig.tight_layout()
save(fig)
