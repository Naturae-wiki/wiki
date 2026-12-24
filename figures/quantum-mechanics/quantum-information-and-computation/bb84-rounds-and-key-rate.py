"""BB84: eight example rounds, and the fraction of secret key against the error rate.

Left: Alice's random bits and bases, the states she sends, Bob's bases and results without an
eavesdropper; rounds with equal bases are kept. Right: 1 - 2h(Q), the ideal secret bits per sifted bit
at error rate Q, where h is the binary entropy; it vanishes at Q = 11.0 %. An eavesdropper who measures
and resends every photon causes Q = 25 %.
Used by content/quantum-mechanics/quantum-information-and-computation/quantum-cryptography-bb84.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/quantum-mechanics/quantum-information-and-computation/bb84-rounds-and-key-rate.py
"""
from math import log2
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H = 660, 300
ALICE = "01101001"
A_BASE = "ZXZXXZZX"
B_BASE = "ZZZXZZXX"
BOB = "00101011"           # equal to Alice's bit where the bases agree, random otherwise
STATE = {"0Z": "0", "1Z": "1", "0X": "+", "1X": "−"}
X0, X1, YT, YB = 420, 640, 34, 246


def h(q):
    return 0 if q in (0, 1) else -q * log2(q) - (1 - q) * log2(1 - q)


def px(q):
    return X0 + q / 0.30 * (X1 - X0)


def py(r):
    return YB - r * (YB - YT)


assert all(a == b for a, b, s, t in zip(ALICE, BOB, A_BASE, B_BASE) if s == t)
keep = [s == t for s, t in zip(A_BASE, B_BASE)]
rows = [("Alice: bit", ALICE), ("Alice: basis", A_BASE),
        ("state sent", [f"|{STATE[a + b]}&gt;" for a, b in zip(ALICE, A_BASE)]),
        ("Bob: basis", B_BASE), ("Bob: result", BOB),
        ("sifted key", [a if k else "·" for a, k in zip(ALICE, keep)])]
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" stroke-linejoin="round">']
CX = [112 + 31 * i for i in range(8)]
for x, k in zip(CX, keep):
    if k:
        out.append(f'<rect x="{x - 14}" y="40" width="28" height="212" rx="4" fill="{GREEN}" fill-opacity="0.18" stroke="{GREEN}"/>')
out.append('<g text-anchor="middle">')
for j, (_, vals) in enumerate(rows):
    y = 62 + 35 * j
    for x, v in zip(CX, vals):
        out.append(f'<text x="{x}" y="{y}"{" font-weight=" + chr(34) + "bold" + chr(34) if j == 5 else ""}>{v}</text>')
out.append('<text x="220" y="18">eight rounds without an eavesdropper</text></g>')
for j, (name, _) in enumerate(rows):
    out.append(f'<text x="6" y="{62 + 35 * j}">{name}</text>')
out.append(f'<path d="M6 215H345" stroke="{INK}" stroke-dasharray="3 3"/>')
out.append('<text x="6" y="276">boxed columns: equal bases, round kept</text>')

out.append(f'<g fill="none" stroke="{INK}"><path d="M{X0} {YT}V{YB}H{X1}"/><path d="'
           + "".join(f"M{px(q / 100):.1f} {YB}v4" for q in range(0, 31, 5))
           + "".join(f"M{X0} {py(r / 4):.1f}h-4" for r in range(5)) + '"/>')
qs = [i / 2000 for i in range(0, 220)]
out.append(f'<polyline points="{" ".join(f"{px(q):.1f},{py(1 - 2 * h(q)):.1f}" for q in qs[::3])} {px(0.11):.1f},{YB}" '
           f'stroke="{BLUE}" stroke-width="2.4"/>')
out.append(f'<path d="M{px(0.25):.1f} {YB}V{YT + 70}" stroke="{RED}" stroke-width="2" stroke-dasharray="6 3"/></g>')
out.append(f'<circle cx="{px(0.11):.1f}" cy="{YB}" r="4.5" fill="{BLUE}"/>')
out.append(f'<text x="{px(0.115):.0f}" y="{YB - 10}" fill="{BLUE}">11.0 %</text>')
out.append(f'<text x="{px(0.05):.0f}" y="{py(0.62):.0f}" fill="{BLUE}">1 − 2h(Q)</text>')
out.append('<g text-anchor="middle">')
out.append(f'<text x="{px(0.23):.0f}" y="{YT + 46}" fill="{RED}">every photon</text>')
out.append(f'<text x="{px(0.23):.0f}" y="{YT + 61}" fill="{RED}">intercepted</text>')
for q in range(0, 31, 10):
    out.append(f'<text x="{px(q / 100):.1f}" y="{YB + 17}">{q}</text>')
out.append(f'<text x="{(X0 + X1) / 2}" y="{YB + 38}">error rate Q (%)</text>')
out.append(f'<text x="{(X0 + X1) / 2}" y="18">secret bits per sifted bit</text></g>')
out.append('<g text-anchor="end">')
for r in range(5):
    out.append(f'<text x="{X0 - 8}" y="{py(r / 4) + 4:.1f}">{r / 4:g}</text>')
out.append("</g></svg>")

if __name__ == "__main__":
    Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
