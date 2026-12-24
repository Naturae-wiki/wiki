"""Collinear H + H2 on a model surface (London-Eyring-Polanyi-Sato form) built from the Morse curve of H2
(4.75 eV, 0.0741 nm, 19.4 per nm), with the Sato constant chosen so that the barrier is 40 kJ/mol.
Left: energy contours in kJ/mol, minimum energy path and saddle point. Right: energy along the path.

Used by content/physical-chemistry/quantum-chemistry/potential-energy-surfaces.md
"""
import sys
from math import exp, hypot, sqrt
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, OCHRE

D, RE, BETA, K = 4.75 * 96.4853, 0.0741, 19.4, 0.13671


def V(x, y):
    """Energy in kJ/mol above H + H2, for the distances x = AB and y = BC in nm."""
    q, j = [], []
    for r in (x, y, x + y):
        e = exp(-BETA * (r - RE))
        s, t = D * (e * e - 2 * e), D / 2 * (e * e + 2 * e)
        q.append((s * (1 + K) + t * (1 - K)) / 2)
        j.append((s * (1 + K) - t * (1 - K)) / 2)
    return (sum(q) - sqrt(((j[0] - j[1]) ** 2 + (j[1] - j[2]) ** 2 + (j[0] - j[2]) ** 2) / 2)) / (1 + K) + D


def grad(x, y, h=1e-6):
    return (V(x + h, y) - V(x - h, y)) / (2 * h), (V(x, y + h) - V(x, y - h)) / (2 * h)


def path():
    """Steepest descent in mass-weighted coordinates (equal masses) from the saddle point towards large x."""
    lo, hi = 0.085, 0.105
    for _ in range(60):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if sum(grad(m, m)) < 0 else (lo, m)
    pts, x, y = [(lo, lo)], lo + 2e-4, lo - 2e-4
    while x < 0.24:
        gx, gy = grad(x, y)
        dx, dy = -(2 * gx - gy), -(2 * gy - gx)
        n = hypot(dx, dy)
        x, y = x + 2e-5 * dx / n, y + 2e-5 * dy / n
        pts.append((x, y))
    return pts


def contour(level, a, b, n):
    """Marching squares on [a, b]^2, segments joined into lines."""
    h = (b - a) / n
    z = [[V(a + i * h, a + j * h) - level for j in range(n + 1)] for i in range(n + 1)]
    links = {}

    def cut(e):
        (i, j), (k, l) = e
        t = z[i][j] / (z[i][j] - z[k][l])
        return a + h * (i + t * (k - i)), a + h * (j + t * (l - j))

    for i in range(n):
        for j in range(n):
            c = [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]
            e = [(min(c[m], c[(m + 1) % 4]), max(c[m], c[(m + 1) % 4])) for m in range(4)]
            hit = [g for g in e if (z[g[0][0]][g[0][1]] < 0) != (z[g[1][0]][g[1][1]] < 0)]
            for m in range(0, len(hit) - 1, 2):
                links.setdefault(hit[m], []).append(hit[m + 1])
                links.setdefault(hit[m + 1], []).append(hit[m])
    lines = []
    while links:
        ends = [k for k in links if len(links[k]) == 1]
        cur = ends[0] if ends else next(iter(links))
        line = [cur]
        while links.get(cur):
            nxt = links[cur].pop()
            links[nxt].remove(cur)
            if not links[cur]:
                del links[cur]
            line.append(nxt)
            cur = nxt
        links.pop(cur, None)
        lines.append([cut(e) for e in line])
    return lines


def thin(pts, step):
    keep = [pts[0]]
    for q in pts:
        if hypot(q[0] - keep[-1][0], q[1] - keep[-1][1]) >= step:
            keep.append(q)
    return keep + [pts[-1]]


if __name__ == "__main__":
    fig = Svg(660, 350)
    X, Y, S, A, B = 62, 288, 245, 0.05, 0.22

    def p(x, y):
        return X + S * (x - A) / (B - A), Y - S * (y - A) / (B - A)

    fig.text(X + S / 2, 22, "Energy surface of H + H_2", 15, weight="bold")
    for lev in (20, 40.5, 80, 160, 260, 360):
        for ln in contour(lev, A, B, 68):
            fig.path(thin([p(*q) for q in ln], 8), OCHRE, 1.3)
    P = path()
    print("saddle", P[0], V(*P[0]))
    half = [q for q in P if q[0] <= B]
    fig.path(thin([p(y, x) for x, y in half[::-1]] + [p(*q) for q in half], 5), RED, 2.6, "7 4")
    sx, sy = p(*P[0])
    for s in (-1, 1):
        fig.line(sx - 6, sy - 6 * s, sx + 6, sy + 6 * s, INK, 2.4)
    for s, y in (("80", 0.1045), ("160", 0.1235), ("260", 0.150), ("360", 0.203)):
        fig.text(*p(0.209, y), s, 13, INK)
    fig.rect(X, Y - S, S, S)
    for r in (0.05, 0.1, 0.15, 0.2):
        fig.line(p(r, A)[0], Y, p(r, A)[0], Y + 5)
        fig.text(p(r, A)[0], Y + 20, f"{r:g}", 13)
        fig.line(X - 5, p(A, r)[1], X, p(A, r)[1])
        fig.text(X - 8, p(A, r)[1] + 5, f"{r:g}", 13, anchor="end")
    fig.text(X + S / 2, Y + 42, "distance A–B / nm", 13)
    fig.raw(f'<text transform="translate(16 {Y - S / 2}) rotate(-90)" font-size="13" text-anchor="middle" fill="{INK}">'
            'distance B–C / nm</text>')

    X2, W2, H2 = 400, 235, 220

    def q(d, e):
        return X2 + W2 * (d + 0.12) / 0.24, Y - 20 - (H2 - 20) * e / 50

    fig.text(X2 + W2 / 2, 22, "Energy along the path", 15, weight="bold")
    prof = [(x - y, V(x, y)) for x, y in P if x - y <= 0.12]
    fig.path(thin([q(-d, e) for d, e in prof[::-1]] + [q(d, e) for d, e in prof], 5), RED, 2.6, "7 4")
    fig.line(X2, Y, X2 + W2, Y)
    fig.line(X2, Y, X2, Y - H2 - 8)
    for d in (-0.1, -0.05, 0, 0.05, 0.1):
        fig.line(q(d, 0)[0], Y, q(d, 0)[0], Y + 5)
        fig.text(q(d, 0)[0], Y + 20, f"{d:g}".replace("-", "−"), 13)
    for e in range(0, 51, 10):
        fig.line(X2 - 5, q(0, e)[1], X2, q(0, e)[1])
        fig.text(X2 - 8, q(0, e)[1] + 5, str(e), 13, anchor="end")
    tx, ty = q(0, 40)
    for s in (-1, 1):
        fig.line(tx - 6, ty - 6 * s, tx + 6, ty + 6 * s, INK, 2.4)
    fig.text(tx, ty - 14, "transition state", 14)
    fig.text(*q(-0.118, -3.6), "A + BC", 14, anchor="start")
    fig.text(*q(0.118, -3.6), "AB + C", 14, anchor="end")
    fig.text(X2 + W2 / 2, Y + 42, "difference of distances, BC − AB / nm", 13)
    fig.text(X2 - 6, 50, "V / (kJ/mol)", 13)
    fig.save(__file__)
