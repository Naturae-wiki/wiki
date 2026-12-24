---
id: computer-networks/internet-protocols/transmission-control-protocol
title: Transmission Control Protocol
summary: The reliable, ordered byte stream of the Internet, with its handshake, flow control and connectionless alternative UDP.
prerequisites: [computer-networks/internet-protocols/reliable-data-transfer, computer-networks/internet-protocols/ip-addressing]
tags: [networks, protocols, transport-layer]
aliases: [protocollo TCP, protocollo di trasporto, TCP]
references:
  - title: "Computer Networks: A Systems Approach, section 5.2, Reliable Byte Stream (TCP)"
    author: Larry Peterson and Bruce Davie
    url: https://github.com/SystemsApproach/book/blob/master/e2e/tcp.rst
    license: CC-BY-4.0
    note: Checked the header fields, three-way handshake, advertised window, zero window probes, connection closing and timeout estimation.
  - title: "Transmission Control Protocol"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Transmission_Control_Protocol
    license: CC-BY-SA-4.0
    note: Checked the timeout as mean plus four deviations, its doubling, timestamps and the 1 GB window limit.
  - title: "Computer Networks: A Systems Approach, section 5.1, Simple Demultiplexor (UDP)"
    author: Larry Peterson and Bruce Davie
    url: https://github.com/SystemsApproach/book/blob/master/e2e/udp.rst
    license: CC-BY-4.0
    note: Checked ports, the UDP checksum and the absence of flow control and retransmission.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

IP carries a packet to a machine, may lose it on the way, and promises nothing about order. A program that wants to send a file would like something closer to a pipe: put bytes in at one end, read the same bytes in the same order at the other. The Transmission Control Protocol (TCP) builds that pipe out of unreliable packets. The two end machines do all the work; the routers between them need not know that a connection exists.

TCP is the [sliding window](reliable-data-transfer.md) made fit for the Internet, where the other end may be a metre or a continent away, may be slow to read, and may receive packets left over from an old conversation. Each of those difficulties explains one part of the protocol.

## Ports, and the simple alternative

An [IP address](ip-addressing.md) names a network interface of a machine, but many programs run on it. Transport protocols add a **port**, a 16-bit number, at each end. A TCP connection is identified by four values together: source address, source port, destination address, destination port. A web server can therefore hold thousands of conversations on its single port 80, since each has a different client address or client port.

The **User Datagram Protocol** (UDP) adds little more than ports. Its header has 8 bytes: two ports, a length and a checksum. Each message travels alone. There is no connection, no retransmission, no ordering and no signal to slow down. That suits a short question and answer, as in most name look-ups, where a handshake would cost more than the exchange, and live audio, where a late packet is useless. A protocol that wants its own kind of reliability can also build it on top of UDP, as QUIC does. The rest of this page is about TCP.

## A stream of numbered bytes

TCP numbers **bytes**, not packets. The unit it sends is a *segment*, and its header carries, among other fields:

- the **sequence number** of the first data byte in the segment;
- the **acknowledgement number**, the next byte the sender of this segment expects from the other side. It is cumulative: 1401 means "everything before 1401 has arrived";
- the **window**, the number of further bytes the sender of this segment can accept;
- flags such as SYN (start), ACK (acknowledgement number valid), FIN (no more data) and RST (abort).

Data flows in both directions at once, with a separate numbering for each, so a segment with data can also confirm data coming the other way.

The stream has no message boundaries. If a program writes 400 bytes and then 200, the other side may read 600 at once, or 100 six times. An application protocol must mark where its messages end.

## The three-way handshake

Before data flows, the two sides agree on a starting number for each direction. The client sends SYN with its initial number $x$. The server answers with SYN and ACK, giving its own number $y$ and acknowledging $x+1$, because a SYN counts as one unit of the sequence. The client acknowledges $y+1$.

Why not start both at zero and skip this? Consider a connection that closes and is reopened between the same ports. A delayed segment from the first one could arrive during the second, carry an acceptable number, and be inserted in the wrong stream. Initial numbers that are hard to guess and differ from one connection to the next make this unlikely, and also make it harder for an outsider to forge segments.

Why three messages and not two? Each side must learn that its own number has reached the other. With two, the server would never learn whether $y$ arrived. Worse, an old duplicate SYN could turn up and the server would open a connection that nobody asked for. With three, the client sees an acknowledgement for a number it is not using and answers with RST.

The cost is one round trip before the client can send ordinary data.

## Flow control

The receiver stores arriving bytes in a buffer until the program reads them. If the program is slow, the buffer fills. TCP avoids overflowing it by advertising the free space in every segment:

$$
\text{window} = \text{buffer size} - \text{bytes received in order but not yet read}.
$$

The sender keeps the number of unacknowledged bytes at or below this value. When the window reaches zero the sender stops. The receiver announces new space with another ACK, but that ACK could be lost, and then both sides would wait for ever. So a sender facing a zero window periodically sends a small probe, and the reply carries the current window.

## A complete connection

The figure follows one connection with a receive buffer of 600 bytes and initial numbers 1000 and 5000, kept small to make the arithmetic visible.

![A complete TCP connection with time running downwards. The SYN and FIN flags each use one sequence number, every ACK names the next byte expected, and the window shrinks to zero until the server program reads its data.](../../../figures/computer-networks/internet-protocols/tcp-connection.svg)

The SYN uses number 1000, so the first data byte is 1001. The 400 bytes that follow occupy 1001 to 1400, and the server answers with ack 1401 and window $600 - 400 = 200$. The client sends exactly 200 more, 1401 to 1600; the reply is ack 1601, window 0. All data has been confirmed, yet the client may not send: confirmation and permission are different things. When the program reads its 600 bytes, the window reopens.

Closing uses FIN, which also takes one number, so the FIN numbered 1601 is confirmed with 1602. Each direction closes separately, and one side may continue sending after the other has finished. As a check, $1602 - 1001 = 601$, the 600 data bytes plus the FIN.

The side that closes first waits for a while (the TIME_WAIT state) before forgetting the connection. Its last ACK may be lost, in which case the other side repeats its FIN and needs an answer, and old segments need time to die out.

## How long to wait for an acknowledgement

A fixed timer cannot suit both a round trip of $1\unit{ms}$ and one of $200\unit{ms}$. TCP measures the round-trip time and keeps two running averages: the smoothed value $S$ and the typical deviation $D$. For each new sample $M$,

$$
D \leftarrow (1-\beta) D + \beta\,|M - S|, \qquad S \leftarrow (1-\alpha) S + \alpha M, \qquad \text{timeout} = S + 4D,
$$

with $\alpha = 1/8$ and $\beta = 1/4$ as the usual constants, recommended in RFC 6298. Suppose $S = 100\unit{ms}$ and $D = 10\unit{ms}$, a timeout of $140\unit{ms}$, and a sample of $140\unit{ms}$ arrives. Then $D = 7.5 + 10 = 17.5\unit{ms}$, $S = 87.5 + 17.5 = 105\unit{ms}$, and the timeout becomes $175\unit{ms}$. One erratic sample moved the mean by 5 and the timeout by 35: variation counts more than the average. In the limit of perfectly regular samples $D$ tends to zero, so implementations also impose a minimum.

Samples are not taken from retransmitted segments, since the ACK might belong to either copy (unless the timestamp option tells them apart), and the timeout doubles after each expiry.

## Limits and common mistakes

The window field has 16 bits, so without an extension at most $65\,535$ bytes can be in flight. On a path with a $100\unit{ms}$ round trip that caps the rate at $65\,535 \times 8 / 0.1 \approx 5.2\unit{Mbit/s}$, whatever the link. A window-scaling option, agreed in the SYN segments, multiplies the window by a power of two up to $2^{14}$ and so raises the limit to about $1\unit{GB}$.

- **"TCP delivered it, so the program processed it."** An ACK says that the bytes reached the other machine's TCP. The program may crash before reading them. If that matters, the application needs its own confirmation.
- **"TCP is secure."** Its checksum catches accidents, not attackers, and nothing is encrypted.
- **"UDP is faster."** It avoids the handshake and the waiting, but the links are the same. A bulk transfer over UDP must still handle loss and must not flood the path.
- **"One write is one segment."** The stream may be cut and joined anywhere.

Flow control protects the receiver. It does nothing for the routers in between, and that is the subject of [congestion control](congestion-control.md). The Hypertext Transfer Protocol, in its versions 1.1 and 2, runs on the byte stream described here.
