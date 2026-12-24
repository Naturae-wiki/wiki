"""The three cardinal planes of the body, each shown cutting a block model of trunk and head.

The block is seen from the front (anterior face towards the viewer, so the subject's right is on
the viewer's left), slightly from the subject's left and from above, in an oblique projection.
In each panel the block is cut along one plane and the two parts are pulled apart, so the cut
surface, the section, shows (hatched). Planes are told apart by name and hatching direction,
not by colour alone. The arrow in each panel is the axis perpendicular to the plane.
Used by content/anatomy/body-organization/body-planes-and-sections.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/anatomy/body-organization/body-planes.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H = 690, 380
TRUNK = (0, 0, 0, 100, 60, 160)            # x0, y0, z0, dx (left-right), dy (depth), dz (height)
HEAD = (30, 15, 160, 40, 30, 45)
DEPTH = (0.55, -0.4)                        # screen offset per unit of depth (towards posterior)
GAP = 16                                    # how far each half is pulled away from the plane
# axis cut, position of the plane, colour, hatch path, names of the low and high side
PANELS = [("x", 50, RED, "M0,8 L8,0", "Sagittal (median) plane", "right", "left"),
          ("y", 30, BLUE, "M0,4 L8,4", "Coronal (frontal) plane", "anterior", "posterior"),
          ("z", 95, GREEN, "M4,0 L4,8", "Transverse (axial) plane", "inferior", "superior")]
AXIS_NAME = {"x": "left–right axis", "y": "anteroposterior axis", "z": "longitudinal axis"}
K = {"x": 0, "y": 1, "z": 2}


def proj(ox, oy, x, y, z):
    return round(ox + x + DEPTH[0] * y), round(oy - z + DEPTH[1] * y)


def poly(pts, fill, stroke=INK, width=1.3):
    d = " ".join(f"{x},{y}" for x, y in pts)
    return (f'<polygon points="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{width}" '
            f'stroke-linejoin="round"/>')


def clip(b, axis, v, side):
    """Part of box b on one side ('lo' or 'hi') of the plane axis = v, or None."""
    o, s = list(b[:3]), list(b[3:])
    k = K[axis]
    lo, hi = o[k], o[k] + s[k]
    lo, hi = (lo, min(hi, v)) if side == "lo" else (max(lo, v), hi)
    if hi <= lo:
        return None
    o[k], s[k] = lo, hi - lo
    return (*o, *s)


def draw_box(ox, oy, b, cut_face, pat):
    """Visible faces (+x side, top, front) of box b; the face lying on the plane is hatched."""
    x0, y0, z0, dx, dy, dz = b
    p = lambda x, y, z: proj(ox, oy, x, y, z)
    faces = {
        "side": [p(x0 + dx, y0, z0), p(x0 + dx, y0 + dy, z0), p(x0 + dx, y0 + dy, z0 + dz), p(x0 + dx, y0, z0 + dz)],
        "top": [p(x0, y0, z0 + dz), p(x0 + dx, y0, z0 + dz), p(x0 + dx, y0 + dy, z0 + dz), p(x0, y0 + dy, z0 + dz)],
        "front": [p(x0, y0, z0), p(x0 + dx, y0, z0), p(x0 + dx, y0, z0 + dz), p(x0, y0, z0 + dz)],
    }
    shade = {"side": "#e6dccf", "top": "#f0e9e0", "front": "#f8f4ef"}
    return "".join(poly(pts, pat if f == cut_face else shade[f]) for f, pts in faces.items())


def text(x, y, s, size=12, anchor="middle", weight="normal", color=INK):
    return (f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" '
            f'font-weight="{weight}" fill="{color}">{s}</text>')


parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
         f'font-family="Helvetica, Arial, sans-serif"><defs>']
for axis, _, colour, path, *_ in PANELS:
    parts.append(f'<pattern id="pat-{axis}" width="8" height="8" patternUnits="userSpaceOnUse">'
                 f'<rect width="8" height="8" fill="{colour}" fill-opacity="0.22"/>'
                 f'<path d="{path}" stroke="{colour}" stroke-width="1.2"/></pattern>')
    parts.append(f'<marker id="ah-{axis}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" '
                 f'markerHeight="6" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" '
                 f'fill="{colour}"/></marker>')
parts.append("</defs>")

for i, (axis, v, colour, _, title, lo_name, hi_name) in enumerate(PANELS):
    ox, oy = 52 + 230 * i, 310
    parts.append(text(ox + 75, 24, title, 13, weight="bold", color=colour))
    k = K[axis]
    # painter's order: posterior before anterior (y high first), left-of-viewer before right,
    # inferior before superior
    order = {"x": ["lo", "hi"], "y": ["hi", "lo"], "z": ["lo", "hi"]}[axis]
    for side in order:
        shift = [0, 0, 0]
        shift[k] = -GAP if side == "lo" else GAP
        if axis == "y":
            shift[k] *= 2                      # depth is foreshortened: pull further apart
        # the hatched cut face of each half, if the viewer can see it
        cut = {("x", "lo"): "side", ("z", "lo"): "top", ("y", "hi"): "front"}.get((axis, side))
        for b in (TRUNK, HEAD):
            c = clip(b, axis, v, side)
            if c is None:
                continue
            c = (c[0] + shift[0], c[1] + shift[1], c[2] + shift[2], *c[3:])
            on_plane = c[k] + (c[k + 3] if side == "lo" else 0) == v + shift[k]
            parts.append(draw_box(ox, oy, c, cut if on_plane else None, f"url(#pat-{axis})"))
    # the axis perpendicular to the plane, with the names of the two parts
    if axis == "x":
        a, b = proj(ox, oy, -30, 0, -22), proj(ox, oy, 140, 0, -22)
        la, lb = (a[0] + 4, a[1] + 18), (b[0] - 4, b[1] + 18)
    elif axis == "y":
        a, b = proj(ox, oy, 128, -60, 20), proj(ox, oy, 128, 120, 20)
        la, lb = (a[0] - 2, a[1] + 18), (b[0] + 4, b[1] - 8)
    else:
        a, b = proj(ox, oy, 148, 0, 0), proj(ox, oy, 148, 0, 200)
        la, lb = (a[0] - 6, a[1] + 34), (b[0] - 6, b[1] - 8)
    parts.append(f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" stroke="{colour}" '
                 f'stroke-width="1.6" marker-start="url(#ah-{axis})" marker-end="url(#ah-{axis})"/>')
    parts.append(text(*la, lo_name, 12, weight="bold"))
    parts.append(text(*lb, hi_name, 12, weight="bold"))
    parts.append(text(ox + 75, H - 12, "perpendicular: " + AXIS_NAME[axis], 11))

parts.append("</svg>")
out = Path(__file__).with_suffix(".svg")
out.write_text("".join(parts) + "\n")
print(out, out.stat().st_size, "bytes")
