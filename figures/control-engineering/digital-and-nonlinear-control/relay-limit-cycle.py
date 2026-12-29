"""Relay loop: intersection of the frequency response with -1/N(A), and simulated limit cycle."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, arrow, bare, save

KV, M = 4.0, 1.0
fig, (p, q) = plt.subplots(1, 2, figsize=(8.6, 3.7))
w = np.geomspace(2.6, 40, 45)
G = KV / (1j * w * (1 + 0.5j * w) * (1 + 0.1j * w))
p.axhline(0, color="0.8", lw=0.8)
p.axvline(0, color="0.8", lw=0.8)
p.plot(G.real, G.imag, color=BLUE)
arrow(p, (G.real[11], G.imag[11]), (G.real[12] - G.real[11], G.imag[12] - G.imag[11]), BLUE)
p.plot([0, -0.82], [0, 0], color=RED, ls="--")
arrow(p, (-0.70, 0), (-0.05, 0), RED)
p.plot(-1 / 3, 0, "o", color=INK)
p.text(-0.80, 0.03, "$-1/N(A)$, $A$ rising", color=RED, fontsize=9)
p.text(-0.50, -0.21, "$G(\\mathrm{j}\\omega)$", color=BLUE, fontsize=11)
p.annotate("$-1/3$\n4.47 rad/s", (-1 / 3, 0), (-0.27, -0.2), fontsize=9,
           arrowprops=dict(arrowstyle="-", color=INK, lw=0.8))
p.set(xlim=(-0.85, 0.1), ylim=(-0.4, 0.15), xticks=[-0.8, -0.4, 0], yticks=[-0.4, -0.2, 0], xlabel="real part", ylabel="imaginary part")

# simulation of 0.05 y''' + 0.6 y'' + y' = KV u, u = M sign(-y)
dt = 0.0005
x = np.array([1.0, 0.0, 0.0])


def f(x, u):
    return np.array([x[1], x[2], (KV * u - x[1] - 0.6 * x[2]) / 0.05])


Y, U = [], []
for _ in range(int(6 / dt)):
    u = M * np.sign(-x[0])
    Y.append(x[0])
    U.append(u)
    k = f(x, u)
    x = x + dt * f(x + dt * k / 2, u)
Y, U = np.array(Y), np.array(U)
t = np.arange(len(Y)) * dt
sw = np.where(np.diff(U) != 0)[0]
q.step(np.r_[0, t[sw + 1], 6], np.r_[U[0], U[sw + 1], U[-1]], where="post", color="0.6", lw=1.2)
q.plot(t[::120], Y[::120], color=BLUE)
for s in (1, -1):
    q.axhline(s * 0.424, color=RED, ls="--", lw=1.2)
q.text(6.08, 0.424, "0.424", color=RED, va="center", fontsize=9)
q.text(6.08, -0.424, "$-0.424$", color=RED, va="center", fontsize=9)
q.text(0.55, 0.62, "$y$", color=BLUE, fontsize=12)
q.text(0.1, -0.93, "$u$", color="0.4", fontsize=12)
q.set(xlim=(0, 6), ylim=(-1.15, 1.15), xticks=[0, 2, 4, 6], yticks=[-1, 0, 1], xlabel="time (s)", ylabel="output $y$, relay $u$ (V)")
fig.tight_layout()
save(fig)
