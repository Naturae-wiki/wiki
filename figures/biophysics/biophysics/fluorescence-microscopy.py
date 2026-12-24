"""Fluorescence microscope: light path, two-point resolution, localisation precision.

Images of points are Airy patterns, (2 J1(v)/v)^2 with v = 2 pi NA x / lambda, for 510 nm and
NA 1.4; J1 from its integral formula. Localisation: s / sqrt(N), s = FWHM / 2.355.
Used by content/biophysics/biophysics/fluorescence-microscopy.md

Writes a small hand-built SVG (no matplotlib) next to this script.
"""
from math import cos, log10, pi, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 370
LAM, NA = 510, 1.4
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
for k, c in (("b", BLUE), ("g", GREEN)):
    o.append(f'<marker id="{k}" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="9" markerHeight="9" '
             f'markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L8 4L0 8z" fill="{c}"/></marker>')


def text(x, y, s, anchor="middle", extra=""):
    o.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" {extra}>{s}</text>')


def path(d, c=INK, w=1.4, extra="", f="none"):
    o.append(f'<path d="{d}" fill="{f}" stroke="{c}" stroke-width="{w}" {extra}/>')


# light path
text(105, 18, "light path", extra='font-weight="bold"')
o.append(f'<rect x="100" y="38" width="66" height="24" rx="3" fill="white" stroke="{INK}" stroke-width="1.6"/>')
text(133, 54, "camera")
path("M100 96H166", GREEN, 6)
text(92, 92, "filter: passes", "end", 'font-size="11"')
text(92, 106, "long waves", "end", 'font-size="11"')
path("M104 196L162 138", INK, 3)
text(174, 142, "dichroic", "start", 'font-size="11"')
text(174, 156, "mirror", "start", 'font-size="11"')
path("M98 236Q133 222 168 236Q133 250 98 236z", INK, 1.6, f="#e7eef2")
text(174, 240, "objective", "start", 'font-size="11"')
path("M88 300H178", INK, 3)
text(133, 320, "labelled sample")
o.append(f'<circle cx="133" cy="296" r="5" fill="{GREEN}"/>')
path("M14 171H129V290", BLUE, 2.4, 'marker-end="url(#b)"')
path("M139 288V66", GREEN, 2.4, 'stroke-dasharray="7 4" marker-end="url(#g)"')
text(14, 146, "exciting light,", "start", f'fill="{BLUE}"')
text(14, 161, "short wave", "start", f'fill="{BLUE}"')
text(8, 262, "fluorescence,", "start", f'fill="{GREEN}"')
text(8, 277, "longer wave", "start", f'fill="{GREEN}"')


def airy(x):
    v = 2 * pi * NA * abs(x) / LAM
    if v < 1e-6:
        return 1
    j1 = sum(cos(t - v * sin(t)) for t in ((i + .5) * pi / 200 for i in range(200))) / 200
    return (2 * j1 / v)**2


# two points
X0, X1 = 266, 426
fx = lambda x: round(X0 + (x + 500) / 1000 * (X1 - X0))
text(346, 18, "two points, imaged", extra='font-weight="bold"')
for base, sep, lab in ((112, 120, "120 nm: one"), (212, 222, "222 nm: just two"), (312, 400, "400 nm: two")):
    f = lambda x: airy(x - sep / 2) + airy(x + sep / 2)
    xs = [-500 + 20 * i for i in range(51)]
    top = max(f(x) for x in xs)
    path(f"M{X0} {base}H{X1}", INK, 1)
    for s in (-1, 1):
        path("M" + "L".join(f"{fx(x)} {round(base - 62 * airy(x - s * sep / 2) / top)}" for x in xs[::2]),
             OCHRE, 1, 'stroke-dasharray="3 3"')
        path(f"M{fx(s * sep / 2)} {base}v7", RED, 2.4)
    path("M" + "L".join(f"{fx(x)} {round(base - 62 * f(x) / top)}" for x in xs), BLUE, 2.4)
    text(346, base - 70, lab)
path(f"M{fx(-100)} 334H{fx(100)}", INK, 3)
text(fx(110), 338, "200 nm", "start", 'font-size="11"')
text(346, 360, "red ticks: true positions", extra='font-size="11"')

# localisation
lo, hi = 0, 200
for _ in range(40):
    m = (lo + hi) / 2
    lo, hi = (m, hi) if airy(m) > .5 else (lo, m)
S = 2 * lo / 2.35482
PX, QX, PY, QY = 506, 664, 300, 60
gx = lambda n: round(PX + (log10(n) - 1) / 4 * (QX - PX))
gy = lambda d: round(PY - (log10(d) + 1) / 4 * (PY - QY))
text(585, 18, "locating one molecule", extra='font-weight="bold"')
text(585, 34, "(ideal case)")
path(f"M{PX} {QY}V{PY}H{QX}")
for i, n in enumerate((10, 100, 1000, 10**4, 10**5)):
    path(f"M{gx(n)} {PY}v5")
    text(gx(n), PY + 20, "10" + "¹²³⁴⁵"[i])
for d, s in ((.1, "0.1"), (1, "1"), (10, "10"), (100, "100"), (1000, "1000")):
    path(f"M{PX} {gy(d)}h-5")
    text(PX - 8, gy(d) + 4, s, "end")
path(f"M{PX} {gy(2 * lo)}H{QX}", OCHRE, 2, 'stroke-dasharray="6 4"')
text(PX + 6, gy(2 * lo) - 8, "width of the image", "start", f'fill="{OCHRE}"')
path(f"M{gx(10)} {gy(S / sqrt(10))}L{gx(1e5)} {gy(S / sqrt(1e5))}", BLUE, 2.6)
o.append(f'<circle cx="{gx(1000)}" cy="{gy(S / sqrt(1000))}" r="4.5" fill="{BLUE}"/>')
text(gx(1000) - 2, gy(S / sqrt(1000)) - 24, "1000 photons:", "start", f'fill="{BLUE}"')
text(gx(1000) + 10, gy(S / sqrt(1000)) - 9, "2.5 nm", "start", f'fill="{BLUE}"')
text(585, 342, "photons detected, N")
o.append('<text transform="translate(458 180) rotate(-90)" text-anchor="middle">uncertainty (nm)</text>')
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
if __name__ == "__main__":
    print("FWHM", 2 * lo, "s", S, "N=10", S / sqrt(10), "N=1000", S / sqrt(1000))
