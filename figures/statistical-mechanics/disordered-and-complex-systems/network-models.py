"""Three network models simulated by this script (fixed seed).

Top left: small-world model of Watts and Strogatz, ring of 1000 nodes with 10 links each, every
link rewired with probability p; clustering C and mean distance L, divided by their values at p = 0.
Top right: probability that a node has at least k links, in a random graph (Poisson, mean 6) and
in a network grown by preferential attachment (3 links per new node); symbols: one network of
10^5 nodes, lines: exact distributions for infinite size.
Bottom left: fraction of nodes in the largest cluster of a random graph against the mean degree c;
line: solution of S = 1 - exp(-c S), squares: graphs of 10^5 nodes.
Bottom right: same fraction (of the original nodes) after removing nodes at random (solid) or in
order of decreasing degree (dashed) from the two networks of the top right plot.
Used by content/statistical-mechanics/disordered-and-complex-systems/networks.md.

Writes a small hand-built SVG next to this script (under a minute).
Run: python figures/statistical-mechanics/disordered-and-complex-systems/network-models.py
"""
from math import exp, log, log10
from pathlib import Path

import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components, shortest_path
from scipy.stats import poisson

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
rng = np.random.default_rng(12)
N, M = 100_000, 3


def adjacency(edges, n):
    a = coo_matrix((np.ones(len(edges), np.float32), (edges[:, 0], edges[:, 1])), (n, n)).tocsr()
    a = a + a.T
    a.data[:] = 1
    return a


def small_world(n, k, p):
    """Ring lattice whose links are rewired with probability p, without loops or double links."""
    nb = [set() for _ in range(n)]
    for i in range(n):
        for d in range(1, k // 2 + 1):
            nb[i].add((i + d) % n)
            nb[(i + d) % n].add(i)
    for d in range(1, k // 2 + 1):
        for i in range(n):
            j = (i + d) % n
            if rng.random() < p:
                new = int(rng.integers(n))
                while new == i or new in nb[i]:
                    new = int(rng.integers(n))
                nb[i].remove(j)
                nb[j].remove(i)
                nb[i].add(new)
                nb[new].add(i)
    return np.array([(i, j) for i in range(n) for j in nb[i] if i < j])


def clustering_and_distance(a):
    k = np.asarray(a.sum(1)).ravel()
    links = np.asarray((a @ a).multiply(a).sum(1)).ravel()   # twice the links among neighbours
    ok = k > 1
    c = np.where(ok, links / np.where(ok, k * (k - 1), 1), 0).mean()
    d = shortest_path(a, method="D", unweighted=True)
    d = d[np.isfinite(d) & (d > 0)]
    return c, d.mean()


def random_graph(n, c):
    e = rng.integers(0, n, (int(c * n / 2 * 1.01), 2))
    e = np.unique(np.sort(e[e[:, 0] != e[:, 1]], axis=1), axis=0)
    return rng.permutation(e)[:int(c * n / 2)]


def growing_network(n, m):
    """Preferential attachment: a target drawn from the list of link ends has P proportional to k."""
    ends = [i for i in range(m + 1) for _ in range(m)]        # complete graph of m + 1 nodes
    edges = [(i, j) for i in range(m + 1) for j in range(i)]
    draws = iter(rng.random(4 * m * n).tolist())
    for new in range(m + 1, n):
        chosen = set()
        while len(chosen) < m:
            chosen.add(ends[int(next(draws) * len(ends))])
        for t in chosen:
            edges.append((new, t))
            ends += (new, t)
    return np.array(edges)


def largest(edges, n, keep=None):
    if keep is not None:
        edges = edges[keep[edges[:, 0]] & keep[edges[:, 1]]]
    lab = connected_components(adjacency(edges, n), directed=False)[1]
    size = np.bincount(lab) if keep is None else np.bincount(lab[keep])
    return size.max() / n


def giant(c):
    s = 1.0
    for _ in range(2000):
        s = 1 - exp(-c * s)
    return s


# --- Simulations ---
ps = np.logspace(-4, 0, 13)
c0, l0 = clustering_and_distance(adjacency(small_world(1000, 10, 0), 1000))
print("ring: C0, L0 =", c0, l0)
sw = []
for p in ps:
    r = np.mean([clustering_and_distance(adjacency(small_world(1000, 10, p), 1000))
                 for _ in range(12)], axis=0)
    sw.append((r[0] / c0, r[1] / l0))
    print(f"p={p:.4f} C={r[0]:.4f} L={r[1]:.3f} ratios {sw[-1][0]:.3f} {sw[-1][1]:.3f}")
nets = {"random": random_graph(N, 2 * M), "growing": growing_network(N, M)}
degree = {name: np.bincount(e.ravel(), minlength=N) for name, e in nets.items()}
for name, k in degree.items():
    kappa = (k.astype(float) ** 2).mean() / k.mean()
    print(name, "mean", k.mean(), "max", k.max(), "kappa", kappa, "f_c", 1 - 1 / (kappa - 1),
          "deg 3,4:", (k == 3).mean(), (k == 4).mean())
cs = np.array([0.5, 0.8, 1.0, 1.2, 1.5, 2.0, 2.5, 3.0, 4.0])
grown = [largest(random_graph(N, c), N) for c in cs]
print("giant component", [(float(c), round(g, 4), round(giant(c), 4)) for c, g in zip(cs, grown)])
fs = np.arange(0, 1.0, 0.05)
removal = {}
for name, e in nets.items():
    for how in ("failure", "attack"):
        order = rng.permutation(N)
        if how == "attack":
            order = order[np.argsort(-degree[name][order], kind="stable")]
        vals = []
        for f in fs:
            keep = np.ones(N, bool)
            keep[order[:int(round(f * N))]] = False
            vals.append(largest(e, N, keep))
        removal[name, how] = vals
        print(name, how, [f"{f:.2f}:{v:.3f}" for f, v in zip(fs, vals)])

# --- Drawing ---
W, H = 660, 590
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']


def text(x, y, s, color=INK, anchor="start"):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}">{s}</text>')


def power(e):
    return "10" + str(e).translate(str.maketrans("-012345", "⁻⁰¹²³⁴⁵"))


def axes(xl, yt, x0, x1, y0, y1, xt, yt_, xlabel, ylabel):
    """Frame of 250 x 205 pixels; ticks are (value, label) pairs in plotted coordinates."""
    xr, yb = xl + 250, yt + 205
    fx = lambda v: xl + (v - x0) / (x1 - x0) * 250
    fy = lambda v: yb - (v - y0) / (y1 - y0) * 205
    out.append(f'<path d="M{xl} {yt}V{yb}H{xr}" fill="none" stroke="{INK}"/>')
    for v, s in xt:
        out.append(f'<path d="M{fx(v):.1f} {yb}v4" stroke="{INK}"/>')
        text(fx(v), yb + 19, s, anchor="middle")
    for v, s in yt_:
        out.append(f'<path d="M{xl} {fy(v):.1f}h-4" stroke="{INK}"/>')
        text(xl - 7, fy(v) + 4, s, anchor="end")
    text(xl + 125, yb + 38, xlabel, anchor="middle")
    out.append(f'<text transform="translate({xl - 40} {yt + 102}) rotate(-90)" '
               f'text-anchor="middle">{ylabel}</text>')
    return fx, fy


def line(pts, color, dash="", width=2):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    out.append('<polyline points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
               + f'" fill="none" stroke="{color}" stroke-width="{width}"{d}/>')


def marks(pts, color, kind):
    for x, y in pts:
        out.append(f'<rect x="{x - 3.5:.1f}" y="{y - 3.5:.1f}" width="7" height="7" fill="{color}"/>'
                   if kind == "square" else
                   f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.5" fill="#fff" stroke="{color}" '
                   f'stroke-width="1.5"/>')


unit = [(v, f"{v:.1f}") for v in (0, 0.2, 0.4, 0.6, 0.8, 1.0)]
fx, fy = axes(56, 14, -4.1, 0.1, 0, 1.08, [(e, power(e)) for e in range(-4, 1)], unit,
              "rewiring probability p", "ratio to the ring at p = 0")
for i, color, kind in ((0, BLUE, "square"), (1, RED, "circle")):
    pts = [(fx(log10(p)), fy(v[i])) for p, v in zip(ps, sw)]
    line(pts, color, "" if i == 0 else "6 4", 1.5)
    marks(pts, color, kind)
text(fx(-1.15), fy(0.93), "clustering C", BLUE)
text(fx(-2.35), fy(0.31), "mean distance L", RED)

fx, fy = axes(398, 14, 0, 3.4, -5, 0.2, [(e, power(e)) for e in range(4)],
              [(e, power(e)) for e in range(-5, 1)], "number of links k", "probability of at least k links")
ks = np.arange(3, 2001)
line([(fx(log10(k)), fy(log10(M * (M + 1) / (k * (k + 1)))))
      for k in np.unique(np.geomspace(3, 1090, 30).astype(int))], RED)
line([(fx(log10(k)), fy(log10(poisson.sf(k - 1, 6)))) for k in range(1, 20)], BLUE, "6 4")
for name, grid, color, kind in (
        ("random", range(1, 18, 2), BLUE, "circle"),
        ("growing", np.unique(np.geomspace(3, degree["growing"].max(), 14).astype(int)), RED, "square")):
    marks([(fx(log10(k)), fy(log10((degree[name] >= k).mean()))) for k in grid], color, kind)
text(fx(1.75), fy(-1.6), "preferential", RED)
text(fx(1.75), fy(-1.6) + 15, "attachment", RED)
text(fx(0.4), fy(-3.4), "random", BLUE)
text(fx(0.4), fy(-3.4) + 15, "graph", BLUE)

fx, fy = axes(56, 310, 0, 4.15, 0, 1.08, [(v, str(v)) for v in range(5)], unit,
              "mean degree c", "largest cluster / N")
line([(fx(c), fy(giant(c))) for c in np.concatenate([[0, 1], np.linspace(1.01, 4.1, 40)])], INK)
marks([(fx(c), fy(g)) for c, g in zip(cs, grown)], BLUE, "square")
text(fx(1.9), fy(0.45), "random graph")

fx, fy = axes(398, 310, 0, 1, 0, 1.08, unit, unit, "fraction of nodes removed",
              "largest cluster / original N")
for name, color, kind in (("random", BLUE, "circle"), ("growing", RED, "square")):
    for how, dash in (("failure", ""), ("attack", "6 4")):
        last = next(i for i, v in enumerate(removal[name, how]) if v < 0.01)
        pts = [(fx(f), fy(v)) for f, v in zip(fs[:last + 1], removal[name, how])]
        line(pts, color, dash, 1.5)
        marks(pts[::2], color, kind)
for i, (label, color) in enumerate((("solid: random removal", INK), ("dashed: most linked first", INK),
                                    ("squares: preferential att.", RED),
                                    ("circles: random graph", BLUE))):
    text(fx(0.36), fy(1.04) + 15 * i, label, color)
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
