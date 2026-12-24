---
id: statistical-mechanics/critical-phenomena/percolation
title: Percolation
summary: The formation of a connected cluster spanning a random lattice above a critical occupation probability.
prerequisites: [statistical-mechanics/critical-phenomena/critical-exponents]
tags: [statistical-mechanics, percolation, critical-exponents, fractals, random-lattices]
aliases: [percolazione]
references:
  - title: Percolation theory
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Percolation_theory
    license: CC-BY-SA-4.0
    note: Checked the origins (1941, 1957), the Bethe-lattice threshold 1/(z − 1), Kesten's result for square bond percolation and the zero-one argument.
  - title: Percolation threshold
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Percolation_threshold
    license: CC-BY-SA-4.0
    note: Source of the site and bond thresholds in the table.
  - title: Percolation critical exponents
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Percolation_critical_exponents
    license: CC-BY-SA-4.0
    note: Source of the exponents in two, three and six or more dimensions, and check of their definitions.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Water seeps through ground coffee because the gaps between the grains connect from top to bottom. If the gaps were rarer they would still exist, but as isolated pockets, and no water would pass. Percolation theory studies this change from local to global connection in the simplest setting, a lattice whose sites are filled at random. The change is sharp, and it is a phase transition with critical exponents of its own, although the model contains no energy and no temperature.

## The idea in words

Take a large sheet of squared paper and fill each square independently with probability $p$. Two filled squares that share a side are connected, and a set of filled squares connected to each other is a **cluster**.

For small $p$ there are only small clusters. As $p$ grows they merge, and merging is contagious: joining two large clusters requires only one filled square between them. At a definite value $p_\text{c}$ one cluster becomes able to cross the whole sheet, however large it is. Below $p_\text{c}$ a crossing of a very large sheet is practically impossible; above it, practically certain.

The analogy with a magnet is close. The probability $p$ plays the part of temperature, the fraction of sites in the infinite cluster plays the part of magnetization, and the typical size of finite clusters plays the part of the correlation length.

## Precise statement

In **site percolation** each site of an infinite lattice is occupied with probability $p$, independently of the others. In **bond percolation** all sites are present and each link between neighbours is open with probability $p$. We use site percolation unless stated otherwise. All of the following are pure numbers, with lengths measured in lattice spacings.

- The **percolation strength** $P(p)$ is the probability that a given site belongs to an infinite cluster. The **threshold** $p_\text{c}$ is the value below which $P=0$ and above which $P>0$.
- The **mean cluster size** $S(p)$ is the average number of sites in the cluster of a given occupied site, counting finite clusters only.
- The **correlation length** $\xi(p)$ is the typical radius of the largest finite clusters.
- $n_s(p)$ is the number of clusters of $s$ sites, divided by the number of lattice sites.

Near the threshold they follow power laws, with [critical exponents](critical-exponents.md) defined as in a magnet:

$$
P\sim(p-p_\text{c})^\beta,\qquad S\sim|p-p_\text{c}|^{-\gamma},\qquad \xi\sim|p-p_\text{c}|^{-\nu},\qquad n_s(p_\text{c})\sim s^{-\tau}
$$

At $p_\text{c}$ the largest cluster in a box of side $L$ is a fractal: its number of sites grows as $M\sim L^{D}$ with a **fractal dimension** $D$ smaller than the dimension $d$ of space.

The threshold depends on the lattice. These are literature values. Triangular sites and the bonds of the first three lattices are known exactly, the others numerically:

| Lattice | neighbours | site $p_\text{c}$ | bond $p_\text{c}$ |
|---|---|---|---|
| honeycomb | 3 | 0.6970 | 0.6527 |
| square | 4 | 0.592746 | 1/2 |
| triangular | 6 | 1/2 | 0.3473 |
| simple cubic | 6 | 0.3116 | 0.2488 |

The value $\tfrac12$ for bonds on the square lattice, proved by Harry Kesten around 1980, reflects a symmetry. Wherever open bonds fail to cross a square, closed bonds of the lattice formed by the centres of the cells cross it the other way. Equal odds occur when open and closed bonds are equally likely.

## Exact solution on two simple lattices

**A line.** On a chain a single empty site interrupts everything, so $p_\text{c}=1$. Two sites at distance $r$ are connected with probability $p^r=e^{-r/\xi}$ (given that the first is occupied), so $\xi=-1/\ln p$, which grows as $1/(1-p)$ when $p\to1$. The mean cluster size is

$$
S=1+2\sum_{r=1}^\infty p^r=\frac{1+p}{1-p}
$$

One dimension has a threshold only in this limiting sense, as the one-dimensional Ising model has its transition only at $T=0$.

**A tree.** On the Bethe lattice every site has $z\ge3$ neighbours and there are no closed loops. Start from an occupied site and follow one of its branches. Let $B$ be the mean number of occupied sites reached. The first site of the branch is occupied with probability $p$ and opens $z-1$ further branches. As long as $B$ is finite,

$$
B=p\,[1+(z-1)B]\quad\Rightarrow\quad B=\frac{p}{1-(z-1)p}
$$

Then

$$
S=1+zB=\frac{1+p}{1-(z-1)p}
$$

This diverges at $p_\text{c}=1/(z-1)$: an infinite cluster needs each site to lead, on average, to more than one new site. Since $S\sim(p_\text{c}-p)^{-1}$, $\gamma=1$.

Above threshold, let $Q$ be the probability that a branch does not lead to infinity. Either its first site is empty, or it is occupied and all its $z-1$ sub-branches are finite. For $z=3$,

$$
Q=1-p+pQ^2
$$

with solutions $Q=1$, valid for $p\le\tfrac12$, and $Q=(1-p)/p$, valid for $p\ge\tfrac12$. The starting site belongs to the infinite cluster if it is occupied and not all three branches are finite:

$$
P=p\left[1-\left(\frac{1-p}{p}\right)^3\right]
$$

For $p=\tfrac12+\epsilon$ with small $\epsilon$, $Q\simeq1-4\epsilon$ and $P\simeq6\epsilon$, so $\beta=1$. For example $P(0.51)=0.058$ and $P(0.6)=0.42$. These are the mean-field exponents of percolation. They differ from the mean-field exponents of a magnet, where $\beta=\tfrac12$.

## Exponents in real dimensions

| | $\beta$ | $\gamma$ | $\nu$ | $\tau$ | $D$ |
|---|---|---|---|---|---|
| $d=2$ (exact) | 5/36 | 43/18 | 4/3 | 187/91 | 91/48 |
| $d=3$ (numerical) | 0.418 | 1.8 | 0.876 | 2.189 | 2.523 |
| $d\ge6$ (mean field) | 1 | 1 | 1/2 | 5/2 | 4 |

Unlike $p_\text{c}$, the exponents are the same for all lattices of the same dimension, and for sites and bonds alike. In $d=2$ they have been proved for site percolation on the triangular lattice, and simulations confirm them on the others. Mean-field values hold above six dimensions, not four as for the Ising model; at $d=6$ itself there are logarithmic corrections.

The exponents are connected. In a box of side $L\simeq\xi$ slightly above $p_\text{c}$, the infinite cluster has about $PL^d$ sites as seen from large scales and $L^D$ as seen from small scales. Equating them, $\xi^{-\beta/\nu}\xi^d=\xi^D$, so

$$
D=d-\frac\beta\nu
$$

In two dimensions, $2-\tfrac5{36}\times\tfrac34=\tfrac{91}{48}$. Similar arguments give $\gamma=\nu(2D-d)$ and $\tau=1+d/D$. For $d=2$ they yield $\tfrac43\times\tfrac{43}{24}=\tfrac{43}{18}$ and $1+\tfrac{96}{91}=\tfrac{187}{91}$, as in the table. Relations that contain $d$ hold only up to $d=6$.

## Worked example: finding the threshold by simulation

The figure comes from random lattices generated by its script. Two inputs are taken from the literature instead: the threshold $p_\text{c}=0.592746$, marked in the lower left plot and used as occupation in the lower right one, and the slope $91/48$ of the solid line.

![Top: the same 40 by 40 random lattice at p = 0.50, 0.60 and 0.70; the largest cluster (dark) has 161, 595 and 1077 sites and crosses the lattice in the last two, while the other clusters are light. Bottom left: the probability of a top-to-bottom crossing rises more steeply for L = 16 (dotted), 64 (dashed) and 256 (solid), and the curves meet near the threshold. Bottom right: the largest cluster at the threshold follows a line of slope 91/48, less steep than the slope 2 of all occupied sites (dashed)](../../../figures/statistical-mechanics/critical-phenomena/site-percolation.svg)

**The threshold.** For a finite lattice the crossing probability rises smoothly. The curves for different $L$ meet close to $p=0.593$, at a probability near $\tfrac12$. Their meeting point locates $p_\text{c}$, in agreement with the literature value.

**The exponent $\nu$.** The rise is spread over the range of $p$ where $\xi\gtrsim L$, whose width scales as $L^{-1/\nu}$. Measured between probabilities $0.25$ and $0.75$, the width is $0.0846$, $0.0319$ and $0.0110$ for $L=16$, $64$ and $256$. Each step should divide it by $4^{3/4}=2.83$; the simulation gives $2.7$ and $2.9$. With 1000 to 6000 random lattices per size each ratio is uncertain by a few per cent, and the smallest lattice also deviates slightly from the power law. Precise exponents need many more samples.

**The fractal dimension.** At $p_\text{c}$ the largest cluster has on average $323.5$ sites for $L=32$ and $5.915\times10^4$ for $L=512$. The slope is

$$
D\simeq\frac{\ln(59150/323.5)}{\ln16}=1.88
$$

against the exact $1.896$. The largest cluster covers $32\%$ of the small lattice and $23\%$ of the large one. On an infinite lattice the fraction would vanish.

## Checks

**From tree to line.** For $z=2$ the tree is a chain. The formula gives $p_\text{c}=1$ and $S=(1+p)/(1-p)$, equal to the direct result.

**Limits of $P$.** On the tree $P(\tfrac12)=0$ and $P(1)=1$, as required.

**A small calculation of $\nu$.** On the triangular lattice, group sites in triangles of three and call a triangle occupied if at least two of its sites are. Its probability is $p'=p^3+3p^2(1-p)$, which equals $p$ at $p=\tfrac12$, the exact threshold. Near it a deviation is multiplied by $\dd p'/\dd p=6p(1-p)=\tfrac32$, while lengths shrink by $\sqrt3$. Hence $\nu\simeq\ln\sqrt3/\ln\tfrac32=1.355$, close to $\tfrac43$. This is an approximation, because grouping changes some connections, and it is the simplest example of the *renormalization group*.

## Common mistakes

- **Identifying $P$ with $p$.** Above but near the threshold most occupied sites may still lie in finite clusters.
- **Thinking that half filling is always critical.** The threshold depends on the lattice and on whether sites or bonds are random.
- **Expecting conductivity to follow $P$.** Much of the infinite cluster consists of dead ends that carry no current. The conductivity of a random mixture vanishes at the same $p_\text{c}$ but with a different, larger exponent.
- **Seeing the transition as thermal.** Sites are independent. The singularity comes entirely from geometry.
- **Applying lattice values to materials.** Real pores and grains are neither on a lattice nor independent. Exponents may carry over if correlations are short-ranged; thresholds do not.

## Connections

The page applies the language of [critical exponents](critical-exponents.md) to a transition without a Hamiltonian. Paul Flory and Walter Stockmayer solved the tree version in the 1940s to describe gelation, where growing polymers join into one giant molecule. Simon Broadbent and John Hammersley formulated the lattice model in 1957. The independence of exponents from the lattice is an instance of *universality*. On random graphs instead of lattices, percolation describes the resilience of *networks* and the spread of epidemics.
