"""PI control of the plant 2/(0.5 s + 1): continuous law and backward-Euler law with a zero-order hold."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

K, TAU, KP, TI = 2.0, 0.5, 2.0, 0.4
END = 2.0


def continuous(t):
    num = [K * KP / TAU, K * KP / (TAU * TI)]
    cl = [1, (1 + K * KP) / TAU, K * KP / (TAU * TI)]
    y = np.ones_like(t)
    for p in np.roots(cl):
        y += np.polyval(num, p) / (p * np.polyval(np.polyder(cl), p)) * np.exp(p * t)
    return y


def sampled(T, m=3):
    """Return times and exact plant output (m points per period), sample times and held inputs."""
    y, u, e1 = 0.0, 0.0, 0.0
    ts, ys, tk, uk = [0.0], [0.0], [], []
    for k in range(int(round(END / T))):
        e = 1 - y
        u += KP * (1 + T / TI) * e - KP * e1
        e1 = e
        tk.append(k * T)
        uk.append(u)
        s = np.arange(1, m + 1) * T / m
        seg = K * u + (y - K * u) * np.exp(-s / TAU)
        ts += list(k * T + s)
        ys += list(seg)
        y = seg[-1]
    return np.array(ts), np.array(ys), np.array(tk + [k * T + T]), np.array(uk + [uk[-1]])


if __name__ == "__main__":
    fig, (a, b) = plt.subplots(2, 1, figsize=(6.4, 6.4), sharex=True, layout="constrained")
    t = np.linspace(0, END, 90)
    yc = continuous(t)
    a.plot(t, yc, ":", color=INK, label="continuous", zorder=5)
    # u from the plant equation u = (tau y' + y)/K, with y'(0) = K KP/TAU
    dy = np.gradient(yc, t, edge_order=2)
    dy[0] = K * KP / TAU
    b.plot(t, (TAU * dy + yc) / K, ":", color=INK, zorder=5)
    for T, col, ls in ((0.05, BLUE, "-"), (0.18, RED, "--")):
        tt, yy, tk, uk = sampled(T)
        a.plot(tt, yy, ls, color=col, label=f"$T$ = {T} s")
        if T > 0.1:
            a.plot(tk[:-1], np.interp(tk[:-1], tt, yy), "o", color=col, ms=4)
        b.step(tk, uk, ls, where="post", color=col)
    a.axhline(1, color=INK, lw=0.7)
    a.set(ylabel="output $y$", ylim=(0, 1.95), yticks=[0, 0.5, 1, 1.5])
    a.legend(loc="upper right")
    b.set(ylabel="controller output $u$", xlabel="$t$ (s)", xlim=(0, END), xticks=[0, 0.5, 1, 1.5, 2])
    save(fig)
