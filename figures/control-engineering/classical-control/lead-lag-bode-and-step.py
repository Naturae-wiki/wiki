"""Motor plant 4/(s(s+2)) with gain 10, with a lead and with a lag: Bode plots and step responses."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

# open loops as (numerator, denominator); all have K_v = 20 1/s
D = [1, 2, 0]
LOOPS = [("gain", INK, ":", [40], D),
         ("lead", RED, "-", [40 / 4.5, 40], np.polymul(D, [1 / 18, 1])),
         ("lag", BLUE, "--", [40 / 0.15, 40], np.polymul(D, [1 / 0.015, 1]))]


def step(num, den, t):
    """Unit step response of num/(den + num) by partial fractions (simple poles)."""
    cl = np.polyadd(den, num)
    y = np.full(t.shape, np.polyval(num, 0) / np.polyval(cl, 0), dtype=complex)
    for p in np.roots(cl):
        y += np.polyval(num, p) / (p * np.polyval(np.polyder(cl), p)) * np.exp(p * t)
    return y.real


fig, (a, b, c) = plt.subplots(3, 1, figsize=(6.4, 8), layout="constrained")
w = np.logspace(-2.5, 2, 34)
t = 5 * np.linspace(0, 1, 62) ** 1.3
for name, col, ls, num, den in LOOPS:
    L = np.polyval(num, 1j * w) / np.polyval(den, 1j * w)
    a.semilogx(w, 20 * np.log10(abs(L)), ls, color=col, label=name)
    b.semilogx(w, np.degrees(np.unwrap(np.angle(L))), ls, color=col)
    c.plot(t, step(num, den, t), ls, color=col)
    wc = np.exp(np.interp(0, -np.log(abs(L)), np.log(w)))
    Lc = np.polyval(num, 1j * wc) / np.polyval(den, 1j * wc)
    a.plot(wc, 0, "o", color=col, ms=5)
    b.plot(wc, np.degrees(np.angle(Lc)), "o", color=col, ms=5)
a.axhline(0, color=INK, lw=0.7)
b.axhline(-180, color=INK, lw=0.7)
c.axhline(1, color=INK, lw=0.7)
a.set(ylabel="$|L|$ (dB)", ylim=(-50, 90), yticks=[-40, 0, 40, 80], xticks=[], xlim=(0.003, 100))
a.legend(loc="upper right")
b.set(ylabel="phase (deg)", xlabel="ω (rad/s)", yticks=[-180, -135, -90], ylim=(-188, -80), xlim=(0.003, 100))
c.set(ylabel="output", xlabel="time (s)", xlim=(0, 5), ylim=(0, 1.75), yticks=[0, 0.5, 1, 1.5], xticks=[0, 1, 2, 3, 4, 5])
a.minorticks_off()
b.minorticks_off()
b.set_xticks([0.01, 0.1, 1, 10, 100], ["0.01", "0.1", "1", "10", "100"])
a.tick_params(which="both", bottom=False, labelbottom=False)
save(fig)
