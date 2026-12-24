---
id: computer-networks/network-foundations/ethernet-and-medium-access
title: Ethernet and medium access
summary: How many stations share one link, with frames and addresses, collision detection and random waiting in classic Ethernet, and the switches that removed collisions from modern networks.
prerequisites: [computer-networks/network-foundations/network-layers]
tags: [networks, link-layer, ethernet]
aliases: [accesso multiplo, CSMA/CD, rete locale Ethernet]
references:
  - title: "Computer Networks: A Systems Approach, Multi-Access Networks"
    author: Larry Peterson and Bruce Davie
    url: https://github.com/SystemsApproach/book/blob/master/direct/ethernet.rst
    license: CC-BY-4.0
    note: Checked the frame format, address types, CSMA/CD, the 512-bit minimum frame, the 51.2 microsecond slot and exponential backoff.
  - title: "Computer Networks: A Systems Approach, Switched Ethernet"
    author: Larry Peterson and Bruce Davie
    url: https://github.com/SystemsApproach/book/blob/master/internetworking/ethernet.rst
    license: CC-BY-4.0
    note: Checked address learning, flooding of unknown destinations, entry timeouts and the spanning tree.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A few people around a table can talk without a chairman. Each waits until nobody is speaking, then begins; if two begin together, both stop, hesitate for a moment and try again. Early Ethernet worked exactly in this spirit. All the computers of a building were attached to one coaxial cable, everything sent by one was heard by all, and no central device decided whose turn it was.

Sharing a channel in this way is called **medium access control**, and it is one of the tasks of the [link layer](network-layers.md). Wired Ethernet has since given up the shared cable for switches, but it has kept its frames and addresses, and the problem of the shared medium is as alive as ever in radio networks.

## Frames and addresses

A **frame** is the unit that Ethernet carries.

| Field | Bytes | Purpose |
|---|---|---|
| Preamble | 8 | lets the receiver synchronise with the signal |
| Destination address | 6 | which station should accept the frame |
| Source address | 6 | which station sent it |
| Type | 2 | which protocol gets the payload, e.g. IPv4 |
| Payload | 46 to 1500 | the data, padded if shorter than 46 bytes |
| CRC | 4 | check value for detecting damaged frames |

Without the preamble, the size ranges from $14 + 46 + 4 = 64$ to $14 + 1500 + 4 = 1518$ bytes.

Addresses have 48 bits and are written as six bytes in hexadecimal, such as `08:00:2b:e4:b1:02`. They are called **MAC addresses**. The manufacturer of a network adaptor assigns one from a block of its own, so that two adaptors should not meet with the same address, although software can usually override it. The address consisting of 48 ones is the **broadcast** address, accepted by every station. An adaptor normally passes to its computer only the frames sent to its own address, to the broadcast address, or to a group it has joined.

A frame that fails the CRC check is dropped silently. Ethernet does not ask for it to be sent again; that is left to higher layers.

## Listening before and during sending

On a shared cable, two signals sent at the same time overlap and neither can be read: a **collision**. Classic Ethernet limits the damage with a rule known as CSMA/CD, carrier sense multiple access with collision detection.

1. If the cable is busy, wait until it is free (and a short gap has passed). If it is free, send.
2. While sending, listen. If the signal on the cable is not one's own, there is a collision: send a short jamming signal so that everyone notices, and stop.
3. After a collision wait for a random time, then go back to step 1.

Listening first does not exclude collisions, because signals take time to travel. Take a cable of $1000\unit{m}$ with A and B at its ends and signals moving at $2\times10^8\unit{m/s}$, so the propagation delay is $\tau = 5\unit{\mu s}$. A starts at time 0. At $4\unit{\mu s}$ B listens, hears nothing because A's signal is still on its way, and starts too. B discovers the collision at $5\unit{\mu s}$, but A only when B's first bit arrives, at $4 + 5 = 9\unit{\mu s}$. At $10\unit{Mb/s}$ A has by then sent 90 bits.

![Position on the cable horizontally and time downwards. The front of the signal from A reaches B at 5 microseconds, after B has begun to send at 4. The front from B reaches A at 9 microseconds, and only then does A learn of the collision.](../../../figures/computer-networks/network-foundations/csma-cd-collision.svg)

## Why frames have a minimum length

In the worst case B starts just before A's signal arrives, and the news comes back to A almost $2\tau$ after its start. If A had already finished, it would not connect the disturbance with its own frame and would believe the frame was delivered. Collision detection therefore requires every frame to last at least as long as a round trip:

$$
\frac{L_\text{min}}{R} \ge 2\tau
$$

The original standard at $10\unit{Mb/s}$ allowed networks up to $2500\unit{m}$ long with up to four repeaters, whose delays also count, and fixed the round trip at no more than $51.2\unit{\mu s}$. This is the time of $51.2\times10^{-6} \times 10^7 = 512$ bits, or 64 bytes, the minimum frame found above. The padding of short payloads exists for this reason.

The condition also shows why the scheme does not grow well. With $L_\text{min} = 512$ bits and $R = 1\unit{Gb/s}$, a frame lasts $0.512\unit{\mu s}$, and even without repeaters the cable could be at most $\tfrac12 \times 0.512\times10^{-6} \times 2\times10^8 \approx 51\unit{m}$ long. Raising the rate a hundred times shrinks the network a hundred times, unless the frames become longer.

## Waiting a random time

After a collision the stations must not all retry at once. Time is counted in slots of $51.2\unit{\mu s}$, and after its $n$-th collision on the same frame a station waits $K$ slots, with $K$ drawn uniformly from $0, 1, \dots, 2^n - 1$. The range stops growing at $n = 10$, and after 16 failed attempts the frame is abandoned. This is **binary exponential backoff**.

Suppose that two stations are in contention, both with the same count $n$, and nobody else wants to send. A slot is as long as a round trip, so the station with the smaller $K$ gets the cable and the other hears it in time. They collide again only if they draw the same number, with probability

$$
2^n \cdot \frac{1}{2^n}\cdot\frac{1}{2^n} = \frac{1}{2^n}
$$

After the first collision the chance of another is $\tfrac12$, then $\tfrac14$, then $\tfrac18$. All three happen with probability $\tfrac12 \cdot \tfrac14 \cdot \tfrac18 = \tfrac{1}{64}$.

The number of collisions acts as a rough measure of how many stations are competing. With few, the waits stay short; with many, the range spreads until somebody gets through. The price is that no upper bound on the delay can be promised, which made plain shared Ethernet a poor choice for controlling machinery.

## From the shared cable to the switch

All stations whose signals can collide form a **collision domain**, and share its capacity. A **hub** repeats every incoming bit on all its other ports, so it keeps everybody in one domain.

A **switch** receives whole frames, stores them and sends each only where it is needed. It finds out where stations are by itself: on receiving a frame it records the *source* address together with the port. Then it looks up the *destination*. If the address is known, the frame goes to that port alone (or nowhere, if it came in through that same port); if it is unknown or broadcast, the frame goes to every port except the one it came from, which is called flooding.

Start with an empty table, and A, B and C on ports 1, 2 and 3.

| Frame | Learned | Sent to |
|---|---|---|
| A → B | A on port 1 | ports 2, 3 (B unknown) |
| B → A | B on port 2 | port 1 |
| C → A | C on port 3 | port 1 |
| A → C | nothing new | port 3 |

Flooding makes the table an optimisation: a missing entry costs some extra traffic but does not lose the frame. Entries expire after a while, so a computer that is moved to another port is found again.

With one computer per port and separate paths for the two directions, there is nobody left to collide with. Each link can carry frames both ways at full rate, CSMA/CD is not used, and the length limit of the previous section disappears; the cable is limited only by the quality of the signal. Contention does not vanish but moves: two frames for the same port now wait in a queue inside the switch, as in any [packet-switched network](packet-switching.md), and are lost if the queue is full.

One danger is new. If switches are connected in a loop, a flooded frame goes round and is copied without end, since an Ethernet frame has no hop counter. Switches therefore run a **spanning tree** protocol, which blocks some links so that the active ones form a tree. If an active link fails, a blocked one can be brought into use.

## Common mistakes

A collision is not an error in the network. In the shared design collisions are the normal way of settling who goes first, and only a high share of them indicates overload.

Backoff does not begin at a long wait. After the first collision a station waits 0 or 1 slots, so half of the time it retries at once.

A switch does not decide by IP address and does not change the frame. That is the work of a router, which joins different networks and builds a new frame on each side. Broadcasts pass through switches but normally stop at routers, which is one reason for dividing large networks into the subnets described in [IP addressing](../internet-protocols/ip-addressing.md).

Finally, detecting collisions works because a station on a cable can hear others while it sends. On a radio channel this fails, and the next page, [wireless networks](wireless-networks.md), shows what replaces it.
