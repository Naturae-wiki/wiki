---
id: computer-networks/internet-protocols/content-delivery-and-load-balancing
title: Content delivery and load balancing
summary: Copying content near its readers and sharing requests among servers, with the rules for choosing a server and what happens when one fails.
prerequisites: [computer-networks/internet-protocols/hypertext-transfer-protocol, computer-networks/distributed-systems/consistent-hashing]
tags: [networks, web, load-balancing, caching]
aliases: [bilanciamento del carico, rete di distribuzione dei contenuti, content delivery network]
references:
  - title: "Computer Networks: A Systems Approach, Overlay Networks"
    author: Larry Peterson and Bruce Davie
    url: https://github.com/SystemsApproach/book/blob/master/applications/overlays.rst
    license: CC-BY-4.0
    note: Checked redirection by DNS, HTTP redirects and URL rewriting, short DNS lifetimes, and hashing of URLs to servers.
  - title: The System Design Primer
    author: Donne Martin
    url: https://github.com/donnemartin/system-design-primer/blob/master/README.md
    license: CC-BY-4.0
    note: Checked layer 4 balancing by addresses and ports, and the common ways of routing requests.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A single web server has two problems when its site becomes popular. It is far from most of its readers, and no faster machine removes the time a signal needs to cross an ocean. It also has a finite capacity, and beyond that requests pile up. Both problems have the same cure, more machines, but the machines are used differently. Copies placed around the world shorten the distance: this is a **content delivery network** (CDN). Several servers side by side share the work: this is **load balancing**.

In both cases somebody has to answer one question for every request: which machine should serve it? The page is about how that choice is made and what it costs to make it badly.

## What a nearby copy saves

A CDN runs servers, called **edge servers**, in many places. The server that holds the original is the **origin**. An edge server is a [cache in the sense of HTTP](hypertext-transfer-protocol.md): if it holds a fresh copy of the requested object, it answers at once (a **hit**); if not, it fetches the object from the origin, passes it on and normally keeps it (a **miss**).

Let $t_e$ be the time a reader needs to get an answer from the edge, $t_o$ the additional time for the edge to ask the origin, and $h$ the **hit ratio**, the fraction of requests that are hits. The mean response time is

$$
T = h\,t_e + (1-h)(t_e + t_o) = t_e + (1-h)\,t_o .
$$

Take $t_e = 10$ ms and $t_o = 120$ ms, values invented for illustration. With $h = 0.9$ the mean is $10 + 0.1 \cdot 120 = 22$ ms. With $h = 0.95$ it is 16 ms. With $h = 0$ it is 130 ms, so if a direct request to the origin takes 120 ms, a CDN that never hits is slower than none.

The origin gains even more. It sees only the misses, a fraction $1-h$ of the requests. Going from $h = 0.90$ to $h = 0.95$ changes the reader's mean by 6 ms but halves the traffic at the origin.

The hit ratio depends on the content. A photograph that never changes can stay in the cache for a year. A page built for one user cannot be reused for another, although a CDN can still help by ending the reader's connection nearby, so that the handshakes are short. Between these extremes lies the usual compromise about freshness: a longer lifetime gives more hits and older copies.

## Sending the reader to the right copy

The reader types one name, yet different readers should reach different machines. There are several ways to arrange this.

**By name.** The [name server](domain-name-system.md) for the site returns different addresses to different askers, choosing a server that is close or lightly loaded. The answers get a short lifetime, such as 20 seconds, so that a change of plan takes effect soon. The choice applies to a whole host name and not to a single URL, and the name server usually sees the address of the reader's resolver, which may be far from the reader.

**By route.** Many sites announce the same IP address, and [routing](routing.md) carries each packet to one of them. This is **anycast**. "Nearest" then means nearest according to the routing protocols, which need not be the fastest.

**By link.** The page itself can contain rewritten URLs, so that its images point to a chosen server. This can be decided per object.

**By redirect.** A server answers with an HTTP redirect to a better one. It is simple, but the reader pays an extra round trip.

## Inside one site: the load balancer

At one site, a **load balancer** receives all requests at one address and passes each to one of the servers behind it. It can work at two levels.

A balancer at **layer 4** looks at IP addresses and ports. It chooses a server when a connection opens, and sends all later packets of that connection to the same one, since only that server knows the state of the TCP connection. It need not understand what is inside. A balancer at **layer 7** accepts the connection itself, reads the HTTP request and then chooses. It can send `/images/` to one group and `/search` to another, and distribute the requests of a single connection over several servers. In exchange it does more work per request, and for encrypted traffic it must hold the keys needed to read it.

The usual rules for choosing are:

- **round robin**: each server in turn, perhaps with weights for machines of unequal size;
- **random**: a server drawn at random;
- **least connections**: the server with the fewest unfinished requests;
- **hashing**: the server determined by a hash of the URL or of the client's address.

## Six requests by hand

Two servers each handle one request at a time, in order of arrival. Requests $r_1, \dots, r_6$ arrive at times 0, 1, 2, 3, 4 and 5 s and need 6, 1, 6, 1, 6 and 1 s of work.

Round robin sends $r_1, r_3, r_5$ to S1 and the others to S2. S1 gets all the long ones: it finishes them at 6, 12 and 18 s, so $r_5$, which arrived at 4 s, has a response time of 14 s. S2 is idle most of the time. The six response times are 6, 1, 10, 1, 14 and 1 s, and their mean is 5.5 s.

Least connections counts unfinished requests when a new one arrives, and takes S1 on a tie. Request $r_2$ goes to S2, which is free. At 2 s S2 has just finished, so it also takes $r_3$. At 3 s both have one request: $r_4$ goes to S1. At 4 s S1 has two and S2 has one, so $r_5$ goes to S2. At 5 s both have two, and $r_6$ goes to S1. The response times are 6, 1, 6, 4, 10 and 3 s, with mean 5 s.

![Work done by two servers over time. Under round robin server S1 receives the three long requests and works until 18 s while S2 is mostly idle. Under least connections the long requests are spread and all work ends at 14 s.](../../../figures/computer-networks/internet-protocols/load-balancing-timelines.svg)

The longest response time has dropped from 14 to 10 s, and all work is finished at 14 s rather than 18 s. The two short requests that now queue behind a long one are worse off, though. The rule counts requests and does not know their length. Round robin works well when requests are alike and servers equal; the further from that, the more it usually pays to look at the state of the servers.

## Balance against locality

Suppose the servers behind the balancer are caches. If four caches receive requests at random, a popular object is fetched from the origin four times, once for each cache, and occupies memory in all four. If the server is chosen by a hash of the URL, every request for that object reaches the same cache, and one fetch is enough. The four memories then hold up to four times as many different objects, and the hit ratio rises.

Using the remainder of the hash modulo the number of servers would reassign most objects whenever a server is added or fails, and most of what the caches hold would become useless. [Consistent hashing](../distributed-systems/consistent-hashing.md) moves only the share of the affected server. Several balancers can apply it independently and agree, because the result depends only on the URL and the list of servers.

The weakness is the opposite of round robin's. One extremely popular object sends all its requests to one server. A common repair is to combine the two ideas: walk through the servers in an order fixed by the hash of the URL and take the first whose load is below a threshold.

## When a server fails

The balancer sends each server a small request every few seconds, a **health check**, and stops using a server that fails several in a row. The load of the failed server goes to the others, so they need spare capacity. With $N$ equal servers, each using a fraction $u$ of its capacity, the $N-1$ survivors must each carry $uN/(N-1)$. This stays at or below 1 only if

$$
u \le \frac{N-1}{N}.
$$

Four servers at 80% look comfortable, but after one failure the other three would need $0.8 \cdot 4/3 \approx 107\%$, and queues grow without limit. With four servers the bound is 75%, with two it is 50%. The balancer itself must also be duplicated, or it becomes the one machine whose failure stops everything.

## Common mistakes

**Keeping user state on one server.** If a shopping basket lives in the memory of S1, the next request may reach S2. Tying each user to a server hides the problem until that server fails. A store shared by all servers, or state carried by the client, removes it.

**Trusting a cache with private pages.** An answer meant for one user must be marked as private, or an edge server may hand it to somebody else.

**Expecting DNS to react at once.** Some resolvers and programs keep an address longer than its lifetime, so traffic continues to reach a withdrawn server for a while.

**Adding servers to the wrong layer.** If every request waits for one database, more web servers only make the queue there longer. The next step is to copy the data, and copies that change raise questions of consistency.
