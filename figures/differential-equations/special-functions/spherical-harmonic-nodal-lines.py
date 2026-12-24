"""Nodal lines and signs of the real part of Y_3^m on the sphere, for m = 0, 1, 2, 3.

The spheres are seen in orthographic projection from 21 degrees above the equator. Shaded
regions, marked +, are where cos(m phi) P_3^m(cos theta) is positive (up to an overall sign).
Used by content/differential-equations/special-functions/spherical-harmonics.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/differential-equations/special-functions/spherical-harmonic-nodal-lines.py
"""
from math import acos, cos, hypot, pi, radians, sin, sqrt
from pathlib import Path

INK, BLUE = "#2b2724", "#2F5D7C"  # as in figures/naturae.py
POS, NEG = "#a9c3d6", "#ffffff"
W, H = 660, 235
R, CY = 70, 100
TILT = radians(21)
# Colatitudes where P_3^m changes sign, and longitude (degrees) turned towards the viewer.
ZEROS = {0: [acos(sqrt(0.6)), pi / 2, pi - acos(sqrt(0.6))],
         1: [acos(sqrt(0.2)), pi - acos(sqrt(0.2))], 2: [pi / 2], 3: []}
TURN = {0: 0, 1: 60, 2: 20, 3: 10}


def project(theta, phi, turn):
    """Point on the unit sphere -> screen offset and depth (positive when visible)."""
    x, y, z = sin(theta) * sin(phi - turn), sin(theta) * cos(phi - turn), cos(theta)
    return x, z * cos(TILT) - y * sin(TILT), y * cos(TILT) + z * sin(TILT)


def thin(pts, tol=0.35):
    """Drop points closer than tol pixels to the line through their neighbours (Douglas-Peucker)."""
    if len(pts) < 3:
        return pts
    (x0, y0), (x1, y1) = pts[0], pts[-1]
    size = hypot(x1 - x0, y1 - y0)
    dist = [abs((x - x0) * (y1 - y0) - (y - y0) * (x1 - x0)) / size if size > 1e-6
            else hypot(x - x0, y - y0) for x, y in pts]
    k = max(range(len(pts)), key=dist.__getitem__)
    return thin(pts[:k + 1])[:-1] + thin(pts[k:]) if dist[k] > tol else [pts[0], pts[-1]]


def draw(pts):
    return "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in thin(pts))


def region(points, cx, turn):
    """Outline of a region; hidden points are pushed out to the limb of the disc."""
    pix = []
    for t, p in points:
        x, y, depth = project(t, p, turn)
        r = (hypot(x, y) or 1) if depth < 0 else 1
        pix.append((cx + R * x / r, CY - R * y / r))
    return draw(pix + pix[:1]) + "Z"


def line(points, cx, turn):
    """The visible pieces of a nodal line."""
    pieces, now = [], []
    for t, p in points:
        x, y, depth = project(t, p, turn)
        if depth >= 0:
            now.append((cx + R * x, CY - R * y))
        elif now:
            pieces.append(now)
            now = []
    return "".join(draw(q) for q in pieces + [now] if len(q) > 2)


def cap(theta, n=360):
    return [(theta, 2 * pi * i / n) for i in range(n + 1)]


def cell(t0, t1, p0, p1, n=360):
    edge = [(t0 + (t1 - t0) * i / n, p0) for i in range(n + 1)]
    edge += [(t1, p0 + (p1 - p0) * i / n) for i in range(n + 1)]
    edge += [(t1 + (t0 - t1) * i / n, p1) for i in range(n + 1)]
    return edge + [(t0, p1 + (p0 - p1) * i / n) for i in range(n + 1)]


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}" '
       f'stroke-linejoin="round" text-anchor="middle">']
KIND = {0: "3 circles of latitude", 1: "2 circles + 1 meridian",
        2: "1 circle + 2 meridians", 3: "3 meridian circles"}
for m in range(4):
    cx = 86 + 163 * m
    turn = radians(TURN[m])
    shapes, signs = [], []
    if m == 0:
        a, b, c = ZEROS[0]  # signs from the north pole: +, -, +, -
        out.append(f'<circle cx="{cx}" cy="{CY}" r="{R}" fill="{POS}"/>')
        shapes = [(cap(b), -1, False), (cap(a), 1, False), (cap(c), -1, False)]
        signs = [(a / 2, 0, 1), ((a + b) / 2, 0, -1), ((b + c) / 2, 0, 1)]
    else:
        bands = [0.0] + ZEROS[m] + [pi]
        for i in range(len(bands) - 1):
            for j in range(2 * m):
                p0 = (j - 0.5) * pi / m
                s = (-1) ** (i + j)
                t = (bands[i] + bands[i + 1]) / 2
                # Does the cell hold the point of the sphere farthest from the viewer?
                far = (bands[i] < pi / 2 + TILT < bands[i + 1]
                       and (turn + pi - p0) % (2 * pi) < pi / m)
                shapes.append((cell(bands[i], bands[i + 1], p0, p0 + pi / m), s, far))
                signs.append((t, p0 + pi / 2 / m, s))
    for q in shapes:
        if any(project(t, p, turn)[2] > 0 for t, p in q[0]):
            d = region(q[0], cx, turn)
            if q[2]:  # the outline then runs round the wrong side of the limb: take the complement
                d += f"M{cx - R} {CY}a{R} {R} 0 1 0 {2 * R} 0a{R} {R} 0 1 0 {-2 * R} 0Z"
            out.append(f'<path d="{d}" fill="{POS if q[1] > 0 else NEG}" fill-rule="evenodd"/>')
    nodal = [cap(t) for t in ZEROS[m]]
    nodal += [[(pi * i / 180, (j + 0.5) * pi / m) for i in range(181)] for j in range(2 * m)]
    d = "".join(line(q, cx, turn) for q in nodal)
    out.append(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="1.3"/>')
    out.append(f'<circle cx="{cx}" cy="{CY}" r="{R}" fill="none" stroke="{INK}" stroke-width="1.5"/>')
    for t, p, s in signs:
        x, y, depth = project(t, p + (turn if m == 0 else 0), turn)
        if depth > 0.45:
            out.append(f'<text x="{cx + R * x:.0f}" y="{CY - R * y + 5:.0f}">{"+" if s > 0 else "−"}</text>')
    out.append(f'<path d="M{cx} {CY - R * cos(TILT):.0f}V{CY - R - 14}" stroke="{BLUE}" stroke-width="2"/>')
    out.append(f'<text x="{cx}" y="198">m = {m}</text>')
    out.append(f'<text x="{cx}" y="217" font-size="12">{KIND[m]}</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
