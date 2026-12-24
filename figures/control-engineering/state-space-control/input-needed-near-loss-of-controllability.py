"""Minimum-energy inputs that take two RC circuits on one source from (0, 0) V to (1, 0) V in 2 s."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

T = 2.0


def solve(t2, target=(1.0, 0.0), n=41):
    k = np.array([1.0, 1 / t2])                      # rates 1/tau in 1/s; also the entries of B
    S = k[:, None] + k[None, :]
    W = np.outer(k, k) * (1 - np.exp(-S * T)) / S     # finite-horizon Gramian
    c = np.linalg.solve(W, np.array(target))
    t = np.linspace(0, T, n)
    u = (k * c) @ np.exp(-np.outer(k, T - t))
    x = [sum(k[i] * k[j] * c[j] * np.exp(-k[j] * (T - t)) * (1 - np.exp(-S[i, j] * t)) / S[i, j]
             for j in range(2)) for i in range(2)]
    return t, u, x, W, np.array(target) @ c


if __name__ == "__main__":
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(9.2, 4.2))
    for t2, col, ls in [(2.0, BLUE, "-"), (1.25, RED, "--")]:
        t, u, x, _, _ = solve(t2)
        ax.plot(x[0], x[1], color=col, ls=ls, lw=2, label=rf"$\tau_2={t2:g}$ s")
        bx.plot(t, u, color=col, ls=ls, lw=2, label=rf"$\tau_2={t2:g}$ s")
    m = np.array([-9, 3])
    ax.plot(m, m, ":", color=INK, lw=1.8, label=r"$\tau_2=1$ s")
    ax.plot(0, 0, "o", color=INK, ms=6)
    ax.plot(1, 0, "s", color=INK, ms=6)
    ax.text(1.0, -1.1, "target")
    ax.set(xlabel="$v_1$ (V)", ylabel="$v_2$ (V)", title="Path in the state plane")
    bx.axhline(0, color=INK, lw=0.8)
    bx.set(xticks=[0, 0.5, 1, 1.5, 2], xlim=(0, T), xlabel="time (s)", ylabel="input $u$ (V)", title="Input that achieves it")
    ax.legend(); bx.legend()
    fig.tight_layout()
    save(fig)
    for t2 in (2.0, 1.25, 1.1):
        t, u, x, W, E = solve(t2)
        print(t2, "W", W.round(4).tolist(), "E", E, "u0,uT,min", u[0], u[-1], u.min(), "end", x[0][-1], x[1][-1], "xmin", x[0].min(), x[1].min(), "det", (1/t2)*(1-1/t2))
