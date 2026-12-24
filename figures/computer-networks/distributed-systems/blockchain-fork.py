"""A five-block chain with a fork at block 3; hashes come from a toy proof of work (three hex zeros).
Used by computer-networks/distributed-systems/blockchains."""
import sys
from hashlib import sha256
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREY, PALE


def mine(previous, content, zeros=3):
    nonce = 0
    while True:
        h = sha256(f"{previous}|{content}|{nonce}".encode()).hexdigest()
        if h.startswith("0" * zeros):
            return nonce, h
        nonce += 1


d = Diagram(800, 340)
W, H = 128, 92


def block(x, y, name, prev, content, kept=True):
    nonce, h = mine(prev, content)
    d.box(x, y, W, H, fill=PALE["blue"] if kept else "#ffffff", dash=None if kept else "6 4")
    for i, t in enumerate((f"hash {h[:7]}", f"prev {prev[:7]}", f"nonce {nonce}")):
        d.text(x + 8, y + 20 + 26 * i, t, size=13, mono=True, anchor="start")
    d.text(x + W / 2, y - 14 if kept else y + H + 16, name, size=14, bold=True)
    return h


X = [14 + 161 * i for i in range(5)]
h, prev = [], "0" * 64
for i, c in enumerate(["Ada pays Bruno 5", "Bruno pays Carla 2", "Carla pays Ada 1", "Ada pays Dario 1", "Dario pays Bruno 1"]):
    prev = block(X[i], 50, f"block {i + 1}" + ("a" if i == 2 else ""), prev, c)
    h.append(prev)
    if i:
        d.line([(X[i], 96), (X[i - 1] + W + 2, 96)], arrow=True)
block(X[2], 200, "block 3b, abandoned", h[1], "Carla pays Dario 1", kept=False)
d.line([(X[2], 246), (X[1] + W / 2, 246), (X[1] + W / 2, 144)], arrow=True)
d.text(X[3] + 145, 246, "each arrow points to the predecessor", size=13, color=GREY)
d.save(__file__)
