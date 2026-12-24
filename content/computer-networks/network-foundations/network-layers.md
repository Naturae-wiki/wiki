---
id: computer-networks/network-foundations/network-layers
title: Network layers and encapsulation
summary: Dividing communication into layers with separate tasks, how each layer wraps the data of the one above in its own header, and which headers survive from one end of the path to the other.
prerequisites: [computer-networks/network-foundations/packet-switching]
tags: [networks, protocols, layering]
aliases: [modello a strati, incapsulamento, pila protocollare, protocol stack]
references:
  - title: "Computer Networks: A Systems Approach, Architecture"
    author: Larry Peterson and Bruce Davie
    url: https://github.com/SystemsApproach/book/blob/master/foundation/architecture.rst
    license: CC-BY-4.0
    note: Checked service and peer interfaces, encapsulation, demultiplexing keys, the OSI and Internet models and the hourglass.
  - title: "Computer Networks: A Systems Approach, Internetworking"
    author: Larry Peterson and Bruce Davie
    url: https://github.com/SystemsApproach/book/blob/master/internetworking/basic-ip.rst
    license: CC-BY-4.0
    note: Checked the IPv4 header fields used here (TTL, protocol numbers 6 and 17, header length).
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Fetching a web page means turning bits into electrical or radio signals, sharing a cable or a channel with other stations, finding a path across networks owned by different companies, replacing lost [packets](packet-switching.md), and agreeing on what a request looks like. One program doing all this would have to be rewritten for each new kind of cable and each new application. Networks are instead built in **layers**. Each layer solves one part of the problem, using only the service of the layer below, and offers a better service to the layer above.

An ordinary letter works in a similar way. You put a sheet in an envelope and write an address on it. The postal service puts the envelope in a sack with a label of its own, and the airline puts the sack in a container with another label. Nobody reads the contents of what they carry, and at the other end each wrapping is removed by the counterpart of whoever added it.

## Services and protocols

A layer has two faces. Towards the layer above, on the same machine, it offers a **service**: operations such as "send these bytes to that machine". Towards the same layer on another machine it follows a **protocol**: the agreed format of the messages and the rules about what to send and when.

The two are independent. A protocol can be replaced without touching the layers above if the service stays the same. That is why a browser works unchanged over a cable and over Wi-Fi.

Apart from the lowest layer, two machines never exchange messages directly between equal layers. A message goes down through the layers of the sender, across the physical link, and up through those of the receiver. The conversation between equal layers is real in its meaning but indirect in its path.

## The layers of the Internet

The Internet is usually described with four layers above the physical signals.

| Layer | Task | Examples | Unit |
|---|---|---|---|
| Application | meaning of the exchange between programs | HTTP, DNS | message |
| Transport | delivery between programs on two hosts | TCP, UDP | segment (TCP), datagram (UDP) |
| Network | delivery between any two hosts, across many networks | IP | packet |
| Link | delivery between neighbours on one network | Ethernet, Wi-Fi | frame |

The names of the units vary between authors. The older OSI reference model has seven layers: it counts the physical layer as number 1, link as 2, network as 3 and transport as 4, and places session and presentation layers below the application, number 7. Its numbers survive in everyday speech, so "layer 2" means the link layer and "layer 3" means IP.

The network layer of the Internet has a special place. Many protocols exist above it and many technologies below it, but all of them meet at the Internet Protocol. The benefit can be counted. If 6 transport and application protocols each had to be adapted to 5 link technologies, there would be $6 \times 5 = 30$ adaptations to write. With one common protocol in the middle there are $6 + 5 = 11$, and a new link technology costs one more rather than six.

## Encapsulation

When a layer receives data from above, it treats them as a string of bytes without looking inside. It puts its own **header** in front, containing what its counterpart will need, and hands the result down. Some layers also add a **trailer** at the end. The data from above become the **payload** of the new unit. This wrapping is called **encapsulation**, and the receiver undoes it in the opposite order.

Suppose a browser sends a request of 100 bytes with HTTP over TCP, IPv4 and Ethernet, with the smallest header sizes of each protocol.

| Step | Added | Size after |
|---|---|---|
| HTTP request | | 100 bytes |
| TCP | header of 20 | 120 bytes |
| IP | header of 20 | 140 bytes |
| Ethernet | header of 14, trailer of 4 | 158 bytes |

![The 100 bytes of a request on their way from a host to a server through one router. Each layer of the host adds its header and the server removes them in reverse order. The router opens only the link and network layers, replaces the Ethernet frame by a new one and leaves the TCP segment untouched.](../../../figures/computer-networks/network-foundations/encapsulation-path.svg)

Only 100 of 158 bytes, 63%, are useful to the application. The proportion improves with size: an Ethernet frame normally carries at most 1500 bytes of payload, so at most $1500 - 40 = 1460$ bytes of application data, and $1460/1518 \approx 96\%$. Sending one byte at a time is the bad extreme. It gives an IP packet of 41 bytes, Ethernet pads the payload to its minimum of 46, and a frame of 64 bytes carries a single useful one.

## Finding the way back up

The receiver must know which program or protocol should get the payload. Each header therefore contains a field naming the user of the layer above, called a **demultiplexing key**. In the example the Ethernet header contains the type `0x0800`, meaning IPv4. The IP header contains the protocol number 6, meaning TCP (17 would mean UDP). The TCP header contains the destination port 80, the usual one for HTTP without encryption.

These keys let many conversations share one link. Without them the receiver would have a correct sequence of bytes and no way to tell whose it was.

## What a router sees

A router works at the link and network layers. When a frame arrives, it checks and removes the Ethernet header and trailer, reads the destination address in the IP header, chooses the next link, and builds a new frame for that link. The table shows what happens to the addresses as the request crosses the figure.

| Field | First link | Second link |
|---|---|---|
| Ethernet source | host | router (second interface) |
| Ethernet destination | router (first interface) | server |
| IP source | host | host |
| IP destination | server | server |
| IP time to live | 64 | 63 |

The link addresses change at every hop because they only have to name the two ends of one link. The IP addresses identify the ends of the whole path and remain the same, unless a device on the way deliberately rewrites them, as the address translators in home routers do. The time to live is a counter that each router reduces by one; a packet whose counter reaches zero is discarded, so a routing error cannot make packets circulate for ever.

The TCP header and everything inside it cross the router as opaque bytes. This is what allows the interior of the Internet to be simple: recovering lost data is the business of the two ends, and routers keep no record of connections for that purpose. It also explains why encryption above the network layer works. Routers can forward a packet whose payload they cannot read.

## Where the model bends

Layers are a way of organising, not a law, and real systems break them. Address translators and firewalls read transport headers. The security protocol TLS sits between transport and application and does not appear in the table. A frame carrying IP can itself be the payload of another IP packet, in what is called a tunnel, so the same layer may occur twice in one frame.

Separation also hides information that would be useful. TCP usually sees a lost packet but not the cause. On a radio link the loss may come from interference and not from a full queue, and slowing down is then the wrong response. Many wireless links resend damaged frames themselves, partly for this reason, which duplicates a task of the transport layer in order to give it a better service.

## Common mistakes

It is wrong to say that each layer "talks to" the same layer everywhere on the path. The link layer has a counterpart at the next hop, whereas the transport layer has one only at the far end.

A header is not a translation of the data. Encapsulation adds bytes around the payload and leaves the payload as it was. (Compression and encryption do transform it, but they are separate operations of a particular layer.)

Reliability in one layer does not make it unnecessary in another. If every link delivered its frames without error, a router could still discard packets when its queue is full. Checks on each link improve performance; only a check between the ends can confirm that the whole transfer succeeded.

The next pages follow the stack from the bottom: [Ethernet](ethernet-and-medium-access.md) and [wireless networks](wireless-networks.md) at the link layer, then [IP addressing](../internet-protocols/ip-addressing.md), and later routing, reliable transfer, and the applications on top.
