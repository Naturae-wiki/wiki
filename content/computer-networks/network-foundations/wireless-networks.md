---
id: computer-networks/network-foundations/wireless-networks
title: Wireless networks
summary: Why a radio channel cannot be shared like a cable, the hidden and exposed station problems, and how Wi-Fi avoids collisions with random waiting, acknowledgements and reservations.
prerequisites: [computer-networks/network-foundations/ethernet-and-medium-access]
tags: [networks, wireless, link-layer]
aliases: [reti senza fili, CSMA/CA, terminale nascosto]
references:
  - title: "Computer Networks: A Systems Approach, Wireless Networks"
    author: Larry Peterson and Bruce Davie
    url: https://github.com/SystemsApproach/book/blob/master/direct/wireless.rst
    license: CC-BY-4.0
    note: Checked hidden and exposed nodes, CSMA/CA with ACK and RTS/CTS, access points, the four addresses and the choice of bit rate.
  - title: "DCF Interframe Space"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/DCF_Interframe_Space
    license: CC-BY-SA-4.0
    note: Checked DIFS = SIFS + 2 slots and the 802.11a values of 9 and 34 microseconds.
  - title: "IEEE 802.11a-1999"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/IEEE_802.11a-1999
    license: CC-BY-SA-4.0
    note: Checked the 4 microsecond symbol and the modulation and coding behind the 54 and 24 Mb/s rates.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

On an Ethernet cable every station hears every other, equally well for practical purposes, and can listen while it speaks. Radio takes away both comforts. A signal fades as it spreads, so whether two stations hear each other depends on where they are, and a transmitter is deaf to others while it is sending. The [medium access rules of Ethernet](ethernet-and-medium-access.md) rest on what the *sender* hears, whereas in a radio network what counts is what arrives at the *receiver*. The two can differ, and most of the design of Wi-Fi follows from that difference.

## What radio changes

In open space the power received falls as the square of the distance: at twice the distance, a quarter of the power. Walls, furniture and reflections make the loss indoors larger and less regular. A receiver can decode a frame if its power exceeds that of noise and other transmissions by a sufficient factor, and this factor is larger for faster ways of encoding bits. Wi-Fi equipment therefore changes its data rate with conditions, fast near the access point and slow at the edge.

The usual arrangement has an **access point**, a station connected to the wired network, with which the other stations associate and through which their frames pass. Neighbouring access points use different frequency channels when possible. Stations on the same channel within reach of one another have to take turns.

**Why collisions cannot be detected.** A Wi-Fi transmitter may emit $100\unit{mW}$, while a usable signal arriving from another station may have a power of $10^{-7}\unit{mW}$. The station's own signal is a factor $100/10^{-7} = 10^9$ stronger at its antenna, and it drowns the other. The station would have to detect a disturbance of one part in a billion. And even perfect detection would tell it about collisions at its own position and not at the receiver's.

## Hidden and exposed stations

Let A and C both be within range of B, but not of each other.

A is sending to B. C listens, hears nothing, concludes that the channel is free, and sends to B as well. Both frames are lost at B, and neither sender notices. A and C are **hidden** from each other. Carrier sensing has said "free" when it was not.

The opposite error also occurs. Let four stations A, B, C and D stand in a line, each reaching only its direct neighbours. B is sending to A, and C has a frame for D. C hears B and stays silent, but it need not: C's signal does not reach A, and B's does not reach D. C is an **exposed** station, and carrier sensing has said "busy" where sending the frame would have done no harm. (An immediate reply from D, however, could be drowned at C by B's signal, one reason why this waste is hard to avoid.)

![Left: A and C are hidden from each other, since each circle of range contains B but not the other sender, and their frames collide at B. Right: C hears B sending to A and stays silent, although its own frame to D would disturb nobody.](../../../figures/computer-networks/network-foundations/hidden-exposed-stations.svg)

The hidden case destroys frames; the exposed case wastes capacity. Wi-Fi attacks mainly the first.

## Collision avoidance

The method of the 802.11 standards is CSMA/CA, where CA stands for collision **avoidance**. A collision cannot be cut short, because it goes unnoticed until the whole frame has been sent. So it is worth spending some time beforehand to make it unlikely.

1. Wait until the channel has been idle for a fixed time called DIFS.
2. Draw a random number $K$ from $0$ to $CW - 1$, and count down one for each idle slot. If somebody else starts to send, freeze the counter and resume after the channel has again been idle for a DIFS.
3. At zero, send the entire frame.
4. The receiver, if the frame passes its CRC check, replies with an **acknowledgement** (ACK) after a shorter time, SIFS.
5. If no ACK arrives, assume the frame was lost, double $CW$ up to a maximum, and try again; after a limited number of attempts give up.

Four details matter. The backoff comes *before* the first attempt whenever the channel was found busy, since the end of a transmission is just the moment at which several stations are waiting to begin. In Ethernet it comes only after a collision. (A station that finds the channel idle for a whole DIFS on arrival may send at once.) Second, freezing the counter gives those who have waited an advantage in the next round. Third, SIFS is shorter than DIFS, so the ACK goes out before anybody else can regard the channel as free. Fourth, the ACK is indispensable: it is the sender's only evidence of success.

![Two stations with counters 3 and 7. A reaches zero first and sends; B freezes at 4, waits for the acknowledgement and another DIFS, then resumes from 4 and wins the next round against the new counter 9 of A. Widths are not to scale.](../../../figures/computer-networks/network-foundations/csma-ca-backoff.svg)

Two stations that hear each other still collide if their counters reach zero in the same slot. With $CW = 16$ and both drawing at the same time, this happens with probability $16 \times \tfrac{1}{16}\times\tfrac{1}{16} = \tfrac{1}{16}$.

## The cost of a frame

Take 802.11a as an example, with a slot of $9\unit{\mu s}$, SIFS $16\unit{\mu s}$, DIFS $16 + 2\times 9 = 34\unit{\mu s}$ and an initial $CW$ of 16, so that the average backoff is $7.5$ slots. A frame with 1500 bytes of payload at $54\unit{Mb/s}$ lasts $248\unit{\mu s}$ including its headers and preamble, and an ACK $28\unit{\mu s}$ at $24\unit{Mb/s}$. (Bits travel in symbols of $4\unit{\mu s}$ after a preamble of $20\unit{\mu s}$. At $54\unit{Mb/s}$ a symbol holds 216 bits, and the $1536$ bytes with link headers, plus 22 bits of framing, fill 57 of them: $20 + 57 \times 4 = 248$.) One station alone, always having something to send and never losing a frame, needs on average

$$
34 + 7.5 \times 9 + 248 + 16 + 28 = 393.5\unit{\mu s}
$$

for $12\,000$ useful bits, that is, $30.5\unit{Mb/s}$. Little more than half of the advertised rate remains, with no collisions, noise or competitors. In the limit of an infinite data rate the waits, the preambles and the acknowledgement would still be there, so shortening the frame alone cannot help beyond a point. Newer versions of the standard therefore join many packets into one long transmission and acknowledge them together.

## Reserving the channel

The countdown protects against stations that can be heard. Against hidden ones an optional exchange helps. The sender first transmits a short **RTS** (request to send) containing the time it needs. The receiver answers with a **CTS** (clear to send) that repeats the time remaining. Every station that hears either frame stays silent for the period stated.

In the hidden case C does not hear A's RTS, but it does hear B's CTS, and waits. The information comes from the receiver, which is where a collision would do its damage. An RTS can still collide with something, but it is short, so little is lost.

How much this helps can be seen from the exposure time. A frame of $248\unit{\mu s}$ from A is destroyed by an equal frame from a hidden C that starts at any moment from $248\unit{\mu s}$ before A's start to $248\unit{\mu s}$ after it, a window of $496\unit{\mu s}$. With RTS frames of $28\unit{\mu s}$ from both, the window is $56\unit{\mu s}$.

The exchange is not free. An RTS and a CTS of $28\unit{\mu s}$ each, with two more SIFS, add $88\unit{\mu s}$, and the throughput in the example falls to $12\,000/481.5 = 24.9\unit{Mb/s}$. This is why it is normally reserved for long frames or for places where hidden stations are a real trouble.

## Common mistakes

CSMA/CA does not prevent all collisions, in spite of the word avoidance. Equal counters, hidden stations and a CTS lost to noise all still cause them.

A missing ACK does not prove a collision. The frame may have been damaged by noise, or it may have arrived and the ACK was lost. In that case the sender transmits it again, so receivers need a sequence number to recognise the duplicate.

A stronger transmitter does not always improve a network. It extends its own range but also silences more neighbours, and a weak phone still cannot answer a powerful access point that it hears clearly.

Finally, the rate shown by a device is that of the encoding on the channel, and it is shared by everybody on that channel. A slow station affects the others too, because sending the same bits occupies the channel for longer.

Because the link layer hides all this, [IP](../internet-protocols/ip-addressing.md) runs unchanged over Wi-Fi. What the higher layers notice are delays that vary and occasional losses unrelated to congestion, a point that returns in the pages on reliable transfer and congestion control. Anyone in range can also receive the frames, so confidentiality has to come from encryption.
