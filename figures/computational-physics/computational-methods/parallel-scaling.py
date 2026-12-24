"""Speedup and communication in parallel computing.

Left: speedup against the number of processors P on logarithmic axes. Amdahl's law
S = 1 / (f + (1 - f) / P) for serial fractions f = 0.01, 0.05 and 0.2 (fixed problem size,
strong scaling), Gustafson's scaled speedup f + (1 - f) P for f = 0.05 (problem grown with P,
weak scaling) and the ideal line S = P. Right: for a 1024^3 grid split into P cubic subdomains,
the ratio of halo (ghost) cells to interior cells, 6/n for a subdomain of edge n, under strong
scaling (fixed grid) and weak scaling (fixed n = 128 per processor).
Used by content/computational-physics/computational-methods/high-performance-computing.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/computational-physics/computational-methods/parallel-scaling.py
"""
from math import log10
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 300
Y0, Y1 = 250, 30
P_MAX = 4096
PS = [2**k for k in range(13)]
GRID = 1024
N_WEAK = 128


def amdahl(f, p):
    return 1 / (f + (1 - f) / p)


def gustafson(f, p):
    return f + (1 - f) * p


def lx(p):
    return 60 + log10(p) / log10(P_MAX) * 250


def ly(s):
    return Y0 - log10(s) / log10(P_MAX) * (Y0 - Y1)


def rx(p):
    return 410 + log10(p) / log10(P_MAX) * 250


R_MAX = 0.10


def ry(r):
    return Y0 - r / R_MAX * (Y0 - Y1)


def text(x, y, s, anchor="middle", size=12, color=INK):
    return f'<text x="{x:.0f}" y="{y:.0f}" font-size="{size}" text-anchor="{anchor}" fill="{color}">{s}</text>'


def line(points, color, dash="", width=2):
    pts = " ".join(f"{x:.0f},{y:.0f}" for x, y in points)
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="{width}"{d}/>'


def main():
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
           'font-family="Helvetica, Arial, sans-serif">']
    # left panel
    out.append(f'<path d="M60 {Y1} V{Y0} H310" fill="none" stroke="{INK}"/>')
    for v in (1, 8, 64, 512, 4096):
        out.append(f'<path d="M56 {ly(v):.0f} H60" stroke="{INK}"/>')
        out.append(text(52, ly(v) + 4, str(v), "end", 11))
        out.append(f'<path d="M{lx(v):.0f} {Y0} V{Y0 + 4}" stroke="{INK}"/>')
        out.append(text(lx(v), Y0 + 17, str(v), size=11))
    out.append(text(185, Y0 + 38, "number of processors P"))
    out.append(text(185, 18, "speedup S"))
    out.append(line([(lx(p), ly(p)) for p in PS], INK, "2 3", 1.5))
    out.append(text(70, 44, "ideal S = P (dotted)", "start", 11))
    out.append(line([(lx(p), ly(gustafson(0.05, p))) for p in PS], GREEN, "8 3 2 3"))
    out.append(text(70, 62, "Gustafson, f = 0.05 (dash-dot),", "start", 11, GREEN))
    out.append(text(70, 77, "almost on the ideal line", "start", 11, GREEN))
    styles = [(0.01, BLUE, ""), (0.05, RED, "7 4"), (0.2, OCHRE, "2 4")]
    for f, color, dash in styles:
        out.append(line([(lx(p), ly(amdahl(f, p))) for p in PS], color, dash))
        s_end = amdahl(f, P_MAX)
        out.append(text(lx(P_MAX) + 4, ly(s_end) + 4, f"f = {f}", "start", 11, color))
    out.append(text(lx(4096) + 4, ly(amdahl(0.2, 4096)) + 20, "(Amdahl)", "start", 11))

    # right panel
    out.append(f'<path d="M410 {Y1} V{Y0} H660" fill="none" stroke="{INK}"/>')
    for r in (0.0, 0.02, 0.04, 0.06, 0.08, 0.10):
        out.append(f'<path d="M406 {ry(r):.0f} H410" stroke="{INK}"/>')
        out.append(text(402, ry(r) + 4, f"{round(r * 100)} %", "end", 11))
    for v in (1, 8, 64, 512, 4096):
        out.append(f'<path d="M{rx(v):.0f} {Y0} V{Y0 + 4}" stroke="{INK}"/>')
        out.append(text(rx(v), Y0 + 17, str(v), size=11))
    out.append(text(535, Y0 + 38, "number of processors P"))
    out.append(text(535, 18, "halo cells / interior cells"))
    cubes = [8**k for k in range(5)]
    strong = [(rx(p), ry(6 / (GRID / round(p ** (1 / 3))))) for p in cubes]
    out.append(line(strong, BLUE))
    for x, y in strong:
        out.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="4" fill="{BLUE}"/>')
    weak = [(rx(p), ry(6 / N_WEAK)) for p in cubes]
    out.append(line(weak, RED, "7 4"))
    for x, y in weak:
        out.append(f'<rect x="{x - 4:.0f}" y="{y - 4:.0f}" width="8" height="8" fill="{RED}"/>')
    out.append(text(470, 108, "strong: 1024³ grid shared", "start", 11, BLUE))
    out.append(text(418, 172, "weak: 128³ cells per processor", "start", 11, RED))
    out.append("</svg>")
    Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
