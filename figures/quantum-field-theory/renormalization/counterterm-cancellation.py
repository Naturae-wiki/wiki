"""Counterterms of phi^4 theory at one loop: diagrams, and the bare coupling against the cutoff.

Left: the divergent loops are paired with counterterm vertices (crossed circles) and the sums are
finite. Right: with the renormalized coupling fixed at 1, the bare coupling grows with the cutoff
while the amplitude at 600 MeV and 90 degrees settles (m = 135 MeV, exact one-loop integrals).
Used by content/quantum-field-theory/renormalization/counterterms.md.

Run: python figures/quantum-field-theory/renormalization/counterterm-cancellation.py
"""
from math import log, log10, pi, sqrt
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py


def txt(x, y, s, anchor="middle", size=12, fill=INK, box=0):
    """Label; box > 0 puts a white rectangle of that width behind it."""
    left = {"middle": x - box / 2, "start": x - 2, "end": x - box + 2}[anchor]
    rect = (f'<rect x="{left:.1f}" y="{y - size:.1f}" width="{box}" height="{size + 4}" '
            f'fill="#fff"/>' if box else "")
    return (f'{rect}<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" font-size="{size}" '
            f'fill="{fill}">{s}</text>')


def sup(n):
    """Superscript digit."""
    return "⁰¹²³⁴⁵⁶⁷⁸⁹"[n]


def line(pts, color, dash="", width=2):
    d = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<path d="{d}" stroke="{color}" stroke-width="{width}"{extra}/>'


def save(w, h, lines, text):
    out = "\n".join([f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" '
                     f'height="{h}" font-family="DejaVu Sans, Verdana, sans-serif" fill="{INK}">',
                     '<g fill="none" stroke-linejoin="round">', *lines, "</g>", *text, "</svg>"])
    Path(__file__).with_suffix(".svg").write_text(out + "\n", encoding="utf-8")


M = 135.0


def loop(s, lam, n=4000):
    """Real part of 16 pi^2 I(s) with a cutoff: integral over the Feynman parameter."""
    tot = 0.0
    for i in range(n):
        x = (i + 0.5) / n
        d = M * M - x * (1 - x) * s
        tot += log(abs(1 + lam ** 2 / d)) - lam ** 2 / (lam ** 2 + d)
    return tot / n


S = 600.0 ** 2
TU = -(S - 4 * M * M) / 2
W, H, Y0, Y1 = 690, 300, 240, 30
L, T = [], []


def px(e):            # log10 of the cutoff in MeV, 3 to 6
    return 430 + (e - 3) / 3 * 235


def py(v):            # 0.95 to 1.20
    return Y0 - (v - 0.95) / 0.25 * (Y0 - Y1)


bare, amp = [], []
for i in range(25):
    e = 3 + i / 8
    lam = 10 ** e
    dl = (loop(4 * M * M, lam) + 2 * loop(0, lam)) / (32 * pi ** 2)
    re_m = -1 + (loop(S, lam) + 2 * loop(TU, lam)) / (32 * pi ** 2) - dl
    bare.append((px(e), py(1 + dl)))
    amp.append((px(e), py(-re_m)))
L.append(f'<path d="M{px(3)} {Y1}V{Y0}H{px(6)}" stroke="{INK}"/>')
ticks = "".join(f"M{px(e):.1f} {Y0}v5" for e in range(3, 7))
ticks += "".join(f"M{px(3)} {py(v):.1f}h-5" for v in (0.95, 1.0, 1.05, 1.1, 1.15, 1.2))
L.append(f'<path d="{ticks}" stroke="{INK}"/>')
L.append(line([(px(3), py(1)), (px(6), py(1))], INK, "2 4", 1))
L.append(line(bare, RED, "7 4"))
L.append(line(amp, BLUE))
for e in range(3, 7):
    T.append(txt(px(e), Y0 + 18, f"10{sup(e)}"))
for v in (0.95, 1.0, 1.05, 1.1, 1.15, 1.2):
    T.append(txt(px(3) - 9, py(v) + 4, f"{v:.2f}", "end"))
T.append(txt((px(3) + px(6)) / 2, Y0 + 40, "cutoff Λ in MeV"))
T.append(txt(px(3) + 10, py(1.12), "bare coupling λ₀", "start", fill=RED))
T.append(txt(px(4.05), py(1.024), "amplitude −Re M", "start", fill=BLUE))
T.append(txt(px(4.6), py(0.98), "renormalized coupling 1", "middle", 11))

# --- Left: diagrams ---


def cross(x, y):
    r = 8
    k = r / sqrt(2)
    return (f'<circle cx="{x}" cy="{y}" r="{r}" stroke="{RED}" stroke-width="2" fill="#fff"/>'
            f'<path d="M{x - k:.1f} {y - k:.1f}l{2 * k:.1f} {2 * k:.1f}m0 {-2 * k:.1f}'
            f'l{-2 * k:.1f} {2 * k:.1f}" stroke="{RED}" stroke-width="2"/>')


def dot(x, y):
    return f'<circle cx="{x}" cy="{y}" r="4" fill="{INK}"/>'


Y = 85
L.append(line([(20, Y), (110, Y)], BLUE))
L.append(f'<circle cx="65" cy="{Y - 21}" r="21" stroke="{BLUE}" stroke-width="2"/>' + dot(65, Y))
L.append(line([(155, Y), (245, Y)], BLUE) + cross(200, Y))
T += [txt(132, Y + 5, "+", size=16), txt(270, Y + 5, "=  finite", "start", 13)]
T += [txt(65, Y + 24, "loop in Σ", size=11),
      txt(200, Y + 24, "mass counterterm", size=11)]
Y = 195
L.append(f'<ellipse cx="65" cy="{Y}" rx="24" ry="17" stroke="{BLUE}" stroke-width="2"/>')
L.append(f'<path d="M20 {Y - 25}L41 {Y}L20 {Y + 25}M110 {Y - 25}L89 {Y}L110 {Y + 25}'
         f'M175 {Y - 25}L225 {Y + 25}M175 {Y + 25}L225 {Y - 25}" stroke="{BLUE}" stroke-width="2"/>')
L.append(dot(41, Y) + dot(89, Y) + cross(200, Y))
T += [txt(132, Y + 5, "+", size=16), txt(270, Y + 5, "=  finite", "start", 13)]
T += [txt(65, Y + 48, "loop, three channels", size=11),
      txt(200, Y + 48, "coupling counterterm", size=11)]
save(W, H, L, T)
