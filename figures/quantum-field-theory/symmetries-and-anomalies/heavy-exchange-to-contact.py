"""Exchange of a heavy particle and its low-energy expansion.

Left: exchange of a heavy scalar of mass M between light particles, replaced at low energy by contact
vertices with growing powers of s/M^2. Right: one-channel amplitude in units of kappa^2/M^2, exact
1/(1 - x^2) with x = sqrt(s)/M, and the sums of its first one, two and three terms.
Used by content/quantum-field-theory/symmetries-and-anomalies/effective-field-theories.md.

Writes a small hand-built SVG next to this script.
"""
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H = 660, 300
X0, X1, Y0, Y1, YMAX = 370, 640, 250, 24, 5.0


def px(x):
    return X0 + x * (X1 - X0)


def py(y):
    return Y0 - y / YMAX * (Y0 - Y1)


def it(s):
    return s    # plain: some renderers misplace styled spans inside centred text


def curve(f, lo, hi, style, n=60):
    pts = [(lo + (hi - lo) * i / n) for i in range(n + 1)]
    return f'<polyline points="{" ".join(f"{px(x):.1f},{py(f(x)):.1f}" for x in pts)}" {style}/>'


def legs(x, y, a=26, b=30):
    """Two external lines meeting at (x, y) from the left (a < 0) or right."""
    return f"M{x - a} {y - b}L{x} {y}L{x - a} {y + b}"


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
       f'<g fill="none" stroke="{INK}" stroke-width="1.6">']
out.append(f'<path d="{legs(110, 75)}{legs(200, 75, -26)}"/>')
out.append(f'<path d="M110 72.5H200M110 77.5H200" stroke="{RED}" stroke-width="2"/>')
for x in (62, 165, 268):
    out.append(f'<path d="{legs(x, 195)}{legs(x, 195, -26)}"/>')
out.append(f'<path d="M{X0} {Y1}V{Y0}H{X1}" stroke-width="1"/>')
ticks = "".join(f"M{px(i / 4):.1f} {Y0}v4" for i in range(5)) + "".join(f"M{X0} {py(i):.1f}h-4" for i in range(6))
out.append(f'<path d="{ticks}" stroke-width="1"/>')
out.append(curve(lambda x: 1 / (1 - x * x), 0, 0.8944, f'stroke="{INK}" stroke-width="2.4"'))
SUMS = [(1, RED, "2 4"), (2, BLUE, "8 4"), (3, GREEN, "8 3 2 3")]
for n, c, d in SUMS:
    out.append(curve(lambda x: sum(x ** (2 * k) for k in range(n)), 0, 1,
                     f'stroke="{c}" stroke-width="2" stroke-dasharray="{d}"'))
out.append(f'<path d="M{px(1):.1f} {Y1}V{Y0}" stroke-width="1" stroke-dasharray="1 3"/>')
KEY = [("exact", INK, "")] + [(f"{n} term{'s' if n > 1 else ''}", c, d) for n, c, d in SUMS]
for i, (t, c, d) in enumerate(KEY):
    out.append(f'<path d="M390 {40 + 19 * i}h34" stroke="{c}" stroke-width="2.2"' + (f' stroke-dasharray="{d}"' if d else "") + "/>")
out.append("</g>")
for x, y in ((110, 75), (200, 75)):
    out.append(f'<circle cx="{x}" cy="{y}" r="3.5"/>')
for x, r in ((62, 5), (165, 5), (268, 5)):
    out.append(f'<circle cx="{x}" cy="195" r="{r}" fill="{BLUE}"/>')
for i, (t, *_ ) in enumerate(KEY):
    out.append(f'<text x="431" y="{44 + 19 * i}">{t}</text>')
out.append('<g text-anchor="middle">')
out.append(f'<text x="155" y="62" fill="{RED}">heavy, mass {it("M")}</text>')
out.append('<text x="155" y="140">at energies far below M</text>')
out.append('<text x="26" y="200" font-size="15">≈</text><text x="114" y="200" font-size="15">+</text>'
           '<text x="217" y="200" font-size="15">+</text><text x="315" y="200" font-size="15">+ …</text>')
for x, t in ((62, "1"), (165, f'{it("s")}/{it("M")}²'), (268, f'({it("s")}/{it("M")}²)²')):
    out.append(f'<text x="{x}" y="248">{t}</text>')
for i in range(5):
    out.append(f'<text x="{px(i / 4):.1f}" y="{Y0 + 17}">{i / 4:g}</text>')
out.append(f'<text x="{(X0 + X1) / 2:.0f}" y="{Y0 + 37}">energy √{it("s")} / {it("M")}</text>')
out.append(f'<text transform="translate(338 137) rotate(-90)">amplitude × {it("M")}² / {it("κ")}²</text>')
out.append('</g><g text-anchor="end">' + "".join(f'<text x="{X0 - 7}" y="{py(i) + 4:.1f}">{i}</text>' for i in range(6)) + "</g></svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
