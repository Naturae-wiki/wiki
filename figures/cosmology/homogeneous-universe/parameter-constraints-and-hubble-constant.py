"""Combining measurements of the cosmological parameters, and the disagreement about H0.

Left: plane of the density parameters Omega_m and Omega_Lambda. Through the model (0.31, 0.69)
pass the line of flat universes, the curve of all models with the same ratio of the luminosity
distances at z = 0.5 and z = 0.05 (what supernovae measure without knowing their luminosity),
and the curve with the same angular size of the sound horizon in the microwave background
(Omega_m h^2 and the radiation density held fixed, so h varies along it). Curves are found by bisection.
Right: published values of H0 with their one-sigma errors.
Used by content/cosmology/homogeneous-universe/cosmological-parameters.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/cosmology/homogeneous-universe/parameter-constraints-and-hubble-constant.py
"""
from math import sin, sinh, sqrt
from math import log10
from pathlib import Path

W, H = 680, 330
INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"


class Plot:
    """A small plotting frame: data ranges xr, yr drawn in the pixel box (left, top, right, bottom)."""

    def __init__(self, box, xr, yr, xlog=False, ylog=False):
        self.box, self.xr, self.yr, self.xlog, self.ylog = box, xr, yr, xlog, ylog

    def x(self, v):
        f, (a, b) = (log10 if self.xlog else float), self.xr
        return self.box[0] + (f(v) - f(a)) / (f(b) - f(a)) * (self.box[2] - self.box[0])

    def y(self, v):
        f, (a, b) = (log10 if self.ylog else float), self.yr
        return self.box[3] - (f(v) - f(a)) / (f(b) - f(a)) * (self.box[3] - self.box[1])

    def axes(self, xt, yt, xlab, ylab, ypad=40):
        """Axes with ticks given as {value: label}, and axis titles."""
        l, t, r, b = self.box
        d = f"M{l} {t}V{b}H{r}" + "".join(f"M{self.x(v):.1f} {b}v4" for v in xt)
        d += "".join(f"M{l} {self.y(v):.1f}h-4" for v in yt)
        out.append(f'<path d="{d}" fill="none" stroke="{INK}"/>')
        for v, s in xt.items():
            text(self.x(v), b + 18, s, "middle")
        for v, s in yt.items():
            text(l - 7, self.y(v) + 4.5, s, "end")
        text((l + r) / 2, b + 37, xlab, "middle")
        out.append(f'<text transform="translate({l - ypad} {(t + b) / 2:.0f}) rotate(-90)" '
                   f'text-anchor="middle">{ylab}</text>')

    def curve(self, pts, color=INK, dash="", width=2):
        p = " ".join(f"{self.x(a):.1f},{self.y(b):.1f}" for a, b in pts)
        style = f' stroke-dasharray="{dash}"' if dash else ""
        out.append(f'<polyline points="{p}" fill="none" stroke="{color}" stroke-width="{width}"{style}/>')


def text(x, y, s, anchor="start", color=INK):
    fill = "" if color == INK else f' fill="{color}"'
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}"{fill}>{s}</text>')


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


def sub(s, index):
    """Italic symbol with a subscript (dy, because baseline-shift is not supported everywhere)."""
    return f'{it(s)}<tspan font-size="10" dy="3">{index}</tspan><tspan dy="-3">&#8203;</tspan>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}" '
       f'stroke-linejoin="round">']

W_M, W_R = 0.31 * 0.49, 4.18e-5          # Omega_m h^2 and Omega_r h^2 of the reference model


def distance(z, om, ol, om_r=0.0, n=400):
    """Transverse comoving distance in units of c/H0 (Simpson's rule in ln(1 + z))."""
    ok = 1 - om - ol - om_r
    top = log10(1 + z) * 2.302585093
    s = 0.0
    for i in range(n + 1):
        y = 2.718281828459045 ** (i * top / n)
        e2 = om_r * y**4 + om * y**3 + ok * y * y + ol
        if e2 <= 0:
            return float("nan")
        s += (1 if i in (0, n) else 4 if i % 2 else 2) * y / sqrt(e2)
    chi = s * top / n / 3
    if abs(ok) < 1e-9:
        return chi
    r = sqrt(abs(ok))
    return (sinh(r * chi) if ok > 0 else sin(r * chi)) / r


def supernovae(om, ol):
    return distance(0.5, om, ol) / distance(0.05, om, ol)


def cmb(om, ol):
    """Distance to z = 1090 in Mpc, up to a constant, at fixed Omega_m h^2: 1/h = sqrt(Omega_m/W_M)."""
    return distance(1090, om, ol, W_R * om / W_M) * sqrt(om)


def level(f, om, rising):
    """Omega_Lambda at which f, a rising or falling function of it, has its reference value."""
    target, lo, hi = f(0.31, 0.69), -0.4, 1.6
    for _ in range(40):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if (f(om, mid) < target) == rising else (lo, mid)
    return lo


p = Plot((58, 34, 320, 280), (0, 0.8), (0, 1.2))
p.curve([(0, 1), (0.8, 0.2)], INK, "", 1.5)
p.curve([(0, 0), (0.8, 0.4)], INK, "2 4", 1.5)
sn = [(o / 40, level(supernovae, o / 40, True)) for o in range(0, 29)]
p.curve([q for q in sn if 0 <= q[1] <= 1.2], BLUE, "8 4")
bg = [(o / 40, level(cmb, o / 40, False)) for o in range(6, 33)]
p.curve([q for q in bg if 0 <= q[1] <= 1.2], RED, "", 2.5)
out.append(f'<circle cx="{p.x(0.31):.1f}" cy="{p.y(0.69):.1f}" r="5"/>')
p.axes({v: f"{v:g}" for v in (0, 0.2, 0.4, 0.6, 0.8)}, {v: f"{v:g}" for v in (0, 0.2, 0.4, 0.6, 0.8, 1, 1.2)},
       sub("Ω", "m"), sub("Ω", "Λ"))
text(58, 18, "(a) What each method measures")
text(p.x(0.02), p.y(1.06), "flat", "start")
text(p.x(0.41), p.y(0.95), "supernovae", "end", BLUE)
text(p.x(0.45), p.y(0.72), "microwave", "start", RED)
text(p.x(0.45), p.y(0.65), "background", "start", RED)
text(p.x(0.05), p.y(0.17), "accelerating", "start")
text(p.x(0.26), p.y(0.05) , "decelerating", "start")

# (label, year, value, error, colour, early universe?)
DATA = [("Planck, microwave background", 2018, 67.4, 0.5, RED, "square"),
        ("Cepheids + supernovae", 2021, 73.04, 1.04, BLUE, "circle"),
        ("red giants + supernovae", 2025, 70.39, 1.94, BLUE, "circle"),
        ("Local Distance Network", 2026, 73.50, 0.81, BLUE, "circle")]
q = Plot((390, 34, 660, 280), (64, 78), (0, 4))
for v in (66, 68, 70, 72, 74, 76):
    out.append(f'<path d="M{q.x(v):.1f} 34V280" stroke="{INK}" stroke-opacity="0.15"/>')
out.append(f'<path d="M390 280H660' + "".join(f"M{q.x(v):.1f} 280v4" for v in (66, 68, 70, 72, 74, 76))
           + f'" fill="none" stroke="{INK}"/>')
for v in (66, 68, 70, 72, 74, 76):
    text(q.x(v), 298, str(v), "middle")
text(525, 317, 'H₀ in km s⁻¹ Mpc⁻¹', "middle")
text(390, 18, f'(b) Values of {it("H₀")} (one-sigma errors)')
for i, (name, year, v, s, color, kind) in enumerate(DATA):
    yy = q.y(3.35 - i)
    out.append(f'<path d="M{q.x(v - s):.1f} {yy:.1f}H{q.x(v + s):.1f}M{q.x(v - s):.1f} {yy - 5:.1f}v10'
               f'M{q.x(v + s):.1f} {yy - 5:.1f}v10" stroke="{color}" stroke-width="2"/>')
    if kind == "square":
        out.append(f'<rect x="{q.x(v) - 5:.1f}" y="{yy - 5:.1f}" width="10" height="10" fill="{color}"/>')
    else:
        out.append(f'<circle cx="{q.x(v):.1f}" cy="{yy:.1f}" r="5" fill="{color}"/>')
    text(394, yy - 14, f"{name} ({year})", "start", color)
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
