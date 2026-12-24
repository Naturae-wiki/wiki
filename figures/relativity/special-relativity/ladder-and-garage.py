"""The ladder and the garage, drawn to scale in both frames.

A ladder of proper length 5 m runs at 0.8 c through a garage of proper length 4 m with two doors.
Each column shows the three events (front enters, rear enters, front reaches the exit) in the time
order of that frame, computed with the Lorentz transformation. Lengths along the motion are drawn
contracted by gamma = 5/3 when the object moves.
Used by content/relativity/special-relativity/length-contraction.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/relativity/special-relativity/ladder-and-garage.py
"""
from math import hypot, sqrt
from pathlib import Path

W, H = 660, 400
B = 0.8                     # speed of the ladder over c
G = 1 / sqrt(1 - B * B)     # Lorentz factor
LADDER, GARAGE = 5.0, 4.0   # proper lengths, m
U = 26                      # pixels per metre
HG = 56                     # height of the garage, pixels

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"  # as in figures/naturae.py


def text(x, y, s, color=INK, anchor="middle", size=13):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}" font-size="{size}">{s}</text>'


def line(pts, color=INK, w=1.5, dash=""):
    """Open polyline through pixel points."""
    d = f' stroke-dasharray="{dash}"' if dash else ""
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<polyline points="{p}" fill="none" stroke="{color}" stroke-width="{w}"{d}/>'


def area(pts, color, opacity=0.2, stroke="none"):
    """Filled polygon."""
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<polygon points="{p}" fill="{color}" fill-opacity="{opacity}" stroke="{stroke}" stroke-width="1.5"/>'


def dot(x, y, color=INK, r=4.5):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}"/>'


def arrow(x0, y0, x1, y1, color=INK, w=2, dash=""):
    """Arrow from (x0, y0) to (x1, y1) with a filled head at the end."""
    n = hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / n, (y1 - y0) / n
    bx, by = x1 - 9 * ux, y1 - 9 * uy
    head = [(x1, y1), (bx - 4 * uy, by + 4 * ux), (bx + 4 * uy, by - 4 * ux)]
    return line([(x0, y0), (bx, by)], color, w, dash) + area(head, color, 1)


def write(parts):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
           f'font-family="DejaVu Sans, Verdana, sans-serif" fill="{INK}" stroke-linejoin="round">\n')
    Path(__file__).with_suffix(".svg").write_text(svg + "\n".join(parts) + "\n</svg>\n", encoding="utf-8")


# The events as (ct, x) in the garage frame: entrance at x = 0, exit at x = GARAGE.
EVENTS = {
    "front enters": (0.0, 0.0),
    "rear enters": (LADDER / G / B, 0.0),
    "front at exit": (GARAGE / B, GARAGE),
}


def boost(ct, x):
    """Same event in the ladder frame."""
    return G * (ct - B * x), G * (x - B * ct)


def snapshot(cx, y, x_front, len_ladder, x_in, len_garage, ladder_moves):
    """Draw garage and ladder; positions in metres from the pixel column cx, floor at row y."""
    a, b = cx + U * x_in, cx + U * (x_in + len_garage)
    f, r = cx + U * x_front, cx + U * (x_front - len_ladder)
    s = area([(a, y), (a, y - HG), (b, y - HG), (b, y)], BLUE, 0.13)
    s += line([(a, y - HG), (b, y - HG)], BLUE, 2.5) + line([(a, y), (b, y)], BLUE, 2.5)
    s += line([(a, y), (a, y - HG)], BLUE, 1.5, "4 4") + line([(b, y), (b, y - HG)], BLUE, 1.5, "4 4")
    rungs = "".join(f"M{r + (f - r) * k / 10:.1f} {y - 32}v12" for k in range(1, 10))
    s += (f'<rect x="{r:.1f}" y="{y - 32}" width="{f - r:.1f}" height="12" fill="none" '
          f'stroke="{RED}" stroke-width="2.2"/><path d="{rungs}" stroke="{RED}" stroke-width="1.2"/>')
    if ladder_moves:
        s += arrow(f + 4, y - 26, f + 34, y - 26, RED)
    else:
        s += arrow(a - 6, y - HG + 6, a - 36, y - HG + 6, BLUE)
    return s


out = [text(165, 22, "Garage frame: ladder 3 m, garage 4 m"),
       text(495, 22, "Ladder frame: ladder 5 m, garage 2.4 m"),
       line([(330, 12), (330, 372)], INK, 1)]
rows = (120, 230, 340)
for y, (name, (ct, x)) in zip(rows, sorted(EVENTS.items(), key=lambda e: e[1][0])):
    out.append(text(165, y - HG - 14, f"ct = {ct:.2f} m: {name}"))
    out.append(snapshot(125, y, B * ct, LADDER / G, 0, GARAGE, True))
for y, (name, ev) in zip(rows, sorted(EVENTS.items(), key=lambda e: boost(*e[1])[0])):
    ct, x = boost(*ev)
    out.append(text(495, y - HG - 14, f"ct′ = {ct:.2f} m: {name}"))
    # The ladder rests with its front at x' = 0; the entrance is at x' = -B ct'.
    out.append(snapshot(545, y, 0, LADDER, -B * ct, GARAGE / G, False))
out.append(text(330, 390, "Red: ladder. Blue: garage, with doors dashed. Arrows: what moves, and which way."))
write(out)
