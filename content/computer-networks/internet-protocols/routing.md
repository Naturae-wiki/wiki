---
id: computer-networks/internet-protocols/routing
title: Routing
summary: How routers learn where to send packets, by sharing maps (link state), distances (distance vector) or whole paths (path vector), and what goes wrong when a link fails.
prerequisites: [computer-networks/internet-protocols/ip-addressing, algorithms-and-data-structures/graph-algorithms/dijkstra-algorithm, algorithms-and-data-structures/graph-algorithms/bellman-ford-algorithm]
tags: [networks, internet, routing, shortest-paths]
aliases: [instradamento, protocolli di routing, OSPF e BGP]
references:
  - title: "Computer Networks: A Systems Approach, Routing"
    author: Larry Peterson and Bruce Davie
    url: https://github.com/SystemsApproach/book/blob/master/internetworking/routing.rst
    license: CC-BY-4.0
    note: Checked distance vector, RIP, count to infinity, split horizon, link state, reliable flooding, OSPF and link costs.
  - title: "Computer Networks: A Systems Approach, Global Internet"
    author: Larry Peterson and Bruce Davie
    url: https://github.com/SystemsApproach/book/blob/master/scaling/global.rst
    license: CC-BY-4.0
    note: Checked autonomous systems, areas, BGP path vectors, loop detection, policies and the number of prefixes.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A router [forwards](ip-addressing.md) a packet by looking up the longest matching prefix in its table and sending the packet to the next router named there. Someone has to fill in that table. In a home network one default entry is enough, but a network with hundreds of routers and several paths between any two needs entries that agree with one another and that change when a cable is cut.

**Forwarding** is the lookup, done for each packet. **Routing** is the slower process in the background that builds the tables. It is a shortest path problem with a twist: no router sees the whole graph at the start. Each knows only its own links and must learn the rest from messages.

## The network as a graph

Routers are nodes, links are edges, and each link has a positive **cost** set by the administrators, for example inversely proportional to its bandwidth. The cost of a path is the sum over its links. Write $c(x,v)$ for the cost of the link between neighbours $x$ and $v$, and $d(x,y)$ for the least cost of a path from $x$ to $y$.

A router needs only the first step of the best path. That is enough, if all routers use correct distances. When $x$ sends a packet for $y$ to the neighbour $v$ on a least-cost path, then $d(v,y) = d(x,y) - c(x,v) < d(x,y)$. The remaining distance falls at every hop, so the packet cannot return to a router already visited, and it arrives.

The example for this page has five routers and six links:

$$
AB = 2,\quad AC = 5,\quad BC = 1,\quad BD = 6,\quad CD = 2,\quad DE = 1 .
$$

## Link state: everyone gets the map

In a **link state** protocol, each router describes its own links in a small message, "I am C; my neighbours are A at cost 5, B at cost 1, D at cost 2", and this message is **flooded**. A router that receives it for the first time stores it and passes it to all neighbours except the one it came from; a copy already seen is dropped. Each message carries a sequence number, so that new information replaces old. In the absence of losses (which are handled by acknowledgements), every router in a connected network ends up with every description, and therefore with the same map.

Each router then runs [Dijkstra's algorithm](../../algorithms-and-data-structures/graph-algorithms/dijkstra-algorithm.md) on the map with itself as the source. Router A settles B at 2, C at 3 (through B), D at 5 and E at 6. The best paths to C, D and E all begin with B, so A enters B as the next hop for all of them. The direct link to C is not used: it costs 5, against $2 + 1 = 3$.

When a link fails, the two routers at its ends flood new descriptions and every router computes again. Since all work from the same facts, the network settles quickly. The cost is memory for the entire map and a full computation at each router. **OSPF** (Open Shortest Path First) is a widely used protocol of this kind.

## Distance vector: neighbours exchange estimates

In a **distance vector** protocol no router has a map. Each router $x$ keeps an estimate $D_x(y)$ of its distance to every destination and sends the whole list, its vector, to its neighbours from time to time. On receiving vectors it recomputes

$$
D_x(y) = \min_{v \text{ neighbour of } x} \bigl( c(x,v) + D_v(y) \bigr), \qquad y \neq x,
$$

and the neighbour that gives the minimum becomes the next hop. This is the [Bellman-Ford](../../algorithms-and-data-structures/graph-algorithms/bellman-ford-algorithm.md) relaxation, spread over many machines.

Why do the estimates become correct? Suppose first that all routers exchange vectors at the same moments. At the start each knows only the costs of its own links, that is, the best paths of at most one link. If after $k$ exchanges every estimate is the least cost over paths of at most $k+1$ links, then after one more it covers paths of at most $k+2$: such a path is one link to a neighbour followed by a path of at most $k+1$ links. With positive costs a best path visits no router twice and has at most $n-1$ links among $n$ routers, so $n-2$ exchanges are enough. Real routers are not synchronised, but as long as the costs stay fixed and messages keep arriving the estimates still converge.

```python
INF = float("inf")
links = {"AB": 2, "AC": 5, "BC": 1, "BD": 6, "CD": 2, "DE": 1}
nodes = "ABCDE"
cost = {x: {} for x in nodes}
for (x, y), c in links.items():
    cost[x][y] = cost[y][x] = c

D = {x: {y: 0 if x == y else cost[x].get(y, INF) for y in nodes} for x in nodes}
print("start     ", D["A"])
for exchange in (1, 2, 3):
    D = {x: {y: 0 if x == y else min(c + D[v][y] for v, c in cost[x].items())
             for y in nodes} for x in nodes}
    print("exchange", exchange, D["A"])
```

```output
start      {'A': 0, 'B': 2, 'C': 5, 'D': inf, 'E': inf}
exchange 1 {'A': 0, 'B': 2, 'C': 3, 'D': 7, 'E': inf}
exchange 2 {'A': 0, 'B': 2, 'C': 3, 'D': 5, 'E': 8}
exchange 3 {'A': 0, 'B': 2, 'C': 3, 'D': 5, 'E': 6}
```

After the first exchange, A hears that B reaches C at cost 1 and improves its route to C from 5 to 3. Its estimate 7 for D is $5 + 2$ through C, because B's own improved route to D was not yet in the vector that B sent. After $5 - 2 = 3$ exchanges the values agree with those of Dijkstra.

![Left, the example network with the least-cost paths from A. Right, the cost and next hop known to A for each destination, from the start and after each exchange of distance vectors.](../../../figures/computer-networks/internet-protocols/routing-distance-vectors.svg)

## Counting to infinity

Good news travels at one hop per exchange. Bad news can take much longer. Take three routers in a line, A, B and C, with links of cost 1. B reaches C at cost 1, and A at cost 2 through B. Now the link between B and C breaks. If a vector from A arrives before B has told A about the failure, B reads "A reaches C at cost 2" and concludes that it can go through A at cost 3. It does not know that A's route passes through B itself.

B announces 3, so A changes to 4. A announces 4, so B changes to 5, and so on: 3, 4, 5, 6, … Meanwhile packets for C bounce between A and B until their hop limit runs out. The protocol **RIP** ends the count by treating 16 as infinity, at the price of forbidding paths longer than 15 hops.

A partial cure is **split horizon with poisoned reverse**: a router tells the neighbour it uses for a destination that its own distance there is infinite. A then tells B "C: infinity", and B finds at once that C is unreachable. This prevents loops of two routers. Loops of three or more can still arise, since A may hear of a stale route from a third router that does not realise it leads through A.

## Path vector: between organisations

The Internet consists of many thousands of **autonomous systems** (AS), networks each under one administration, such as a provider or a university. Inside, each uses the protocol it likes. Between them, least cost is not a usable aim: one provider's cost of 10 means nothing to another, and what matters is often a contract, namely who pays whom.

The Border Gateway Protocol (**BGP**) therefore announces, for each prefix, the complete list of autonomous systems on the way. Loops are easy to exclude, since an AS that finds its own number in a received path discards it. The receiver may choose among the remaining paths by its own policy and decides to whom it passes its choice on.

![Announcements for one prefix. AS 3 hears of two paths and prefers the one from its peer, for which it usually pays nothing. If it announced the path (3, 2, 4) to AS 2, AS 2 would find itself in the list and ignore it.](../../../figures/computer-networks/internet-protocols/bgp-paths.svg)

A common policy is that a route learned from a customer is announced to everyone, while a route learned from a provider or a peer is announced only to customers. In the figure, AS 3 does not tell AS 1 about its path through AS 2: it would gain nothing by carrying traffic between its provider and its peer. A physical connection thus does not imply a usable route.

## Scale

A link state description must reach every router, and a distance vector contains every destination. Neither would work for the whole Internet as one flat network. Two levels make it possible: routers inside an AS need not know the inside of any other, and [prefixes](ip-addressing.md) are aggregated. Even so, routers in the core hold about a million prefixes. Large networks using OSPF add a further level, dividing themselves into areas that exchange only summaries.

## Common mistakes

Routing protocols normally do not react to congestion. Costs are configured and seldom change. Early experiments with costs that followed the load made traffic swing back and forth between links.

Dijkstra's correctness does not exclude temporary loops. While a change is being flooded, two routers may work from different maps and send a packet to each other. The hop limit in each packet bounds the damage.

BGP does not find shortest paths. The number of systems in the list is one criterion among several, it is considered after local preference, and one AS may hide many routers.

Routes in the two directions are chosen separately, so the replies in a conversation can take another way than the requests.
