"""A small neural network learns the period of a pendulum, and fails outside its data.

The exact period of a simple pendulum released from rest at amplitude theta_0, in units of the
small-angle period T_0, is T / T_0 = (2 / pi) K(sin^2(theta_0 / 2)), with K the complete
elliptic integral of the first kind (parameter convention m = k^2). A network with one hidden
layer of 16 tanh units (49 parameters) is trained by full-batch gradient descent with the Adam
update on 21 equally spaced amplitudes from 0 to 2 rad, then evaluated from 0 to 3.1 rad.
Used by content/computational-physics/computational-methods/machine-learning-for-physics.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/computational-physics/computational-methods/neural-network-pendulum.py
"""
from pathlib import Path

import numpy as np
from scipy.special import ellipk

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 600, 320
X0, X1, Y0, Y1 = 70, 570, 260, 30
T_MAX, R_MIN, R_MAX = 3.2, 0.9, 2.7
HIDDEN, STEPS, RATE = 16, 20000, 0.01


def period_ratio(theta):
    """Exact T / T_0 for amplitude theta in radians."""
    return 2 * ellipk(np.sin(theta / 2) ** 2) / np.pi


def train(x, y, seed=0):
    """Fit a 1-HIDDEN-1 tanh network to (x, y) by minimising the mean squared error with Adam."""
    rng = np.random.default_rng(seed)
    params = [rng.normal(0, 1, (HIDDEN, 1)), np.zeros((HIDDEN, 1)),
              rng.normal(0, 1 / np.sqrt(HIDDEN), (1, HIDDEN)), np.zeros((1, 1))]
    m1 = [np.zeros_like(p) for p in params]
    m2 = [np.zeros_like(p) for p in params]
    xs, ys = x[None, :], y[None, :]
    for step in range(1, STEPS + 1):
        w1, b1, w2, b2 = params
        a = np.tanh(w1 @ xs + b1)
        err = w2 @ a + b2 - ys
        g_out = 2 * err / xs.shape[1]
        g_z = (w2.T @ g_out) * (1 - a**2)
        grads = [g_z @ xs.T, g_z.sum(1, keepdims=True), g_out @ a.T, g_out.sum(1, keepdims=True)]
        for i, (p, g) in enumerate(zip(params, grads)):
            m1[i] = 0.9 * m1[i] + 0.1 * g
            m2[i] = 0.999 * m2[i] + 0.001 * g * g
            p -= RATE * (m1[i] / (1 - 0.9**step)) / (np.sqrt(m2[i] / (1 - 0.999**step)) + 1e-8)
    w1, b1, w2, b2 = params
    return lambda t: (w2 @ np.tanh(w1 @ np.atleast_1d(t)[None, :] + b1) + b2)[0]


def px(t):
    return X0 + t / T_MAX * (X1 - X0)


def py(r):
    return Y0 - (r - R_MIN) / (R_MAX - R_MIN) * (Y0 - Y1)


def text(x, y, s, anchor="middle", size=12, color=INK):
    return f'<text x="{x:.0f}" y="{y:.0f}" font-size="{size}" text-anchor="{anchor}" fill="{color}">{s}</text>'


def main():
    x_train = np.linspace(0, 2.0, 21)
    net = train(x_train, period_ratio(x_train))
    grid = np.linspace(0, 3.1, 125)
    exact = [(px(t), py(r)) for t, r in zip(grid, period_ratio(grid)) if r <= R_MAX]
    model = [(px(t), py(r)) for t, r in zip(grid, net(grid))]

    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
           'font-family="Helvetica, Arial, sans-serif">']
    out.append(f'<rect x="{px(0):.0f}" y="{Y1}" width="{px(2.0) - px(0):.0f}" height="{Y0 - Y1}" fill="{OCHRE}" fill-opacity="0.10"/>')
    out.append(text(px(1.0), Y1 + 16, "training range", size=12, color=OCHRE))
    out.append(text((px(2.0) + X1) / 2, Y1 + 16, "extrapolation", size=12))
    out.append(f'<path d="M{X0} {Y1} V{Y0} H{X1}" fill="none" stroke="{INK}"/>')
    for t in (0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0):
        out.append(f'<path d="M{px(t):.0f} {Y0} V{Y0 + 4}" stroke="{INK}"/>')
        out.append(text(px(t), Y0 + 17, f"{t:.1f}", size=11))
    for r in (1.0, 1.5, 2.0, 2.5):
        out.append(f'<path d="M{X0 - 4} {py(r):.0f} H{X0}" stroke="{INK}"/>')
        out.append(text(X0 - 8, py(r) + 4, f"{r:.1f}", "end", 11))
    out.append(text((X0 + X1) / 2, Y0 + 40, "amplitude θ₀ (rad)"))
    out.append(f'<text x="22" y="{(Y0 + Y1) / 2:.0f}" font-size="12" text-anchor="middle" fill="{INK}" '
               f'transform="rotate(-90 22 {(Y0 + Y1) / 2:.0f})">period T / T₀</text>')
    pts = " ".join(f"{x:.0f},{y:.0f}" for x, y in exact)
    out.append(f'<polyline points="{pts}" fill="none" stroke="{BLUE}" stroke-width="2"/>')
    pts = " ".join(f"{x:.0f},{y:.0f}" for x, y in model)
    out.append(f'<polyline points="{pts}" fill="none" stroke="{RED}" stroke-width="2" stroke-dasharray="7 4"/>')
    for t, r in zip(x_train, period_ratio(x_train)):
        out.append(f'<circle cx="{px(t):.0f}" cy="{py(r):.0f}" r="3.5" fill="none" stroke="{INK}" stroke-width="1.5"/>')
    out.append(text(px(2.62), py(2.35), "exact", "end", 12, BLUE))
    out.append(text(px(3.1), py(1.52), "network", "end", 12, RED))
    out.append(text(px(0.1), py(1.42), "○ 21 training points", "start", 12))
    out.append("</svg>")
    Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
    for t in (1.0, 2.0, 2.5, 3.0):
        print(t, float(period_ratio(t)), float(net(t)[0]))


if __name__ == "__main__":
    main()
