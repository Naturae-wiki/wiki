"""Plasmons of silver, from the Drude function with a background: dispersion and nanoparticles.

Silver is described by eps = 5 - (9.0 eV)^2 / (E^2 + i G E). Left: photon energy against wave
number along a silver-vacuum surface (losses neglected), with the line of light in vacuum and
that of light grazing the surface inside glass. Right: absorption cross-section, divided by the
geometrical one, of a sphere of radius 10 nm in vacuum and in water, with damping 0.12 eV.
Used by content/optics/optics-of-media/plasmonics.md.

Run: python figures/optics/optics-of-media/surface-and-particle-plasmons.py
"""
from math import pi, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
out = []


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def text(x, y, s, anchor="start", color=INK, size=13, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}" '
               f'font-size="{size}"{extra}>{s}</text>')


class Plot:
    """A rectangular graph: pixel box (left, top, right, bottom) and data ranges."""

    def __init__(self, box, xr, yr):
        self.box, self.xr, self.yr = box, xr, yr

    def x(self, v):
        (l, _, r, _), (a, b) = self.box, self.xr
        return l + (v - a) / (b - a) * (r - l)

    def y(self, v):
        (_, t, _, b), (lo, hi) = self.box, self.yr
        return b - (v - lo) / (hi - lo) * (b - t)

    def axes(self, xt, yt, xlabel, ylabel, fx="{:g}", fy="{:g}", dx=36):
        l, t, r, b = self.box
        ticks = "".join(f"M{self.x(v):.1f} {b}v4" for v in xt)
        ticks += "".join(f"M{l} {self.y(v):.1f}h-4" for v in yt)
        out.append(f'<path d="M{l} {t}V{b}H{r}{ticks}" fill="none" stroke="{INK}"/>')
        for v in xt:
            text(self.x(v), b + 18, fx.format(v).replace("-", "−"), "middle")
        for v in yt:
            text(l - 7, self.y(v) + 4.5, fy.format(v).replace("-", "−"), "end")
        text((l + r) / 2, b + 38, xlabel, "middle")
        ym = (t + b) / 2
        if ylabel:
            text(l - dx, ym, ylabel, "middle", extra=f' transform="rotate(-90 {l - dx} {ym:.1f})"')

    def curve(self, pts, color, dash="", width=2):
        d = " ".join(f"{self.x(a):.1f},{self.y(b):.1f}" for a, b in pts)
        style = f' stroke-dasharray="{dash}"' if dash else ""
        out.append(f'<polyline points="{d}" fill="none" stroke="{color}" '
                   f'stroke-width="{width}"{style}/>')


def key(x, y, s, color, dash=""):
    """Legend entry: a piece of line and its label."""
    style = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="M{x} {y - 4.5}h28" stroke="{color}" stroke-width="2"{style}/>')
    text(x + 34, y, s)


def save(w, h):
    head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" '
            f'height="{h}" font-family="DejaVu Sans, Verdana, sans-serif" stroke-linejoin="round">')
    Path(__file__).with_suffix(".svg").write_text("\n".join([head, *out, "</svg>"]) + "\n",
                                                  encoding="utf-8")

WP, EB = 9.0, 5.0          # eV; background permittivity
HC = 1.23984198            # eV um
N_GLASS = 1.515


def eps(e, g=0.0):
    return EB - WP * WP / (e * e + 1j * g * e)


def k_light(e, n=1.0):
    """Wave number in 1/um."""
    return 2 * pi * n * e / HC


def k_spp(e):
    em = eps(e).real
    return k_light(e) * sqrt(em / (em + 1))


E_FLAT = WP / sqrt(EB + 1)
KMAX = 50
p = Plot((52, 30, 330, 240), (0, KMAX), (0, 4.4))
p.axes((0, 10, 20, 30, 40, 50), (0, 1, 2, 3, 4), "wave number along the surface (1/μm)",
       "photon energy (eV)", dx=30)
p.curve([(0, 0), (k_light(4.4), 4.4)], INK, "6 4", 1.5)
p.curve([(0, 0), (k_light(4.4, N_GLASS), 4.4)], GREEN, "2 3", 1.5)
out.append(f'<path d="M52 {p.y(E_FLAT):.1f}H330" stroke="{INK}" stroke-width="0.8" '
           f'stroke-dasharray="1 3"/>')
es = [0.05 * i for i in range(1, 60)] + [2.95 + 0.01 * i for i in range(73)]
p.curve([(0, 0)] + [(k_spp(e), e) for e in es if k_spp(e) < KMAX], RED, width=2.4)
text(p.x(20), p.y(4.12), "light in vacuum", "end")
text(p.x(35), p.y(4.12), "in glass", color=GREEN)
text(p.x(29), p.y(3.05), "surface plasmon", color=RED)


def absorption(lam, ed, a=0.010, g=0.1216):
    """Absorption cross-section over pi a^2; lam in um."""
    em = eps(HC / lam, g)
    return 4 * (2 * pi * sqrt(ed) / lam) * a * ((em - ed) / (em + 2 * ed)).imag


q = Plot((425, 30, 645, 240), (320, 460), (0, 15))
q.axes((320, 360, 400, 440), (0, 5, 10, 15), "wavelength in vacuum (nm)",
       "absorption / geometrical area", dx=34)
q.curve([(l, absorption(l / 1000, 1.0)) for l in range(320, 461, 2)], BLUE)
q.curve([(l, absorption(l / 1000, 1.77)) for l in range(320, 461, 2)], RED, "6 3")
text(q.x(364), q.y(8.9), "vacuum", "middle", BLUE)
text(q.x(412), q.y(13.2), "water", color=RED)
save(660, 290)
