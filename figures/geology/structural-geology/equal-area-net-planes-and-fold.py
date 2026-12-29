import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

# Lower-hemisphere equal-area nets (primitive circle of radius 1).
def proj(v):
    v = np.atleast_2d(v) / np.linalg.norm(np.atleast_2d(v), axis=1)[:, None]
    v = np.where(v[:, 2:3] > 0, -v, v)
    f = 1 / np.sqrt(1 - v[:, 2])
    return v[:, 0] * f, v[:, 1] * f


def line(tr, pl):
    tr, pl = np.radians(tr), np.radians(pl)
    return np.array([np.cos(pl) * np.sin(tr), np.cos(pl) * np.cos(tr), -np.sin(pl)])


def plane(strike, dip, n=41):
    s, dd = line(strike, 0), line(strike + 90, dip)
    t = np.linspace(0, np.pi, n)[:, None]
    return np.cos(t) * s + np.sin(t) * dd


def pole(strike, dip):
    return line(strike - 90, 90 - dip)


fig, axs = plt.subplots(1, 2, figsize=(8, 4.3))
c = np.linspace(0, 2 * np.pi, 121)
for ax in axs:
    ax.plot(np.cos(c), np.sin(c), color=INK, lw=1.4)
    for k, lab in enumerate("NESW"):
        x, y = np.sin(k * np.pi / 2), np.cos(k * np.pi / 2)
        ax.plot([x, 1.04 * x], [y, 1.04 * y], color=INK, lw=1.2)
        ax.text(1.12 * x, 1.12 * y, lab, ha="center", va="center")
    ax.plot(0, 0, "+", color=INK, ms=6)
    bare(ax)
ax = axs[0]
A, B = (30, 40), (150, 60)
for (s, dd), col, ls, nm, off, po in ((A, RED, "-", "A", (.05, .02), (.07, -.03)), (B, BLUE, "--", "B", (-.17, -.06), (-.07, -.03))):
    x, y = proj(plane(s, dd))
    ax.plot(x, y, color=col, ls=ls)
    m = 14
    ax.text(x[m] + off[0], y[m] + off[1], nm, color=col, fontsize=13)
    x, y = proj(pole(s, dd))
    ax.plot(x, y, "o" if nm == "A" else "s", color=col)
    ax.text(x[0] + po[0], y[0] + po[1], "pole " + nm, color=col, ha="left" if nm == "A" else "right", fontsize=10)
x, y = proj(np.cross(pole(*A), pole(*B)))
ax.plot(x, y, "D", color=INK, ms=7)
ax.text(x[0] + .07, y[0] - .08, "169/29", fontsize=10, bbox=dict(fc="white", ec="none", pad=.6, alpha=.8))
ax.set_title("two planes", y=1.08)
# computer-generated folded bedding: poles scattered 5 degrees about the girdle normal to 169/29
ax = axs[1]
rng = np.random.default_rng(4)
axis = np.cross(pole(*A), pole(*B)); axis /= np.linalg.norm(axis)
axis = axis if axis[2] < 0 else -axis
nA, nB = pole(*A), pole(*B)
e1 = -(nA + nB); e1 /= np.linalg.norm(e1); e2 = np.cross(axis, e1)
t = np.radians(np.concatenate([rng.normal(-42, 9, 16), rng.normal(42, 9, 16), rng.uniform(-42, 42, 10)]))
P = np.cos(t)[:, None] * e1 + np.sin(t)[:, None] * e2 + np.radians(5) * rng.normal(size=(42, 3))
P /= np.linalg.norm(P, axis=1)[:, None]
w, V = np.linalg.eigh(P.T @ P / len(P))
b = V[:, 0] if V[2, 0] < 0 else -V[:, 0]
print("eigenvalues", w, "axis", np.degrees(np.arctan2(b[0], b[1])) % 360, np.degrees(np.arcsin(-b[2])))
x, y = proj(P)
ax.plot(x, y, "o", color=INK, ms=3.5, mfc="none", mew=1)
g = np.linspace(0, np.pi, 61)[:, None]
h = np.cross(b, [0, 0, 1.0]); h /= np.linalg.norm(h); k = np.cross(b, h); k = k if k[2] < 0 else -k
x, y = proj(np.cos(g) * h + np.sin(g) * k)
ax.plot(x, y, color=GREEN, lw=1.6, ls="--")
x, y = proj(b)
ax.plot(x, y, "D", color=RED, ms=7)
ax.text(x[0] + .08, y[0] - .1, "fold axis", color=RED, fontsize=10)
ax.text(-.2, .62, "girdle", color=GREEN, fontsize=10, ha="center")
ax.set_title("poles of a folded bed", y=1.08)
save(fig)
