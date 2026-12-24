"""Matrix product states: the diagram, and why truncation works for a ground state.

Left: a state of N sites as one tensor with N legs, and as a chain of small tensors.
Right: weight discarded when a cut through the middle of 20 spins 1/2 keeps D Schmidt states, for
the ground state of the open Heisenberg chain (exact diagonalization) and for a random state.
Used by content/computational-physics/computational-methods/tensor-network-methods.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/computational-physics/computational-methods/mps-truncation.py  (about a minute)
"""
from math import log2, log10
from pathlib import Path

import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.linalg import eigsh

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
N = 20


def ground_state():
    """Ground state of H = sum S_i.S_{i+1} on an open chain, in the full 2^N basis."""
    states = np.arange(1 << N)
    states = states[np.bitwise_count(states) == N // 2]
    size = len(states)
    rows, cols, diag = [], [], np.zeros(size)
    for i in range(N - 1):
        differ = ((states >> i) ^ (states >> (i + 1))) & 1
        diag += 0.25 - 0.5 * differ
        k = np.nonzero(differ)[0]
        rows.append(np.searchsorted(states, states[k] ^ (3 << i)))
        cols.append(k)
    rows, cols = np.concatenate(rows), np.concatenate(cols)
    h = csr_matrix((np.full(len(rows), 0.5), (rows, cols)), shape=(size, size))
    h.setdiag(diag)
    energy, vec = eigsh(h, k=1, which="SA", tol=1e-13)
    psi = np.zeros(1 << N)
    psi[states] = vec[:, 0]
    return energy[0], psi


def discarded(psi):
    """Discarded weight against D = 1, 2, 4, ... for the cut in the middle."""
    p = np.linalg.svd(psi.reshape(1 << N // 2, -1), compute_uv=False) ** 2
    return [(1 << k, p[1 << k:].sum()) for k in range(10)]


energy, psi = ground_state()
rand = np.random.default_rng(1).normal(size=1 << N)
ground, random = discarded(psi), discarded(rand / np.linalg.norm(rand))
print("ground-state energy / J", energy)
for (d, a), (_, b) in zip(ground, random):
    print(d, a, b)

o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 330" width="700" height="330" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
# --- Left: diagrams ---
xs = [40 + 48 * i for i in range(6)]
o.append(f'<path d="{"".join(f"M{x} 82v34" for x in xs)}" stroke="{INK}" stroke-width="1.5"/>'
         f'<rect x="22" y="52" width="276" height="30" rx="8" fill="{BLUE}" fill-opacity="0.2" stroke="{BLUE}" '
         f'stroke-width="2"/><text x="160" y="72" text-anchor="middle">Ψ : 2⁶ = 64 numbers</text>'
         '<text x="160" y="36" text-anchor="middle">one tensor with a leg for each site</text>')
o += [f'<text x="{x}" y="132" text-anchor="middle">s{"₁₂₃₄₅₆"[i]}</text>' for i, x in enumerate(xs)]
o.append(f'<path d="M160 146v24m-4 -7l4 7l4 -7" stroke="{INK}" fill="none"/>'
         '<text x="172" y="163">singular value decompositions</text>')
o.append(f'<path d="M{xs[0]} 216H{xs[-1]}" stroke="{RED}" stroke-width="3"/>'
         f'<path d="{"".join(f"M{x} 230v32" for x in xs)}" stroke="{INK}" stroke-width="1.5"/>')
o += [f'<circle cx="{x}" cy="216" r="15" fill="white"/><circle cx="{x}" cy="216" r="15" fill="{BLUE}" '
      f'fill-opacity="0.2" stroke="{BLUE}" stroke-width="2"/>'
      f'<text x="{x}" y="220" text-anchor="middle">A{"₁₂₃₄₅₆"[i]}</text>' for i, x in enumerate(xs)]
o += [f'<text x="{x + 24}" y="204" fill="{RED}" text-anchor="middle">{d}</text>'
      for x, d in zip(xs, (2, 4, 8, 4, 2))]
o += [f'<text x="{x}" y="278" text-anchor="middle">s{"₁₂₃₄₅₆"[i]}</text>' for i, x in enumerate(xs)]
o.append(f'<text x="160" y="302" text-anchor="middle">bond dimensions of an exact chain in red;</text>'
         '<text x="160" y="318" text-anchor="middle">truncation limits every bond to D</text>')
# --- Right: discarded weight ---
XA, XB, YA, YB = 390, 670, 40, 280
px = lambda d: XA + log2(d) / 9 * (XB - XA)
py = lambda w: YB - (log10(w) + 14) / 14 * (YB - YA)
sup = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")
ticks = range(-14, 1, 2)
o.append(f'<path d="M{XA} {YA}V{YB}H{XB}' + "".join(f"M{XA} {py(10.0 ** k):.1f}h-4" for k in ticks)
         + "".join(f"M{px(1 << k):.1f} {YB}v4" for k in range(10)) + f'" fill="none" stroke="{INK}"/>')
o += [f'<text x="{XA - 8}" y="{py(10.0 ** k) + 4:.1f}" text-anchor="end">'
      f'{"1" if k == 0 else "10" + str(k).translate(sup)}</text>' for k in ticks]
o += [f'<text x="{px(1 << k):.1f}" y="{YB + 18}" text-anchor="middle">{1 << k}</text>' for k in range(10)]
for data, c, dash in ((ground, RED, ""), (random, BLUE, ' stroke-dasharray="7 4"')):
    pts = [(px(d), py(w)) for d, w in data if w > 1e-14]
    o.append(f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="none" stroke="{c}" '
             f'stroke-width="2"{dash}/>')
    o += [f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="{c}"/>' if c == RED else
          f'<rect x="{x - 4:.1f}" y="{y - 4:.1f}" width="8" height="8" fill="{c}"/>' for x, y in pts]
o.append(f'<text x="{px(12):.1f}" y="{py(1e-4):.1f}" fill="{RED}">ground state</text>'
         f'<text x="{px(16):.1f}" y="{py(2e-2):.1f}" fill="{BLUE}">random state</text>'
         f'<text x="{(XA + XB) / 2}" y="{YB + 38}" text-anchor="middle">Schmidt states kept, D</text>'
         f'<text x="{(XA + XB) / 2}" y="22" text-anchor="middle">discarded weight, cut in the middle of 20 spins</text>')
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
