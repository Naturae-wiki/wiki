"""A whole TCP connection as a time-sequence diagram, with sequence numbers, ACK numbers and the
advertised window computed from the segment lengths and a 600-byte receive buffer.
Used by computer-networks/internet-protocols/transmission-control-protocol."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

d = Diagram(760, 610)
XC, XS, BUF = 190, 570, 600
d.text(XC, 18, "client (port 50000)", size=14, bold=True)
d.text(XS, 18, "server (port 80)", size=14, bold=True)
d.line([(XC, 34), (XC, 600)]); d.line([(XS, 34), (XS, 600)])

seq = {"c": 1000, "s": 5000}   # next number each side will use
buffered = 0
y = 50
STEP, SLOPE = 48, 18


def segment(side, flags, n=0, win=None):
    """Draws one segment from side; SYN and FIN take one number, n data bytes take n."""
    global y
    other = "s" if side == "c" else "c"
    label = f"{flags}  seq={seq[side]}"
    if "ACK" in flags:
        label += f"   ack={seq[other]}"
    if n:
        label += f"   ({n} bytes)"
    if win is not None:
        label += f"   win={win}"
    seq[side] += n + ("SYN" in flags) + ("FIN" in flags)
    a, b = (XC, XS) if side == "c" else (XS, XC)
    d.line([(a, y), (b, y + SLOPE)], arrow=True, lw=1.8, color=BLUE if side == "c" else GREEN)
    d.text(380, y + SLOPE / 2 - 17, label, size=13)
    print(side, label)
    y += STEP


def note(side, s, dy=0):
    x, an = (XC - 10, "end") if side == "c" else (XS + 10, "start")
    for i, row in enumerate(s.split("\n")):
        d.text(x, y + dy + 16 * i, row, size=12, anchor=an, color=INK)


note("c", "opens"); note("s", "listening")
segment("c", "SYN")
segment("s", "SYN+ACK", win=BUF - buffered)
note("c", "established", -14)
segment("c", "ACK")
note("s", "established", -14)
for n in (400, 200):
    segment("c", "ACK", n)
    buffered += n
    note("s", f"buffer: {buffered}/{BUF}", -20)
    segment("s", "ACK", win=BUF - buffered)
note("c", "must stop: win=0", -14)
buffered = 0
note("s", "program reads 600", 0)
segment("s", "ACK", win=BUF - buffered)
note("c", "may send again", -14)
segment("c", "FIN+ACK")
note("s", "end of stream", -14)
segment("s", "FIN+ACK")
segment("c", "ACK")
note("c", "waits, then\nforgets", -40); note("s", "closed", -14)
d.save(__file__)
