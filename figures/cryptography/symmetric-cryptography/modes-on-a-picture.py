"""A black and white picture, cut into blocks of 4 by 4 pixels, encrypted with a toy 16-bit block cipher (Feistel
network with SHA-256 as round function) in ECB and in counter mode.
Used by content/cryptography/symmetric-cryptography/block-cipher-modes-of-operation.md"""
import hashlib
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, GREY

W, H, PX = 64, 64, 3.45


def enc(v):
    left, right = v >> 8, v & 255
    for r in range(8):
        left, right = right, left ^ hashlib.sha256(bytes([r, right]) + b"toy key").digest()[0]
    return left << 8 | right


def dark(x, y):
    """A ring with a bar through it."""
    r2 = (x - 31.5) ** 2 + (y - 31.5) ** 2
    return 17 ** 2 < r2 < 29 ** 2 or (28 <= y < 36 and 8 <= x < 56)


blocks = [sum(dark(bx + i % 4, by + i // 4) << i for i in range(16)) for by in range(0, H, 4) for bx in range(0, W, 4)]
ecb = [enc(b) for b in blocks]
ctr = [b ^ enc(1000 + i) for i, b in enumerate(blocks)]

d = Diagram(740, 290)
for n, (name, data) in enumerate((("Picture", blocks), ("ECB", ecb), ("Counter mode", ctr))):
    x0, y0 = 16 + n * 244, 34
    path = []
    for y in range(H):
        row = [data[y // 4 * (W // 4) + x // 4] >> (y % 4 * 4 + x % 4) & 1 for x in range(W)] + [0]
        start = None
        for x, v in enumerate(row):
            if v and start is None:
                start = x
            if not v and start is not None:
                path.append(f"M{start} {y}h{x - start}v1H{start}z")
                start = None
    d.shapes.append(f'<path shape-rendering="crispEdges" transform="translate({x0} {y0}) scale({PX})" d="{"".join(path)}" fill="{INK}"/>')
    d.box(x0, y0, W * PX, H * PX, stroke=GREY)
    d.text(x0 + W * PX / 2, 16, name, size=15, bold=True)
    d.text(x0 + W * PX / 2, y0 + H * PX + 18, f"{len(set(data))} different blocks out of {len(data)}", size=13)
d.save(__file__)
