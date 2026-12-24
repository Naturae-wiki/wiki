"""Stark effect of the hydrogen n = 2 level, with and without fine structure.

The eight states |l, m_l, m_s> of n = 2 are coupled by the field through the single matrix
element <2s|z|2p, m_l = 0> = -3 a0. The script diagonalizes the 8 x 8 Hamiltonian
  H = fine structure (2p3/2 is 10.97 GHz above 2p1/2) + Lamb shift (2s1/2 is 1.0578 GHz above
      2p1/2) + e F z
for fields F from 0 to 5 kV/cm. Solid curves: the resulting levels (each is doubly degenerate,
+m_j and -m_j). Dashed grey lines: the pure linear Stark effect, +-3 e a0 F and 0, drawn from the
centre of gravity of n = 2, which is what the levels follow once the Stark shift is much larger
than the fine structure.
Used by content/atomic-molecular-optical-physics/one-electron-atoms/stark-effect.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/atomic-molecular-optical-physics/one-electron-atoms/stark-effect-n2.py
"""
from pathlib import Path

import numpy as np

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
GREY = "#8a837d"
A0_E_OVER_H = 5.29177210544e-11 * 1.602176634e-19 / 6.62607015e-34  # e a0 / h, Hz per (V/m)
FS = 10.97e9      # 2p3/2 - 2p1/2, Hz
LAMB = 1.0578e9   # 2s1/2 - 2p1/2, Hz
F_MAX = 5.0       # kV/cm
W, H = 640, 360
X0, X1, Y0, Y1 = 70, 470, 320, 20    # plot box: left, right, bottom, top
E_LO, E_HI = -20.0, 28.0             # GHz

# basis: (l, m_l, m_s)
BASIS = [(0, 0, s) for s in (0.5, -0.5)] + [(1, m, s) for m in (-1, 0, 1) for s in (0.5, -0.5)]


def ldots():
    """L.S (units of hbar^2) in the basis, nonzero only for l = 1."""
    n = len(BASIS)
    M = np.zeros((n, n))
    for a, (la, ma, sa) in enumerate(BASIS):
        for b, (lb, mb, sb) in enumerate(BASIS):
            if la != 1 or lb != 1:
                continue
            if (ma, sa) == (mb, sb):
                M[a, b] += ma * sa
            # (L+ S- + L- S+)/2 ; for l = 1, L+-|m> = sqrt(2 - m(m+-1))|m+-1>, S+-|-+1/2> = |+-1/2>
            if ma == mb + 1 and sa == sb - 1:
                M[a, b] += 0.5 * np.sqrt(2 - mb * (mb + 1))
            if ma == mb - 1 and sa == sb + 1:
                M[a, b] += 0.5 * np.sqrt(2 - mb * (mb - 1))
    return M


def hamiltonian(field_kv_cm):
    """H / h in GHz, energies measured from 2p1/2."""
    LS = ldots()
    p32 = (LS + np.diag([0, 0] + [1] * 6)) / 1.5        # projector on j = 3/2 (L.S = 1/2 there)
    Hm = FS * p32 + LAMB * np.diag([1, 1] + [0] * 6)
    w = 3 * A0_E_OVER_H * field_kv_cm * 1e5              # |e a0 F| * 3 / h
    for a, (la, ma, sa) in enumerate(BASIS):
        for b, (lb, mb, sb) in enumerate(BASIS):
            if la == 0 and lb == 1 and mb == 0 and sa == sb:
                Hm[a, b] = Hm[b, a] = -w
    return Hm / 1e9


def levels(f):
    """The four distinct levels at field f: three with m_j = 1/2, then the m_j = 3/2 one.

    m_j = m_l + m_s is conserved, so each block is diagonalized on its own; sorting within a
    block cannot swap levels, because levels of the same m_j never cross.
    """
    Hm = hamiltonian(f)
    mj = [m + s for _, m, s in BASIS]
    half = [a for a in range(len(BASIS)) if mj[a] == 0.5]
    three = [a for a in range(len(BASIS)) if mj[a] == 1.5]
    e_half = np.linalg.eigvalsh(Hm[np.ix_(half, half)])
    e_three = np.linalg.eigvalsh(Hm[np.ix_(three, three)])
    return np.concatenate([e_half, e_three])


def it(t):
    return f'<tspan font-style="italic">{t}</tspan>'


def sub(t):
    return f'<tspan dy="3" font-size="9">{t}</tspan><tspan dy="-3"> </tspan>'


def xp(f):
    return round(X0 + f / F_MAX * (X1 - X0))


def yp(e):
    return round(Y0 - (e - E_LO) / (E_HI - E_LO) * (Y0 - Y1))


fields = np.linspace(0, F_MAX, 26)
curves = np.array([levels(f) for f in fields])    # four distinct levels at each field
centre = (2 * LAMB + 2 * 0 + 4 * FS) / 8 / 1e9     # centre of gravity of n = 2, GHz
slope = 3 * A0_E_OVER_H * 1e5 / 1e9                # GHz per kV/cm

# the m_j = 3/2 level does not move
flat = 3
assert np.ptp(curves[:, flat]) < 1e-9
colour_of = {0: BLUE, 1: GREEN, 2: RED}

out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
       '<g fill="none" stroke-linejoin="round">',
       f'<path d="M{X0} {Y1}V{Y0}H{X1}" stroke="{INK}"/>']
ticks = "".join(f"M{xp(f)} {Y0}v5" for f in range(6))
ticks += "".join(f"M{X0} {yp(e)}h-5" for e in range(-20, 29, 10))
out.append(f'<path d="{ticks}" stroke="{INK}"/>')
# linear Stark effect without fine structure
lin = "".join(f"M{xp(0)} {yp(centre + k * 0)}L{xp(F_MAX)} {yp(centre + k * slope * F_MAX)}"
              for k in (-1, 0, 1))
out.append(f'<path d="{lin}" stroke="{GREY}" stroke-dasharray="5 4"/>')
for k in range(4):
    col = OCHRE if k == flat else colour_of[k]
    dash = ' stroke-dasharray="2 3"' if k == flat else (' stroke-dasharray="7 3"' if col == GREEN
                                                        else "")
    pts = " ".join(f"{xp(f)},{yp(e)}" for f, e in zip(fields, curves[:, k]))
    out.append(f'<polyline points="{pts}" stroke="{col}" stroke-width="2.5"{dash}/>')
out.append("</g>")

out.append('<g text-anchor="middle">')
for f in range(6):
    out.append(f'<text x="{xp(f)}" y="{Y0 + 18}">{f}</text>')
out.append(f'<text x="{(X0 + X1) // 2}" y="{Y0 + 36}">electric field (kV/cm)</text>')
out.append(f'<text transform="translate(20 {(Y0 + Y1) // 2}) rotate(-90)">'
           f'energy / h above 2p1/2 (GHz)</text>')
out.append("</g>")
for e in range(-20, 29, 10):
    out.append(f'<text x="{X0 - 8}" y="{yp(e) + 4}" text-anchor="end">'
               f'{str(e).replace("-", "−")}</text>')
# zero-field labels
for name, e, dy in (("2p", FS / 1e9, -6), ("2s", LAMB / 1e9, -6), ("2p", 0, 16)):
    j = "3/2" if e == FS / 1e9 else "1/2"
    out.append(f'<text x="{X0 + 6}" y="{yp(e) + dy}" font-size="11">{name}{sub(j)}</text>')
# right-hand labels
xr = X1 + 8
for k in range(4):
    col = OCHRE if k == flat else colour_of[k]
    e_end = curves[-1, k]
    mj = f'|{it("m")}{sub("j")}|'
    lab = f"{mj} = 3/2, unshifted" if k == flat else f"{mj} = 1/2"
    dy = {flat: -6, 0: 12}.get(k, 4)
    out.append(f'<text x="{xr}" y="{yp(e_end) + dy}" fill="{col}" font-size="11">{lab}</text>')
out.append(f'<text x="{xr}" y="{yp(centre + slope * F_MAX) - 14}" fill="{GREY}" font-size="11">'
           f'+3{it("e a")}{sub("0")}{it("F")}</text>')
out.append(f'<text x="{xr}" y="{yp(centre - slope * F_MAX) - 4}" fill="{GREY}" font-size="11">'
           f'−3{it("e a")}{sub("0")}{it("F")}</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
