---
id: statistical-mechanics/disordered-and-complex-systems/networks
title: Networks
summary: Graphs of nodes and links studied with statistical tools, including degree distributions and small-world and scale-free structure.
prerequisites: [statistical-mechanics/critical-phenomena/percolation]
tags: [statistical-mechanics, networks, random-graphs, percolation, complex-systems]
aliases: [reti complesse, teoria delle reti]
references:
  - title: Scale-free network
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Scale-free_network
    license: CC-BY-SA-4.0
    note: Checked the definition, preferential attachment (Price 1965 and 1976, Barabási and Albert 1999), robustness to failures and attacks, and the dispute on how common they are.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A power grid, the proteins of a cell, the web and a circle of friends have little in common physically. Each can nevertheless be drawn as points joined by lines, and questions such as "how many steps separate two points?" or "what happens if some points fail?" depend only on the drawing. Network theory studies such drawings when they are too large and irregular to be described link by link. As in a gas, one gives up the details and works with probability distributions.

## The idea in words

In a crystal every atom has the same number of neighbours, and two atoms far apart are joined only by long chains. Real networks differ from this in three ways.

First, they are **small**: a few steps lead from almost any point to any other, even among millions. Second, they are **clustered**: two friends of the same person are often friends of each other. Third, many are very **unequal**: most points have few links while a few, the *hubs*, have a great many.

None of the simplest models shows all three. The strategy is to build one model for each feature and see what it implies. Random links make a network small. A mixture of order and a little randomness makes it both small and clustered. Growth in which the rich get richer makes hubs.

## Precise statement

A **network** or graph is a set of $N$ **nodes** and a set of **links**, each joining two different nodes. We take links without direction and without weight. All quantities below are pure numbers.

- The **degree** $k_i$ of node $i$ is the number of its links. The **degree distribution** $P(k)$ is the probability that a randomly chosen node has degree $k$. Its mean is $\langle k\rangle=\sum_kkP(k)$. With $M$ links in total, $\langle k\rangle=2M/N$, because each link has two ends.
- The **distance** between two nodes is the smallest number of links on a path joining them, and $L$ is its average over all connected pairs. A network is **small-world** if $L$ grows only like $\ln N$ while clustering stays high.
- The **clustering coefficient** of node $i$ is the fraction of the $k_i(k_i-1)/2$ pairs of its neighbours that are themselves linked, and $C$ is its average over nodes.
- A network is **scale-free** if $P(k)\sim k^{-\gamma}$ for large $k$, often with $2<\gamma<3$. A power law has no typical degree: the ratio $P(2k)/P(k)$ is the same at every $k$.
- A **cluster** is a set of nodes connected to each other, as in [percolation](../critical-phenomena/percolation.md). If the largest one contains a finite fraction of the nodes as $N\to\infty$, it is called the **giant cluster**.

## Random graphs

Join each pair of nodes independently with probability $c/N$, where $c$ is fixed. This random graph is named after Paul Erdős and Alfréd Rényi, who studied a nearly identical one, with a fixed total number of links, around 1960.

**Degrees.** A node has about $N$ independent chances of a link, each with probability $c/N$. The number of successes follows the [Poisson distribution](../../probability-and-statistics/probability/binomial-and-poisson-distributions.md) for large $N$:

$$
P(k)=e^{-c}\frac{c^k}{k!},\qquad\langle k\rangle=c
$$

Degrees far above $c$ are extremely rare, so there are no hubs.

**Giant cluster.** Let $S$ be the fraction of nodes in the giant cluster. A node lies outside it only if every one of its potential neighbours is either not linked to it or outside too. Each of them allows this with probability $1-\frac cNS$, so $1-S=(1-cS/N)^N\to e^{-cS}$ and

$$
S=1-e^{-cS}
$$

The solution $S=0$ always exists. The right-hand side has slope $c$ at the origin, so a positive solution appears when $c>1$: a giant cluster exists once each node has more than one link on average. This is a percolation transition. For $c=1+\epsilon$ the expansion $S=cS-c^2S^2/2+\dots$ gives $S\simeq2\epsilon$, so the exponent is $\beta=1$, the mean-field value.

**Distances.** For $c>1$ a node has about $c$ nodes at distance one, $c^2$ at distance two, and $c^d$ at distance $d$, since closed loops are rare at first. All $N$ are reached when $c^d\simeq N$, so

$$
L\simeq\frac{\ln N}{\ln c}
$$

For an estimate, let $N=8\times10^9$ and $c=150$. The result is $22.8/5.01\simeq4.6$. Real acquaintances are not random, so the number only shows how slowly the logarithm grows.

**Clustering.** Two neighbours of a node are linked with probability $c/N$, like any other pair, so $C\simeq c/N$ vanishes for large networks. Here the model fails to describe social networks.

## Small worlds

Duncan Watts and Steven Strogatz proposed the following model in 1998. Place $N$ nodes on a ring and link each to its $k$ nearest ones, $k/2$ on either side. The clustering is high, $C=3(k-2)/4(k-1)$, but the average distance is about $N/2k$, proportional to $N$. Now go through the links and, with probability $p$, move one end of each to a random node.

![Four plots of simulated networks. Top left: rewiring the links of a ring makes the mean distance (circles) drop at a much smaller probability than the clustering (squares). Top right: on logarithmic axes the degree distribution of a network grown by preferential attachment is a straight line, while that of a random graph ends near 20. Bottom left: largest cluster of a random graph, simulated (squares) and calculated (line), appearing at mean degree 1. Bottom right: the grown network and the random graph lose nodes at random (solid) with similar effect, but removing the most linked nodes first (dashed) destroys the grown one much sooner](../../../figures/statistical-mechanics/disordered-and-complex-systems/network-models.svg)

In the simulation $N=1000$ and $k=10$. The ring has $C=0.667$ and $L=50.5$. At $p=0.01$, when about $50$ of the $5000$ links have been moved, $C$ is still $97\%$ of its initial value while $L$ has fallen to $9.1$, or $18\%$. A moved link is a shortcut between distant regions, and it shortens the way for all the nodes near its ends. The loss of one link, instead, changes clustering only locally. This asymmetry creates a wide range of $p$ where the network is small and clustered at once.

## Growth and hubs

Networks grow, and newcomers tend to link to nodes that are already well connected. Derek de Solla Price described this for citations between papers in the 1960s and 1970s, and Albert-László Barabási and Réka Albert for general networks in 1999. In their model one node is added per unit time, with $m$ links whose other ends are chosen with probability proportional to the degree. This is **preferential attachment**.

After $t$ steps there are about $t$ nodes and $mt$ links, so the degrees add up to $2mt$. A given node of degree $k$ receives one of the $m$ new links with probability $mk/2mt=k/2t$. Let $N_k(t)$ be the average number of nodes with degree $k$. It gains from nodes of degree $k-1$, loses nodes that move to $k+1$, and gains one new node per step if $k=m$:

$$
\frac{\dd N_k}{\dd t}=\frac{(k-1)N_{k-1}-kN_k}{2t}+\delta_{k,m}
$$

At long times the distribution is stationary, $N_k=tP(k)$. Substituting,

$$
P(k)=\frac{k-1}{k+2}P(k-1)\quad(k>m),\qquad P(m)=\frac{2}{m+2}
$$

Repeating the first relation down to $k=m$, all but a few factors cancel:

$$
P(k)=\frac{2m(m+1)}{k(k+1)(k+2)}
$$

For large $k$ this is $2m(m+1)\,k^{-3}$: the network is scale-free with $\gamma=3$. For $m=3$ the formula gives $P(3)=0.4$ and $P(4)=0.2$, and a simulated network of $10^5$ nodes has $0.399$ and $0.200$. Its largest hub has $989$ links. In a random graph with the same mean degree, $6$, the largest has $19$.

## Worked example: failures and attacks

Remove a random fraction $f$ of the nodes. When does the giant cluster disappear?

Follow a link to one of its ends. A node of degree $k$ can be reached in $k$ ways, so its probability is $kP(k)/\langle k\rangle$, not $P(k)$. If the node has survived, which happens with probability $1-f$, it offers $k-1$ further links. As on the tree in the page on percolation, the cluster is infinite if each link leads on average to more than one new link:

$$
(1-f)\sum_k(k-1)\frac{kP(k)}{\langle k\rangle}>1
$$

With $\kappa=\langle k^2\rangle/\langle k\rangle$ the critical fraction is

$$
f_\text{c}=1-\frac{1}{\kappa-1}
$$

The argument assumes that the degrees of linked nodes are independent and that short loops are rare.

- **Random graph.** For the Poisson distribution $\langle k^2\rangle=c^2+c$, so $\kappa=c+1$ and $f_\text{c}=1-1/c$. For $c=6$ it is $0.83$. In the figure the cluster holds $6\%$ of the nodes at $f=0.80$ and practically none at $0.85$.
- **Grown network.** Hubs make $\langle k^2\rangle$ large. The simulated network has $\kappa=23.7$ and $f_\text{c}=0.96$. For $\gamma\le3$ the second moment diverges as $N\to\infty$ and $f_\text{c}\to1$: random failures never break an infinite network of this kind.

The same hubs are a weakness if they are chosen on purpose. Removing nodes in order of their original degree breaks the grown network at $f$ between $0.25$ and $0.30$, against about $0.55$ for the random graph.

## Checks

**Normalization.** Since $\frac{2}{k(k+1)(k+2)}=\frac{1}{k(k+1)}-\frac{1}{(k+1)(k+2)}$, the sum of $P(k)$ from $k=m$ telescopes to $m(m+1)/m(m+1)=1$.

**No removal.** Setting $f=0$ for a random graph, the condition $\kappa-1>1$ becomes $c>1$, the threshold found from $S$.

**Giant cluster.** At $c=2$ the equation gives $S=0.7968$, and a simulated graph of $10^5$ nodes gives $0.797$.

## Common mistakes

- **Treating "small-world" and "scale-free" as synonyms.** The rewired ring is small-world without hubs, and the grown network has hubs but little clustering when it is large.
- **Declaring a power law from a straight-looking plot.** Over a short range other broad distributions look alike. A study of nearly 1000 real networks by Anna Broido and Aaron Clauset found the strongest evidence of scale-free structure in only $4\%$ of them.
- **Thinking that neighbours are typical nodes.** Following a link favours high degrees. Your friends have on average at least as many friends as you do.
- **Using the infinite-size threshold for a real network.** $\langle k^2\rangle$ is always finite there, and geography, link capacity and overload are absent from the model.

## Connections

The page extends [percolation](../critical-phenomena/percolation.md) from lattices to graphs without geometry, where mean-field reasoning becomes accurate because loops are rare. Replacing "node removed" by "person immune" gives a theory of epidemics, in which $f_\text{c}$ is the fraction to be immunized at random if every contact transmits the disease. Networks are also the substrate on which other models of this branch are placed, from Ising spins to the random couplings of *spin glasses*.
