"""Convergence of three iterative solvers on the 1D Poisson matrix.

The matrix is the n x n tridiagonal matrix with 2 on the diagonal and -1 beside it (n = 60,
condition number about 1.5e3); the right-hand side is a fixed random vector. For Jacobi,
Gauss-Seidel and conjugate gradients the plot shows the relative error in the energy norm,
||x_k - x*||_A / ||x*||_A, on a logarithmic scale against the iteration number, together with the
textbook bound 2 q^k, q = (sqrt(kappa) - 1) / (sqrt(kappa) + 1), for conjugate gradients.
Used by content/numerical-analysis/core-algorithms/numerical-linear-algebra.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/numerical-analysis/core-algorithms/iterative-solvers-convergence.py
"""
from pathlib import Path

import numpy as np

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
N, K = 60, 80
A = 2 * np.eye(N) - np.eye(N, k=1) - np.eye(N, k=-1)
b = np.random.default_rng(1).standard_normal(N)
xs = np.linalg.solve(A, b)


def err(x):
    e = x - xs
    return float(np.sqrt(e @ A @ e) / np.sqrt(xs @ A @ xs))


def jacobi():
    x, out = np.zeros(N), []
    for _ in range(K + 1):
        out.append(err(x))
        x = x + (b - A @ x) / 2
    return out


def gauss_seidel():
    x, out = np.zeros(N), []
    for _ in range(K + 1):
        out.append(err(x))
        for i in range(N):
            x[i] = (b[i] - (A[i] @ x - A[i, i] * x[i])) / A[i, i]
    return out


def conjugate_gradient():
    x, r = np.zeros(N), b.copy()
    p, out = r.copy(), [err(x)]
    for _ in range(K):
        if r @ r < 1e-30:
            out.append(out[-1])
            continue
        Ap = A @ p
        a = (r @ r) / (p @ Ap)
        x = x + a * p
        rn = r - a * Ap
        p = rn + (rn @ rn) / (r @ r) * p
        r = rn
        out.append(err(x))
    return out


kappa = np.linalg.cond(A)
q = (np.sqrt(kappa) - 1) / (np.sqrt(kappa) + 1)
bound = [min(1.0, 2 * q ** k) for k in range(K + 1)]

W, H = 640, 330
X0, X1, Y0, Y1 = 70, 600, 290, 24     # plot box in pixels
LMIN = -16                             # bottom of the log axis


def px(k):
    return round(X0 + k / K * (X1 - X0))


def py(e):
    return round(Y1 + (0 - np.log10(max(e, 1e-16))) / (0 - LMIN) * (Y0 - Y1))


def line(vals, color, dash, width=2):
    pts = " ".join(f"{px(k)},{py(v)}" for k, v in enumerate(vals))
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="{width}"{d}/>'


def markers(vals, color, kind, start=0):
    out = []
    for k in range(start, K + 1, 10):
        x, y = px(k), py(vals[k])
        if kind == "square":
            out.append(f'<rect x="{x - 4}" y="{y - 4}" width="8" height="8" fill="{color}"/>')
        elif kind == "triangle":
            out.append(f'<polygon points="{x},{y - 5} {x - 5},{y + 4} {x + 5},{y + 4}" fill="{color}"/>')
        else:
            out.append(f'<circle cx="{x}" cy="{y}" r="4" fill="{color}"/>')
    return "".join(out)


J, G, C = jacobi(), gauss_seidel(), conjugate_gradient()
s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
     f'<path d="M{X0} {Y1}V{Y0}H{X1}" fill="none" stroke="{INK}"/>']
for L in range(0, LMIN - 1, -4):
    y = py(10.0 ** L)
    s.append(f'<path d="M{X0} {y}h-5" stroke="{INK}"/>')
    s.append(f'<text x="{X0 - 9}" y="{y + 4}" text-anchor="end">10<tspan dy="-6" font-size="9">{L}</tspan></text>')
for k in range(0, K + 1, 20):
    s.append(f'<path d="M{px(k)} {Y0}v5" stroke="{INK}"/>')
    s.append(f'<text x="{px(k)}" y="{Y0 + 19}" text-anchor="middle">{k}</text>')
s.append(f'<text x="{(X0 + X1) // 2}" y="{H - 4}" text-anchor="middle">iteration k</text>')
s.append(f'<text x="16" y="{(Y0 + Y1) // 2}" text-anchor="middle" '
         f'transform="rotate(-90 16 {(Y0 + Y1) // 2})">relative error (energy norm)</text>')
s.append(f'<path d="M{px(N)} {Y1}V{Y0}" stroke="{INK}" stroke-dasharray="2 4"/>')
s.append(f'<text x="{px(N) + 5}" y="{Y0 - 8}">k = n = {N}</text>')
s.append(line(bound, OCHRE, "8 5", 1.5))
s.append(line(J, BLUE, "6 3"))
s.append(line(G, GREEN, "2 3"))
s.append(line(C, RED, ""))
s.append(markers(J, BLUE, "square") + markers(G, GREEN, "triangle", 5) + markers(C, RED, "circle"))
# legend
leg = [("Jacobi", BLUE, "6 3", "square"), ("Gauss-Seidel", GREEN, "2 3", "triangle"),
       ("conjugate gradients", RED, "", "circle"), ("CG bound 2<tspan font-style=\"italic\">q</tspan><tspan dy=\"-6\" font-size=\"9\" font-style=\"italic\">k</tspan>", OCHRE, "8 5", None)]
for i, (name, col, dash, kind) in enumerate(leg):
    y = 150 + 20 * i
    d = f' stroke-dasharray="{dash}"' if dash else ""
    s.append(f'<path d="M110 {y}h34" stroke="{col}" stroke-width="2"{d}/>')
    if kind == "square":
        s.append(f'<rect x="123" y="{y - 4}" width="8" height="8" fill="{col}"/>')
    elif kind == "triangle":
        s.append(f'<polygon points="127,{y - 5} 122,{y + 4} 132,{y + 4}" fill="{col}"/>')
    elif kind == "circle":
        s.append(f'<circle cx="127" cy="{y}" r="4" fill="{col}"/>')
    s.append(f'<text x="152" y="{y + 4}">{name}</text>')
s.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(s) + "\n")
print(f"kappa = {kappa:.1f}, q = {q:.4f}; error at k=60: J {J[60]:.3f}, GS {G[60]:.3f}, CG {C[60]:.1e}")
