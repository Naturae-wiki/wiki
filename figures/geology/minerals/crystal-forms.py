"""Six crystal forms built from face normals and drawn in the same oblique parallel projection."""
import sys
from itertools import combinations, permutations, product
from pathlib import Path as FilePath
sys.path.insert(0, str(next(p for p in FilePath(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, bare, save

signs = list(product((1, -1), repeat=3))


def cubic(hkl, perms):
    return sorted({tuple(s * v + 0 for s, v in zip(sg, p)) for p in perms(hkl) for sg in signs})


def cyc(h):
    return [h, (h[2], h[0], h[1]), (h[1], h[2], h[0])]


def rhomb(rho, up):
    """Six face normals at angle rho from the threefold axis; upper ones at azimuths up + 0, 120, 240."""
    out = []
    for k in range(3):
        a = np.radians(up + 120 * k)
        n = np.array([np.sin(rho) * np.cos(a), np.sin(rho) * np.sin(a), np.cos(rho)])
        out += [n, -n]
    return out


qz = np.arctan(2 / np.sqrt(3) * 5.4053 / 4.9133)       # quartz {101}, from c/a
cc = np.arctan(2 / np.sqrt(3) * 17.061 / 4.9896 / 4)    # calcite {104}
prism = [np.array([np.cos(a), np.sin(a), 0]) for a in np.radians(np.arange(0, 360, 60))]
shapes = [
    ("cube {100}", "halite", [(n, 1) for n in cubic((1, 0, 0), permutations)]),
    ("octahedron {111}", "magnetite", [(n, 1) for n in cubic((1, 1, 1), permutations)]),
    ("dodecahedron {110}", "garnet", [(n, 1) for n in cubic((1, 1, 0), permutations)]),
    ("pyritohedron {210}", "pyrite", [(n, 1) for n in cubic((2, 1, 0), cyc)]),
    ("rhombohedron", "calcite", [(n, 1) for n in rhomb(cc, 0)]),
    ("prism with two\nrhombohedra", "quartz", [(n, 0.75) for n in prism] + [(n, 1.45) for n in rhomb(qz, 0)] + [(n, 1.58) for n in rhomb(qz, 60)]),
]
view = np.array([np.cos(np.radians(22)) * np.cos(np.radians(-65)), np.cos(np.radians(22)) * np.sin(np.radians(-65)), np.sin(np.radians(22))])
right = np.cross([0, 0, 1], view); right /= np.linalg.norm(right)
upv = np.cross(view, right)
light = right * -0.5 + upv * 0.75 + view * 0.45
light /= np.linalg.norm(light)

fig, axes = plt.subplots(1, 6, figsize=(10.5, 2.9))
for ax, (name, mineral, planes) in zip(axes, shapes):
    N = np.array([np.asarray(n, float) / np.linalg.norm(n) for n, _ in planes])
    D = np.array([d for _, d in planes], float)
    V = []
    for i, j, k in combinations(range(len(N)), 3):
        M = N[[i, j, k]]
        if abs(np.linalg.det(M)) < 1e-6:
            continue
        v = np.linalg.solve(M, D[[i, j, k]])
        if np.all(N @ v <= D + 1e-7) and not any(np.allclose(v, w, atol=1e-6) for w in V):
            V.append(v)
    V = np.array(V)
    R = np.abs(V @ upv).max() if mineral != "calcite" else np.linalg.norm(V, axis=1).max()
    R = max(R, np.abs(V @ right).max())
    faces = 0
    for n, d in zip(N, D):
        f = V[np.abs(V @ n - d) < 1e-6]
        if len(f) < 3:
            continue
        faces += 1
        if n @ view < 1e-6:
            continue
        c = f.mean(0); e1 = f[0] - c; e1 /= np.linalg.norm(e1); e2 = np.cross(n, e1)
        f = f[np.argsort(np.arctan2((f - c) @ e2, (f - c) @ e1))] / R
        g = 0.62 + 0.36 * max(n @ light, 0)
        ax.fill(f @ right, f @ upv, fc=(g, g * 0.97, g * 0.9), ec=INK, lw=1.2, joinstyle="round")
    print(name, faces, len(V))
    ax.set_xlim(-1.08, 1.08); ax.set_ylim(-1.1, 1.75)
    ax.text(0, 1.2, name, ha="center", va="bottom", fontsize=9)
    ax.text(0, -1.35, mineral, ha="center", va="top", fontsize=10.5)
    bare(ax)
fig.tight_layout(w_pad=0.6)
save(fig)
