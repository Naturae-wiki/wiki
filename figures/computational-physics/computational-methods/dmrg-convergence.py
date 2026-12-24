"""A compact two-site DMRG for the open spin-1/2 Heisenberg chain, tested on 20 spins.

Left: one step of a sweep. Right: error of the energy, and weight discarded in the worst step of
the last sweep, against the bond dimension D. The exact energy is from exact diagonalization.
Used by content/computational-physics/computational-methods/dmrg.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/computational-physics/computational-methods/dmrg-convergence.py  (under a minute)
"""
from math import log2, log10
from pathlib import Path

import numpy as np
from scipy.sparse.linalg import LinearOperator, eigsh

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
E_EXACT = -8.682473334398964        # 20 spins, open ends, J = 1 (see mps-truncation.py)

# Hamiltonian as a matrix product operator W[left, right, out, in].
SZ, SP, ONE = np.diag([0.5, -0.5]), np.array([[0.0, 1.0], [0.0, 0.0]]), np.eye(2)
W = np.zeros((5, 5, 2, 2))
W[0, 0], W[1, 0], W[2, 0], W[3, 0] = ONE, SP, SP.T, SZ
W[4, 1], W[4, 2], W[4, 3], W[4, 4] = SP.T / 2, SP / 2, SZ, ONE


def grow_left(env, a):
    t = np.tensordot(np.tensordot(env, a, (2, 0)), W, ((1, 2), (0, 3)))
    return np.tensordot(t, a, ((0, 3), (0, 1))).transpose(2, 1, 0)


def grow_right(env, a):
    t = np.tensordot(np.tensordot(a, env, (2, 2)), W, ((3, 1), (1, 3)))
    return np.tensordot(t, a, ((1, 3), (2, 1))).transpose(2, 1, 0)


def dmrg(n, dims):
    """Sweep right and left once for each D in dims; return the energy and the discarded weight."""
    a = [np.eye(2)[i % 2].reshape(1, 2, 1) for i in range(n)]       # up, down, up, ...
    left, right = [None] * (n + 1), [None] * (n + 1)
    left[0], right[n] = np.eye(5)[4].reshape(1, 5, 1), np.eye(5)[0].reshape(1, 5, 1)
    for i in range(n - 1, 0, -1):
        right[i] = grow_right(right[i + 1], a[i])
    for d in dims:
        worst = 0.0
        for i, forward in [(i, True) for i in range(n - 1)] + [(i, False) for i in range(n - 2, -1, -1)]:
            theta = np.tensordot(a[i], a[i + 1], (2, 0))
            shape, env_l, env_r = theta.shape, left[i], right[i + 2]

            def apply(x):
                t = np.tensordot(env_l, x.reshape(shape), (2, 0))
                t = np.tensordot(t, W, ((1, 2), (0, 3)))
                t = np.tensordot(t, W, ((3, 1), (0, 3)))
                return np.tensordot(t, env_r, ((1, 3), (2, 1))).ravel()
            size = theta.size
            if size < 40:
                vec = np.linalg.eigh(np.array([apply(e) for e in np.eye(size)]))[1][:, 0]
            else:
                op = LinearOperator((size, size), matvec=apply, dtype=float)
                vec = eigsh(op, k=1, which="SA", v0=theta.ravel(), tol=1e-12, ncv=12)[1][:, 0]
            u, s, v = np.linalg.svd(vec.reshape(2 * shape[0], -1), full_matrices=False)
            keep = min(d, int((s > 1e-12).sum()))
            if not forward:
                worst = max(worst, (s[keep:] ** 2).sum())
            s = s[:keep] / np.linalg.norm(s[:keep])
            u, v = u[:, :keep].reshape(shape[0], 2, keep), v[:keep].reshape(keep, 2, shape[3])
            if forward:
                a[i], a[i + 1] = u, s[:, None, None] * v
                left[i + 1] = grow_left(left[i], u)
            else:
                a[i], a[i + 1] = u * s, v
                right[i + 1] = grow_right(right[i + 2], v)
    env = left[0]
    for b in a:
        env = grow_left(env, b)
    return env[0, 0, 0], worst            # the state is normalized by construction


if __name__ == "__main__":
    data = []
    for d in (4, 8, 16, 32):
        energy, worst = dmrg(20, [d] * 6)
        data.append((d, energy - E_EXACT, worst))
        print(d, energy, *data[-1][1:])

    o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 330" width="700" height="330" '
         f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
    # --- Left: one step ---
    o.append('<text x="165" y="22" text-anchor="middle">one step of a sweep to the right</text>')
    xs = [42 + 49 * i for i in range(6)]

    def row(y, colours, labels):
        o.append(f'<path d="M{xs[0]} {y}H{xs[-1]}" stroke="{INK}" stroke-width="2"/>'
                 f'<path d="{"".join(f"M{x} {y}v28" for x in xs)}" stroke="{INK}"/>')
        for x, c, s in zip(xs, colours, labels):
            o.append(f'<circle cx="{x}" cy="{y}" r="14" fill="white"/><circle cx="{x}" cy="{y}" r="14" fill="{c}" '
                     f'fill-opacity="0.2" stroke="{c}" stroke-width="2"/>'
                     f'<text x="{x}" y="{y + 4}" text-anchor="middle">{s}</text>')
    row(76, [BLUE, BLUE, RED, RED, GREEN, GREEN], "LL  RR")
    o.append(f'<rect x="{xs[2] - 19}" y="57" width="87" height="38" rx="19" fill="white" stroke="{RED}" '
             f'stroke-width="2"/><rect x="{xs[2] - 19}" y="57" width="87" height="38" rx="19" fill="{RED}" '
             f'fill-opacity="0.2"/><text x="{(xs[2] + xs[3]) / 2}" y="80" text-anchor="middle">Θ</text>'
             f'<path d="M{xs[2]} 95v9M{xs[3]} 95v9" stroke="{INK}"/>')
    o.append(f'<text x="165" y="48" text-anchor="middle">1. find the lowest state Θ of H for two sites</text>')
    o.append(f'<text x="165" y="138" text-anchor="middle">2. split Θ and keep D singular values</text>')
    row(166, [BLUE, BLUE, BLUE, RED, GREEN, GREEN], "LLL RR")
    o.append(f'<text x="{xs[3]}" y="170" text-anchor="middle">SV</text>')
    o.append(f'<text x="165" y="228" text-anchor="middle">3. move on by one site; turn back at the end</text>'
             f'<path d="M60 250H270m-8 -4l8 4l-8 4M270 268H60m8 -4l-8 4l8 4" stroke="{INK}" fill="none"/>')
    o.append('<text x="165" y="296" text-anchor="middle">L and R tensors are orthonormal,</text>'
             '<text x="165" y="312" text-anchor="middle">so the step is an ordinary eigenvalue problem</text>')
    # --- Right: convergence ---
    XA, XB, YA, YB = 400, 660, 40, 280
    px = lambda d: XA + (log2(d) - 1.7) / 3.6 * (XB - XA)
    py = lambda w: YB - (log10(w) + 10) / 9 * (YB - YA)
    sup = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")
    o.append(f'<path d="M{XA} {YA}V{YB}H{XB}' + "".join(f"M{XA} {py(10.0 ** k):.1f}h-4" for k in range(-10, 0))
             + "".join(f"M{px(d):.1f} {YB}v4" for d, *_ in data) + f'" fill="none" stroke="{INK}"/>')
    o += [f'<text x="{XA - 8}" y="{py(10.0 ** k) + 4:.1f}" text-anchor="end">10{str(k).translate(sup)}</text>'
          for k in range(-10, 0)]
    o += [f'<text x="{px(d):.1f}" y="{YB + 18}" text-anchor="middle">{d}</text>' for d, *_ in data]
    for j, c, dash in ((1, RED, ""), (2, BLUE, ' stroke-dasharray="7 4"')):
        pts = [(px(t[0]), py(t[j])) for t in data]
        o.append(f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="none" stroke="{c}" '
                 f'stroke-width="2"{dash}/>')
        o += [f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.5" fill="{c}"/>' if j == 1 else
              f'<rect x="{x - 4:.1f}" y="{y - 4:.1f}" width="8" height="8" fill="{c}"/>' for x, y in pts]
    o.append(f'<text x="{px(8) + 12:.1f}" y="{py(4.5e-4) - 4:.1f}" fill="{RED}">energy error / J</text>'
             f'<text x="{px(8) - 10:.1f}" y="{py(3e-7):.1f}" fill="{BLUE}" text-anchor="middle">discarded weight</text>'
             f'<text x="{(XA + XB) / 2}" y="{YB + 38}" text-anchor="middle">bond dimension D</text>'
             f'<text x="{(XA + XB) / 2}" y="22" text-anchor="middle">20 spins, compared with the exact energy</text>')
    o.append("</svg>")
    Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
