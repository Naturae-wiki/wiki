import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, arrow, bare, save

# Truss of four 3 m panels, 4 m high, 40 kN at B, C and D. Forces solved from the joint equations.
J = dict(A=(0, 0), B=(3, 0), C=(6, 0), D=(9, 0), E=(12, 0), F=(3, 4), G=(6, 4), H=(9, 4))
BARS = "AB BC CD DE AF HE FG GH BF CG DH FC CH".split()
LOAD = 40.0


def matrix(bars):
    names = list(J)
    M = np.zeros((16, len(bars) + 3))
    for k, (p, q) in enumerate(bars):
        u = np.subtract(J[q], J[p]) / np.hypot(*np.subtract(J[q], J[p]))
        i, n = names.index(p), names.index(q)
        M[2 * i:2 * i + 2, k], M[2 * n:2 * n + 2, k] = u, -u
    M[0, -3] = M[1, -2] = M[9, -1] = 1  # pin at A, roller at E
    return M


rhs = np.zeros(16)
rhs[[3, 5, 7]] = LOAD
N = np.linalg.solve(matrix(BARS), rhs)
if __name__ == "__main__":
    print(dict(zip(BARS + ["Ax", "Ay", "Ey"], N.round(6) + 0.0)))
    alt = [b for b in BARS if b != "CH"] + ["BG"]
    print("rank", np.linalg.matrix_rank(matrix(BARS)), "alternative", len(alt), np.linalg.matrix_rank(matrix(alt)))

fig, (t, s) = plt.subplots(2, 1, figsize=(7.4, 7.6), gridspec_kw=dict(height_ratios=[7.1, 6.5], hspace=0.06))


def bar(ax, name, label=True):
    p, q = np.array(J[name[0]], float), np.array(J[name[1]], float)
    f = N[BARS.index(name)]
    st = (dict(color=INK, lw=1, ls=":") if abs(f) < 1e-9 else
          dict(color=BLUE, lw=2) if f > 0 else dict(color=RED, lw=2.6, ls=(0, (4, 1.5))))
    ax.plot(*zip(p, q), solid_capstyle="round", **st)
    if label:
        c = p + (q - p) * (0.5 if name != "FC" and name != "CH" else (0.36 if name == "FC" else 0.64))
        txt = "0" if abs(f) < 1e-9 else f"{f:+.0f}".replace("-", "−")
        ax.text(*c, txt, ha="center", va="center", color=st["color"], fontsize=10,
                bbox=dict(fc="white", ec="none", pad=1.5))


def joint(ax, k, dx, dy):
    ax.plot(*J[k], "o", color=INK, ms=5, zorder=5)
    ax.text(J[k][0] + dx, J[k][1] + dy, k, ha="center", va="center", weight="bold")


OFF = dict(A=(-.4, .3), B=(-.35, .35), C=(.45, -.4), D=(.35, .35), E=(.4, .3), F=(-.3, .4), G=(0, .45), H=(.3, .4))
for n in BARS:
    bar(t, n)
for k in J:
    joint(t, k, *OFF[k])
for k in "BCD":
    arrow(t, J[k], (0, -1.3), lw=1.6)
    t.text(J[k][0] - .15, -1.1, "40", ha="right", va="center")
for k in "AE":
    arrow(t, (J[k][0], -1.6), (0, 1.5), lw=2.2)
    t.text(J[k][0] + (.2 if k == "A" else -.2), -1.2, "60", ha="left" if k == "A" else "right", va="center")
t.plot([3.6, 3.6], [-.8, 4.8], color=INK, lw=1.2, ls="-.")
t.text(3.6, 5.05, "cut", ha="center", va="center")

for n in ("AB", "AF", "BF"):
    bar(s, n, False)
for k in "ABF":
    joint(s, k, *OFF[k])
s.plot(*J["C"], "o", mfc="white", mec=INK, ms=5)
s.text(6.4, -.3, "C", ha="center", va="center", weight="bold")
d = np.array([.6, -.8])
for p, u, name in ((J["F"], np.array([1, 0]), "FG"), (J["F"], d, "FC"), (J["B"], np.array([1, 0]), "BC")):
    f = N[BARS.index(name)]
    p = np.array(p, float)
    e = p + u * 1.05 / (u[0])
    s.plot(*zip(p, e), color=BLUE if f > 0 else RED, lw=2)
    arrow(s, e, u * 1.3, color=BLUE if f > 0 else RED, lw=1.6)
    s.text(*(e + u * 1.3 + ((.2, 0) if name != "BC" else (-.3, -.4))), f"$N_{{{name}}}$", va="center")
arrow(s, J["B"], (0, -1.3), lw=1.6)
s.text(2.85, -1.1, "40", ha="right", va="center")
arrow(s, (0, -1.6), (0, 1.5), lw=2.2)
s.text(.2, -1.2, "60", va="center")
s.plot([8.6, 11.6], [0, 0], color=INK, lw=1.2)
for x in (8.6, 11.6):
    s.plot([x, x], [-.12, .12], color=INK, lw=1.2)
s.text(10.1, .35, "3 m", ha="center", va="center")
for ax in (t, s):
    bare(ax)
    ax.set_xlim(-.9, 12.9)
t.set_ylim(-1.8, 5.3)
s.set_ylim(-1.8, 4.7)
save(fig)
