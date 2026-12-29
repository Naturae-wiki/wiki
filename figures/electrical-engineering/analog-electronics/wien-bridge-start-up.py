"""Wien-bridge oscillator circuit and the growth of its oscillation until a cubic nonlinearity limits it."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, OCHRE, save

fig, (ax, bx) = plt.subplots(1, 2, figsize=(10.5, 4.6), layout="constrained", gridspec_kw=dict(width_ratios=[1, 1.25]))
seg = []
w = lambda *p: seg.extend([*p, (np.nan, np.nan)])
gnd = lambda x, y: (w((x, y), (x, y - 0.12)), w((x - 0.22, y - 0.12), (x + 0.22, y - 0.12)), w((x - 0.11, y - 0.22), (x + 0.11, y - 0.22)))


def res_h(x, y, s):
    w((x, y - 0.13), (x + 0.7, y - 0.13), (x + 0.7, y + 0.13), (x, y + 0.13), (x, y - 0.13)); ax.text(x + 0.35, y + 0.22, s, ha="center", fontsize=12)


def res_v(x, y, s, side):
    w((x - 0.13, y), (x + 0.13, y), (x + 0.13, y - 0.7), (x - 0.13, y - 0.7), (x - 0.13, y)); ax.text(x + 0.22 * side, y - 0.35, s, ha="left" if side > 0 else "right", va="center", fontsize=12)


# amplifier triangle, inputs at y = 3.4 (minus) and 2.6 (plus)
ax.plot([2.6, 2.6, 4.0, 2.6], [2.2, 3.8, 3.0, 2.2], color=INK, lw=1.8)
ax.text(2.75, 3.4, "$-$", va="center", fontsize=13); ax.text(2.75, 2.6, "$+$", va="center", fontsize=13)
w((4.0, 3), (5.2, 3)); ax.plot(4.6, 3, "o", color=INK, ms=4)
# negative feedback: R2 to the output, R1 to ground
w((2.6, 3.4), (1.9, 3.4), (1.9, 4.5), (2.9, 4.5)); res_h(2.9, 4.5, "$R_2$"); w((3.6, 4.5), (4.6, 4.5), (4.6, 3))
w((1.9, 3.4), (1.5, 3.4)); res_h(0.8, 3.4, "$R_1$"); w((0.8, 3.4), (0.4, 3.4)); gnd(0.4, 3.4); ax.plot(1.9, 3.4, "o", color=INK, ms=4)
# positive feedback: series RC from the output, parallel RC to ground
w((4.6, 3), (4.6, 1.5), (4.4, 1.5)); res_h(3.7, 1.5, "$R$"); w((3.7, 1.5), (3.15, 1.5)); w((3.15, 1.3), (3.15, 1.7)); w((3.0, 1.3), (3.0, 1.7)); ax.text(3.07, 1.8, "$C$", ha="center", fontsize=12)
w((3.0, 1.5), (1.2, 1.5)); w((2.2, 1.5), (2.2, 2.6), (2.6, 2.6)); ax.plot([2.2, 2.0], [1.5, 1.5], "o", color=INK, ms=4)
w((2.0, 1.5), (2.0, 1.2)); res_v(2.0, 1.2, "$R$", 1); w((2.0, 0.5), (2.0, 0.3)); gnd(2.0, 0.3)
w((1.2, 1.5), (1.2, 0.93)); w((1.0, 0.93), (1.4, 0.93)); w((1.0, 0.78), (1.4, 0.78)); w((1.2, 0.78), (1.2, 0.3)); gnd(1.2, 0.3); ax.text(0.9, 0.85, "$C$", ha="right", va="center", fontsize=12)
ax.text(2.1, 2.15, r"$v_+$", color=BLUE, ha="right", fontsize=12)
ax.plot(5.2, 3, "o", mfc="white", mec=RED, ms=6, mew=1.6, zorder=5); ax.text(5.2, 3.2, r"$v_\mathrm{out}$", color=RED, ha="center", fontsize=12)
ax.plot(*zip(*seg), color=INK, lw=1.4); ax.set(xlim=(0, 5.7), ylim=(0, 5)); ax.set_aspect("equal"); ax.axis("off")

# v'' + w0 [3 - K0 + 3 k3 v^2] v' + w0^2 v = 0, output K0 v - k3 v^3
K0, k3, w0 = 3.1, 0.4 / 3, 1e4
F = lambda y: np.array([y[1], -w0 * (3 - K0 + 3 * k3 * y[0] ** 2) * y[1] - w0 ** 2 * y[0]])
h = 1e-6; n = 24000; y = np.array([0.02, 0.0]); V = np.empty(n + 1); V[0] = y[0]
for i in range(n):
    a = F(y); b = F(y + h / 2 * a); c = F(y + h / 2 * b); d = F(y + h * c); y = y + h / 6 * (a + 2 * b + 2 * c + d); V[i + 1] = y[0]
t = np.arange(n + 1) * h
bx.plot(t[::50] * 1e3, V[::50], color=BLUE, lw=1.2)
tl = np.linspace(0, 7.4, 20)
bx.plot(tl, 0.02 * np.exp(0.5 * tl), color=RED, ls="--", lw=1.6)
te = np.linspace(0, 24, 40); bx.plot(te, 1 / np.sqrt(1 + (1 / 0.02 ** 2 - 1) * np.exp(-te)), color=INK, lw=1.4, ls=":")
bx.text(3.0, 0.6, "linear growth", color=RED, ha="center"); bx.text(12, 1.12, "predicted amplitude", ha="left")
bx.set(xlabel="time (ms)", ylabel=r"amplifier input $v_+$ (V)", xlim=(0, 24), ylim=(-1.25, 1.35)); bx.set_xticks([0, 10, 20]); bx.set_yticks([-1, 0, 1])
if __name__ == "__main__":
    tail = V[-5000:]; z = np.where((tail[:-1] < 0) & (tail[1:] >= 0))[0]
    x = V[-(z[-1] - z[-2] + 1) - 200:]; out = K0 * V - k3 * V ** 3
    T = (z[-1] - z[0]) / (len(z) - 1) * h; m = len(tail) - 1; k = int(round(3 * T / h)); u = np.arange(k) * h
    for nm, q in (("in", V[-k:]), ("out", out[-k:])):
        print(nm, abs(q).max(), "f", 1 / T, [abs((q * np.exp(-2j * np.pi * j * u / T)).mean()) * 2 for j in (1, 3)])
save(fig)
