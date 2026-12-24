---
id: computer-networks/internet-protocols/network-address-translation-and-firewalls
title: Network address translation and firewalls
summary: Sharing one public address among many machines, and filtering what crosses the border of a network.
prerequisites: [computer-networks/internet-protocols/ip-addressing, computer-networks/internet-protocols/transmission-control-protocol]
tags: [networks, internet, security]
aliases: [NAT, traduzione degli indirizzi di rete, firewall]
references:
  - title: "Network address translation"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Network_address_translation
    license: CC-BY-SA-4.0
    note: Checked the translation of address and port, the recomputed checksums, the kinds of mapping and the end-to-end objection.
  - title: "Computer Networks: A Systems Approach, section on firewalls"
    author: Larry Peterson and Bruce Davie
    url: https://github.com/SystemsApproach/book/blob/master/security/systems.rst
    license: CC-BY-4.0
    note: Checked filtering rules, denial by default, stateless and stateful firewalls and their limits.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A home has one public Internet address and perhaps a dozen devices. The router at the border makes this work by rewriting the packets that pass through it: to the outside, all traffic seems to come from the router itself. A firewall sits at the same border and has another task. It does not rewrite packets but decides which of them may pass. The two are often found in one box and both keep a table of current connections, which is why they are easily confused. One solves a shortage of addresses, the other enforces a policy.

## Private addresses

[IP version 4](ip-addressing.md) has $2^{32}$ addresses, about 4.3 billion, fewer than the devices that want one. Three ranges are set aside for private use: 10.0.0.0/8, 172.16.0.0/12 and 192.168.0.0/16. Any network may use them internally without asking, and routers on the public Internet do not forward packets to them. The same address, such as 192.168.1.10, therefore exists in millions of homes at once. A machine with a private address can talk to its neighbours, but a reply from a distant server could not find its way back.

## How the translation works

**Network address translation** (NAT) solves the problem at the border. The form described here translates addresses and ports together. A TCP or UDP endpoint is a pair of address and port, and there are about 64,000 usable ports, so the router can use the port number to remember which internal machine a packet belongs to.

When the first packet of a connection leaves, the router chooses an external port that is free, records the pair (internal address and port, external port) in its **translation table**, and replaces the source address and port in the packet. When a packet arrives from outside, the router looks up its destination port in the table, puts the internal address and port in place of its own, and forwards it inside. A packet for which no entry exists has no internal destination and is normally dropped.

The rewriting has a side effect. The IP header checksum covers the addresses, and the [TCP](transmission-control-protocol.md) checksum covers the addresses as well as the ports, so the router must correct both. The translation thus reaches into the transport layer, although a router needs only the network layer for forwarding.

## A worked example

The router has the public address 203.0.113.5. Two laptops, 192.168.1.10 and 192.168.1.11, both open a connection from local port 50000 to the web server 198.51.100.7, port 443. The addresses outside the home are taken from ranges reserved for documentation.

The first laptop's packet leaves with source 203.0.113.5:50000, if the router keeps the port number where it can. For the second laptop this port is taken, since the server would otherwise see two connections with identical endpoints, so the router chooses another, say 50001. The table now reads:

| internal | external | remote |
|---|---|---|
| 192.168.1.10:50000 | 203.0.113.5:50000 | 198.51.100.7:443 |
| 192.168.1.11:50000 | 203.0.113.5:50001 | 198.51.100.7:443 |

The server answers to 203.0.113.5:50001. The router finds the second row, changes the destination to 192.168.1.11:50000, and the packet reaches the right laptop. Neither the laptop nor the server has noticed anything.

![The second laptop's packet and the reply to it, with the source and destination before and after the router. Only the internal endpoint is replaced; the address of the server stays as it is.](../../../figures/computer-networks/internet-protocols/nat-rewriting.svg)

Entries must be removed at some time. For TCP the router can watch the connection close, but a machine may vanish without closing, and UDP has no closing at all, so entries also expire after a period of silence. A connection that has been quiet for too long can then break although both ends are well. Programs that need to stay reachable send small keep-alive messages for this reason.

## What the translation breaks

The original design of the Internet lets any machine address any other. Behind NAT, a machine can start connections but cannot be the target of one, unless the router has been told in advance. **Port forwarding** is such a permanent entry: "packets for external port 8080 go to 192.168.1.20, port 80".

Two machines that are both behind translators have a harder problem, which arises in calls and games. The usual approach is to let both contact a public server, which tells each the external address and port under which the other appears. Both then send to each other at about the same time, so that each router sees outgoing traffic first and accepts what follows. This works if the router uses the same external port for an internal endpoint whatever the destination. If it chooses a new port for each destination, the announced port is wrong, and the traffic has to be relayed by a server.

Protocols that write an address in the data, not only in the header, also fail, because the router does not normally rewrite the contents. IP version 6 has enough addresses to make sharing unnecessary.

## Firewalls and their rules

A **firewall** compares each packet with a list of rules. A typical rule names the source, the destination, the protocol and the destination port, any of which may be left open, and an action, accept or drop. In the common first-match form the rules are tried from the top and the first that fits decides. The order therefore matters.

```python
def decide(rules, src, dst, port):
    for r_src, r_dst, r_port, action in rules:
        if all(r in ("any", v) for r, v in ((r_src, src), (r_dst, dst), (r_port, port))):
            return action
    return "drop"                       # default: refuse

rules = [("guest", "server", "any", "drop"),
         ("any",   "server", 443,   "accept")]
for order in (rules, rules[::-1]):
    print([decide(order, *p) for p in
          (("guest", "server", 443), ("office", "server", 443), ("office", "server", 22))])
```
```output
['drop', 'accept', 'drop']
['accept', 'accept', 'drop']
```

With the rules exchanged, the guest network reaches the server, because the general permission is found first. The last request matches no rule and is refused by the default. This default is the safer choice: a forgotten permission shows itself as a complaint, whereas a forgotten prohibition stays unnoticed.

## Stateless and stateful

A **stateless** filter judges each packet on its own. Suppose that inside machines may open web connections to any server. The replies come from port 443 to some port chosen by the client, for example 50000. To let them in, a stateless filter would need a rule such as "accept anything from port 443", and an outsider is free to send from that port. For TCP the filter can also demand the ACK flag, which the opening segment of a connection lacks. This stops new connections from outside, but stray segments with the flag still pass, and UDP has no such flag.

A **stateful** firewall remembers connections. When an inside machine sends the opening SYN segment of a permitted connection, the firewall records the two endpoints; an incoming packet is accepted if it belongs to a recorded connection, and otherwise must match a rule of its own. Enforcing the policy "inside may start, outside may only answer" for every packet needs this memory. The price is a table that takes space, can fill up, and is lost if the device restarts.

## Common mistakes

NAT is not a firewall. It does drop unexpected packets, as a side effect of having nowhere to send them, but it states no policy, does nothing about connections started from inside, and disappears with IPv6, where a stateful firewall has to provide the protection explicitly.

A firewall, in turn, sees only what crosses it. Traffic between two machines inside is not checked, and a program brought in on a laptop is already past the border. Nor does an open port 443 say what travels through it: encrypted traffic shows the filter its endpoints but not its contents. For these reasons each machine still needs [access control](../../operating-systems/protection/access-control.md) of its own, and the firewall is one layer among several.

It is also inaccurate to say that one public address allows about 64,000 connections in total. A connection is identified by both endpoints, so a router can use one external port for connections to different servers. The limit applies to connections with the same remote address and port, or to all of them if the router gives each internal endpoint an external port of its own.
