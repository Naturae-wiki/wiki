"""Messages of a TLS 1.3 connection over TCP against time, with a one-way delay of 25 ms and no computing time.
Used in cryptography/public-key-cryptography/certificates-and-transport-layer-security."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, BLUE, GREY, INK, OCHRE

delay = 25
msgs = [("TCP: SYN", GREY, "4 4"), ("TCP: SYN, ACK", GREY, "4 4"),
        ("ClientHello: key share", OCHRE, None),
        ("ServerHello: key share", OCHRE, None),
        ("Finished, HTTP request", BLUE, None), ("HTTP response", BLUE, None)]
d = Diagram(760, 520)
X, Y0, S = (190, 520), 70, 2.75
y = lambda t: Y0 + S * t
d.text(X[0], 30, "browser", bold=True, size=15)
d.text(X[1], 30, "server", bold=True, size=15)
for x in X:
    d.line([(x, 48), (x, y(155))])
t = 0
for i, (name, col, dash) in enumerate(msgs):
    a, b = (X[0], X[1]) if i % 2 == 0 else (X[1], X[0])
    d.line([(a, y(t)), (b, y(t + delay))], color=col, lw=2.4 if col == BLUE else 1.6, arrow=True, dash=dash)
    d.text(355, y(t + delay / 2) - 27, name, color=INK if col == GREY else col, size=13, bold=col == BLUE)
    if i % 2 == 0:
        d.text(X[0] - 12, y(t), f"{t} ms", size=13, anchor="end")
    t += delay
d.text(X[0] - 12, y(t), f"{t} ms", size=13, anchor="end")
for k, row in enumerate(("then encrypted:", "Certificate", "CertificateVerify", "Finished")):
    d.text(X[1] + 14, y(75) + 18 * k, row, size=13, anchor="start", color=BLUE, bold=True)
for k, row in enumerate(("checks certificate,", "signature and", "Finished")):
    d.text(X[0] - 12, y(100) + 18 + 17 * k, row, size=12, anchor="end")
d.text(380, 506, "dashed: TCP;  thin: readable by anyone;  thick, bold: encrypted", size=13)
d.save(__file__)
print(t)
