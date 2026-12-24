"""Power counting for a scalar field with interaction phi^n in d spacetime dimensions.

Left: mass dimension of the coupling, d - n(d - 2)/2, whose sign gives the class of the theory.
Right: superficial degree of divergence D = 4 - E - [g] V of two-point diagrams (E = 2) in d = 4.
Used by content/quantum-field-theory/renormalization/renormalizability.md.

Run: python figures/quantum-field-theory/renormalization/power-counting.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py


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


def dim(n, d):
    """Mass dimension of the coupling of phi^n in d dimensions."""
    return d - n * (d - 2) / 2


W, H = 690, 330
L, T = [], []
CW, CH, X0, YT = 48, 40, 62, 50
for r, d in enumerate((2, 3, 4, 5, 6)):
    y = YT + r * CH
    T.append(txt(X0 - 10, y + CH / 2 + 4, d, "end"))
    for c, n in enumerate((3, 4, 5, 6, 8)):
        x, g = X0 + c * CW, dim(n, d)
        kind = "+" if g > 0 else "0" if g == 0 else "-"
        fill, color = {"+": ("#e3ebdc", GREEN), "0": ("#dbe5ec", BLUE), "-": ("#fff", RED)}[kind]
        L.append(f'<rect x="{x}" y="{y}" width="{CW}" height="{CH}" fill="{fill}" stroke="{INK}" '
                 f'stroke-width="{2.6 if kind == "0" else 0.7}"/>')
        label = f"{g:+g}".replace("-", "−") if g else "0"
        T.append(txt(x + CW / 2, y + CH / 2 + 5, label, size=13, fill=color))
for c, n in enumerate((3, 4, 5, 6, 8)):
    T.append(txt(X0 + (c + 0.5) * CW, YT - 8, f"φ{sup(n)}"))
T.append(txt(X0 - 12, YT - 8, "d", "end"))
T.append(txt(X0 + 2.5 * CW, 18, "mass dimension of the coupling"))
yl = YT + 5 * CH + 24
for i, (s, col) in enumerate((("positive: super-renormalizable", GREEN), ("0, thick frame: renormalizable", BLUE),
                              ("negative: non-renormalizable", RED))):
    T.append(txt(X0, yl + 18 * i, s, "start", 12, col))

Y0, Y1 = 270, 30


def px(v):
    return 385 + v / 6 * 250


def py(D):
    return Y0 - (D + 6) / 16 * (Y0 - Y1)


L.append(f'<path d="M{px(0):.0f} {Y1}V{Y0}H{px(6):.0f}" stroke="{INK}"/>')
ticks = "".join(f"M{px(v):.1f} {Y0}v5" for v in range(7))
ticks += "".join(f"M{px(0):.0f} {py(D):.1f}h-5" for D in range(-6, 11, 2))
L.append(f'<path d="{ticks}" stroke="{INK}"/>')
L.append(line([(px(0), py(0)), (px(6), py(0))], INK, "2 4", 1))
for v in range(7):
    T.append(txt(px(v), Y0 + 18, v))
for D in range(-6, 11, 2):
    T.append(txt(px(0) - 9, py(D) + 4, str(D).replace("-", "−"), "end"))
T.append(txt(px(3), Y0 + 40, "number of vertices V"))
T.append(txt(px(0) - 30, 18, "degree of divergence D (E = 2, d = 4)", "start"))
for n, color, dash, vs in ((3, GREEN, "2 3", (2, 4, 6)), (4, BLUE, "", (1, 2, 3, 4, 5, 6)),
                           (6, RED, "7 4", (1, 2, 3, 4))):
    pts = [(px(v), py(2 - dim(n, 4) * v)) for v in vs]
    L.append(line(pts, color, dash))
    for x, y in pts:
        L.append({3: f'<path d="M{x:.1f} {y - 6:.1f}l5.5 10h-11z" fill="{color}"/>',
                  4: f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.5" fill="{color}"/>',
                  6: f'<rect x="{x - 4.5:.1f}" y="{y - 4.5:.1f}" width="9" height="9" '
                     f'fill="{color}"/>'}[n])
    lx, ly = {3: (px(6) - 8, py(-4) - 16), 4: (px(6) - 6, py(2) - 12), 6: (px(4) + 12, py(10) + 4)}[n]
    T.append(txt(lx, ly, f"φ{sup(n)}", "start", 13, color))
T.append(txt(px(0.3), py(-5), "D &lt; 0: superficially convergent", "start", 11))
save(W, H, L, T)
