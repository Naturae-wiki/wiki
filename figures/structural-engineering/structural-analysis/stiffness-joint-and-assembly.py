import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, arrow, bare, save

# Left: joint D held by three bars, EA = 210 MN, 100 kN down; displacement x 400. Right: pattern of the 16x16 matrix.
P = dict(A=(-3, 4), B=(0, 4), C=(3, 0))
K = np.zeros((2, 2))
for p in P.values():
    l = np.hypot(*p)
    K += 210e3 / l**3 * np.outer(p, p)
d = np.linalg.solve(K, [0, -100.])
fig, (a, b) = plt.subplots(1, 2, figsize=(8.6, 4.6), gridspec_kw=dict(wspace=.12))
D = 400 * d
for n, p in P.items():
    l = np.hypot(*p)
    N = -210e3 / l**2 * np.dot(p, d)
    a.plot([0, p[0]], [0, p[1]], color=INK, lw=2.2)
    a.plot([D[0], p[0]], [D[1], p[1]], color=RED, lw=1.4, ls="--")
    a.plot(*p, "s", color=INK, ms=9)
    a.text(p[0] + (.3 if n == "C" else 0), p[1] + .35, n, weight="bold", ha="center")
    at, off = dict(A=(.55, (.2, .1)), B=(.55, (.15, 0)), C=(.55, (0, .15)))[n]
    a.text(p[0] * at + off[0], p[1] * at + off[1], f"{N:+.1f}", ha=dict(A="left", B="left", C="center")[n],
           va=dict(A="bottom", B="center", C="bottom")[n], color=BLUE)
a.plot(0, 0, "o", color=INK, ms=6)
a.plot(*D, "o", mfc="white", mec=RED, ms=6)
a.text(.2, .22, "D", weight="bold")
arrow(a, D + [0, -.1], (0, -1.1))
a.text(D[0] + .2, D[1] - .75, "100 kN", va="center")
bare(a)
a.set(xlim=(-3.6, 3.8), ylim=(-2, 4.8))

J = "ABFCGDHE"
BARS = "AB BC CD DE AF HE FG GH BF CG DH FC CH".split()
for i in range(8):
    for j in range(8):
        t = i == j or J[i] + J[j] in BARS or J[j] + J[i] in BARS
        b.add_patch(plt.Rectangle((j, -i - 1), 1, 1, fc=(INK if i == j else BLUE) if t else "white", alpha=.75 if t else 1,
                                  ec="0.6", lw=.6))
    b.text(i + .5, .25, J[i], ha="center")
    b.text(-.3, -i - .5, J[i], ha="center", va="center")
bare(b)
b.set(xlim=(-.6, 8.1), ylim=(-8.1, .9))
save(fig)
