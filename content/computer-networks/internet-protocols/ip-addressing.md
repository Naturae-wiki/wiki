---
id: computer-networks/internet-protocols/ip-addressing
title: IP addressing and subnets
summary: How Internet addresses are divided into a network prefix and a host part, how to compute and divide subnets, how routers choose the longest matching prefix, and what IPv6 changes.
prerequisites: [computer-networks/network-foundations/network-layers, computer-architecture/digital-logic/binary-and-hexadecimal-numbers]
tags: [networks, internet, addressing]
aliases: [indirizzi IP, sottoreti, maschera di sottorete, CIDR]
references:
  - title: "Computer Networks: A Systems Approach, Internetworking"
    author: Larry Peterson and Bruce Davie
    url: https://github.com/SystemsApproach/book/blob/master/internetworking/basic-ip.rst
    license: CC-BY-4.0
    note: Checked address classes, subnet masks, CIDR notation, route aggregation and longest prefix match.
  - title: "Computer Networks: A Systems Approach, IP Version 6"
    author: Larry Peterson and Bruce Davie
    url: https://github.com/SystemsApproach/book/blob/master/scaling/ipv6.rst
    license: CC-BY-4.0
    note: Checked the 128-bit address, its notation, prefix assignments, the 40-byte header and the reasons for the new version.
  - title: "IPv6 address"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/IPv6_address
    license: CC-BY-SA-4.0
    note: Checked the 64-bit subnet prefix, the /48 site allocation and the absence of broadcast addresses.
  - title: "IPv4"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/IPv4
    license: CC-BY-SA-4.0
    note: Checked private ranges, network and broadcast addresses, /31 links and the 2011 exhaustion of the central pool.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

An Ethernet address says who made a network adaptor but nothing about where it is. To deliver a packet by such addresses across the world, each router would need an entry for every device in existence. Internet addresses solve this as telephone numbers and postal codes do: the first part says roughly where the destination is, and a router far away needs to read only that part. The address of a computer therefore depends on the network it is attached to, and changes when the computer moves to another.

## Addresses and prefixes

An IPv4 address is a number of 32 bits, written as four bytes in decimal separated by dots, as in `203.0.113.150`. Each byte lies between 0 and 255. (The conversions used here are those of [binary numbers](../../computer-architecture/digital-logic/binary-and-hexadecimal-numbers.md).) Strictly, an address belongs to a network *interface*: a router has at least two, one for each network it joins.

The first $n$ bits form the **network prefix**, equal for all interfaces of one network, and the remaining $32 - n$ bits form the **host part**, which tells them apart. The length $n$ is written after a slash: `203.0.113.150/26`. The same information can be given as a **subnet mask**, a 32-bit number with $n$ ones followed by zeros. For $n = 26$ the last byte of the mask is $11000000_2 = 192$, so the mask is `255.255.255.192`.

A bitwise AND of address and mask keeps the prefix and clears the host part, which gives the **network address**. Two addresses are on the same network if this operation gives the same result for both.

## A worked example

Take `203.0.113.150/26`. The first three bytes lie entirely in the prefix, so only the last one needs work. In binary $150 = 128 + 16 + 4 + 2 = 10010110_2$. The first two bits, 10, belong to the prefix and the other six to the host.

| | Last byte | Address |
|---|---|---|
| Address | 10 010110 | 203.0.113.150 |
| Mask | 11 000000 | 255.255.255.192 |
| Host part all 0: network address | 10 000000 | 203.0.113.128 |
| Host part all 1: broadcast address | 10 111111 | 203.0.113.191 |

The two extreme addresses are normally not given to hosts. The first names the network itself and the last reaches every host on it. That leaves the hosts `203.0.113.129` to `203.0.113.190`, in number

$$
2^{32-26} - 2 = 64 - 2 = 62
$$

In general a prefix of length $n \le 30$ leaves $2^{32-n} - 2$ addresses for hosts. The limits show the exceptions: $n = 31$ would leave none, so by special agreement both addresses are used on links joining just two devices, and $n = 32$ denotes a single address.

The check that every host performs before sending follows from this. For the destination `203.0.113.200`, the AND of the last byte $11001000_2$ with $11000000_2$ is $192$, not $128$. The destination is on another network, so the packet is handed to a router, the **default gateway**. For `203.0.113.180` the result is 128, and the packet goes straight to its destination in a link-layer frame. (The host learns the matching Ethernet address by a broadcast question, the Address Resolution Protocol.)

## Dividing a network

An organisation that owns a block can lengthen the prefix to split it into **subnets**. One extra bit makes two halves, each of which can be split again. Suppose `203.0.113.0/24`, with 256 addresses, must serve four departments with 100, 50, 20 and 20 hosts. Each one needs the smallest power of two that is at least the number of hosts plus 2, where the router's own interface in the subnet counts as a host.

| Hosts | Block size | Prefix | Range of the last byte |
|---|---|---|---|
| 100 | 128 | 203.0.113.0/25 | 0 to 127 |
| 50 | 64 | 203.0.113.128/26 | 128 to 191 |
| 20 | 32 | 203.0.113.192/27 | 192 to 223 |
| 20 | 32 | 203.0.113.224/27 | 224 to 255 |

![Above, the 32 bits of the example address with its 26-bit prefix and 6-bit host part. Below, the block of 256 addresses divided by lengthening the prefix one bit at a time: a /25, a /26 and two /27 subnets fill it exactly.](../../../figures/computer-networks/internet-protocols/ip-subnets.svg)

Going from the largest to the smallest keeps every block aligned: a block of size $2^k$ must begin at a multiple of $2^k$, because its last $k$ bits run through all values while the others stay fixed. Four equal subnets of 64 addresses would not have worked, since the first department needs 102.

## How routers use prefixes

A router keeps a **forwarding table** whose entries are prefixes, each with the next router or interface to use. Prefixes in a table may overlap, and the rule is that the **longest matching prefix** wins.

```python
from ipaddress import ip_address, ip_network

table = {"0.0.0.0/0": "provider",
         "203.0.113.0/24": "router 1",
         "203.0.113.192/27": "router 2"}

def next_hop(destination):
    matches = [p for p in table if ip_address(destination) in ip_network(p)]
    return table[max(matches, key=lambda p: ip_network(p).prefixlen)]

for d in ("203.0.113.100", "203.0.113.200", "198.51.100.7"):
    print(d, "->", next_hop(d))
```

```output
203.0.113.100 -> router 1
203.0.113.200 -> router 2
198.51.100.7 -> provider
```

The second address matches all three entries and the /27 is the most specific. The prefix of length zero matches everything, which makes it the default route. Real routers use trees or special memories in place of a search through the list.

The same rule read from outside is **aggregation**. The rest of the Internet needs a single entry for `203.0.113.0/24` and need not know that it was divided. In the other direction, the four networks `10.1.0.0/24` to `10.1.3.0/24` agree in their first 22 bits (the third bytes are 000000 followed by 00, 01, 10, 11), so one entry `10.1.0.0/22` covers exactly these. The networks `10.1.1.0/24` to `10.1.4.0/24` are also four and consecutive, but they are not aligned, and no single prefix covers them without including others.

## From classes to private addresses

In the early Internet the prefix length was fixed by the first bits of the address: 8, 16 or 24 bits, called classes A, B and C. An organisation with 300 hosts was too large for a class C network (254 hosts) and received a class B, with room for $65\,534$. Prefixes of any length, introduced in the 1990s under the name **CIDR** (classless inter-domain routing), stopped this waste.

They could only postpone the end. There are $2^{32} \approx 4.3$ billion IPv4 addresses, and the central reserve was handed out completely in February 2011. The common remedy is to reuse addresses. The ranges `10.0.0.0/8`, `172.16.0.0/12` and `192.168.0.0/16` are **private**: anyone may use them inside a network, and they are not routed on the public Internet. A device at the border performs **network address translation**, replacing the private source address by a public one and using port numbers to tell the conversations apart. It works well for connections started from inside, but a machine behind it cannot be reached from outside without special arrangements.

## IPv6

The lasting solution is a longer address. IPv6 uses 128 bits, which gives $2^{128} \approx 3.4\times10^{38}$ values. They are written as eight groups of four hexadecimal digits. Leading zeros in a group may be dropped, and one run of zero groups may be replaced by `::`, once only, since two gaps of unknown length would be ambiguous.

$$
\texttt{2001:0db8:0000:0000:0000:0000:0a00:0001} \;=\; \texttt{2001:db8::a00:1}
$$

To expand the short form, count the groups present (four here) and insert the missing $8 - 4 = 4$ groups of zeros.

Prefixes, longest match and aggregation work as before. An ordinary subnet has a /64 prefix, so an organisation that receives a /48, a common size for a site, has $2^{64-48} = 65\,536$ subnets and no reason to count hosts. There is no broadcast address; multicast groups take over its uses. The basic header is 40 bytes, twice the minimum of IPv4, but simpler to process.

The two versions are not compatible: an IPv4-only machine cannot answer an IPv6 packet. The change is therefore gradual. Many hosts and networks run both side by side, and tunnels or translators bridge the parts that do not.

## Common mistakes

The dots do not mark the boundary of the prefix. With /26 it falls inside the last byte, and `203.0.113.100` and `203.0.113.150` are on different networks although they look alike.

An address ending in 0 or 255 is not always reserved. In `10.1.0.0/22` the address `10.1.1.0` is an ordinary host, because its host part, 01 00000000, is not all zeros.

A larger number after the slash means a smaller network: a /27 is a quarter of a /25.

An IP address is not a permanent identity. It may be lent for a few hours by a configuration server, or shared by many devices behind a translator. How forwarding tables are filled in is the subject of the later page on routing, and the page on the Domain Name System explains how names are turned into addresses.
