---
id: statistical-mechanics/interacting-systems/cluster-expansion
title: Cluster expansion
summary: Systematic expansion of the partition function of an interacting gas in terms of particle clusters.
prerequisites:
- statistical-mechanics/interacting-systems/virial-expansion
tags: [statistical-mechanics, cluster-expansion, mayer-graphs, virial-coefficients, hard-spheres]
aliases: [sviluppo in cluster, espansione in cluster di Mayer]
references:
  - title: Virial coefficient
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Virial_coefficient
    license: CC-BY-SA-4.0
    note: Checked the attribution to J. E. Mayer and M. Goeppert-Mayer, the rule of one Mayer function per bond, and the graph symmetry factors.
  - title: Cluster expansion
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Cluster_expansion
    license: CC-BY-SA-4.0
    note: Checked that the expansion starts by writing the Boltzmann factor as a product and that it leads to the virial series.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The second virial coefficient of a gas requires only the interaction of two molecules. The cluster expansion extends that calculation to all orders. It rewrites the partition function of an interacting gas as a sum over groups of linked molecules and shows that the pressure needs only the connected groups. Joseph Mayer and Maria Goeppert-Mayer developed it, and its central idea, "the logarithm keeps only the connected graphs", reappears throughout physics.

## The idea in words

Take a snapshot of a dilute gas and draw a line between every two molecules close enough to feel each other. Most molecules have no line. Some form pairs, a few form triples. Each group behaves as an independent object, because no force connects it to the others.

The partition function counts all ways of dividing the molecules into such groups. If the groups are independent, counting them is like counting the molecules of an ideal gas with several species: one species of single molecules, one of pairs, one of triples. The pressure of an ideal mixture is just the sum of the contributions of its species, so the pressure of the real gas is a sum over the types of group.

This picture is a guide. The exact expansion uses bonds $f_{ij}$ which can be negative, so its groups are terms in an algebraic sum and not physical molecules bound together.

## Precise statement

Consider classical molecules with pair potential $u(r)$, at temperature $T$, with $\beta=1/k_\text{B}T$. As on the page on the [virial expansion](virial-expansion.md), the activity is $\zeta=e^{\beta\mu}/\lambda^3$ (in $\mathrm{m^{-3}}$), where $\mu$ is the chemical potential and $\lambda$ the thermal wavelength. The Mayer function is $f_{ij}=e^{-\beta u(r_{ij})}-1$.

A **graph** is a set of numbered points, the molecules, with a bond between some pairs. Its value is the product of $f_{ij}$ over its bonds, integrated over all positions. It is **connected** if one can walk along bonds from any point to any other. The **cluster integral** of order $l$ is

$$
b_l=\frac{1}{l!\,V}\sum_{\substack{\text{connected graphs}\\\text{on }l\text{ points}}}\int\prod_{\text{bonds}}f_{ij}\;\dd^3r_1\dots\dd^3r_l
$$

with units $\mathrm{m^{3(l-1)}}$. For a volume $V$ much larger than the range of $f$ it does not depend on $V$, because one integration gives a factor $V$ and the others are limited to the neighbourhood of the first molecule. By definition $b_1=1$. The result is

$$
\frac{p}{k_\text{B}T}=\sum_{l=1}^\infty b_l\,\zeta^l,\qquad n=\sum_{l=1}^\infty l\,b_l\,\zeta^l
$$

with $p$ the pressure and $n$ the number density. Eliminating $\zeta$ gives the virial series.

## Derivation

**Step 1: expand the product.** The configuration integral of $N$ molecules is $Q_N=\int\prod_{i<j}(1+f_{ij})\,\dd^3r_1\dots\dd^3r_N$. Multiplying out, each pair contributes either $1$ or $f_{ij}$. Every choice is a graph: draw a bond where $f_{ij}$ was chosen. So $Q_N$ is the sum of all graphs on $N$ points.

**Step 2: factorize.** A graph splits into connected pieces. Pieces share no bond, so its integral is the product of their integrals. Suppose there are $m_l$ pieces with $l$ points, so that $\sum_l l\,m_l=N$. The number of ways to distribute $N$ numbered molecules among them is $N!/\prod_l(l!)^{m_l}m_l!$, where $m_l!$ removes the order of pieces of equal size. Summing over all connected graphs for each piece gives $l!\,V\,b_l$, hence

$$
\frac{Q_N}{N!}=\sum_{\{m_l\}}\prod_l\frac{(V b_l)^{m_l}}{m_l!}
$$

where the sum runs over all sets with $\sum_l l\,m_l=N$.

**Step 3: release the constraint.** The grand partition function is $\Xi=\sum_N\zeta^NQ_N/N!$. Since $\zeta^N=\prod_l(\zeta^l)^{m_l}$ and $N$ is now summed freely, each $m_l$ runs independently from $0$ to $\infty$:

$$
\Xi=\prod_l\sum_{m_l=0}^\infty\frac{(V b_l\zeta^l)^{m_l}}{m_l!}=\exp\Big(V\sum_lb_l\zeta^l\Big)
$$

The logarithm is $V\sum_lb_l\zeta^l$. With $pV=k_\text{B}T\ln\Xi$ and $\langle N\rangle=\zeta\,\partial\ln\Xi/\partial\zeta$, the two series follow.

**Step 4: the third virial coefficient.** Invert $n=\zeta+2b_2\zeta^2+3b_3\zeta^3$ order by order: $\zeta=n-2b_2n^2+(8b_2^2-3b_3)n^3+\dots$. Substituting into $\beta p=\zeta+b_2\zeta^2+b_3\zeta^3$ gives

$$
\beta p=n-b_2n^2+(4b_2^2-2b_3)n^3+\dots
$$

so $B_3=4b_2^2-2b_3$. The figure shows the four graphs in $b_3$. In a chain the two bonds can be integrated separately, which gives $V(\int f\,\dd^3r)^2=V(2b_2)^2$. Three chains and the triangle give

$$
b_3=\frac{3\,(2b_2)^2}{6}+\frac{1}{6V}\int f_{12}f_{13}f_{23}\,\dd^3r_1\dd^3r_2\dd^3r_3
$$

The chains contribute $2b_2^2$ to $b_3$, and they cancel exactly in $B_3$:

$$
B_3=-\frac{1}{3V}\int f_{12}f_{13}f_{23}\,\dd^3r_1\dd^3r_2\dd^3r_3
$$

## Irreducible graphs

The cancellation is general. A connected graph is **irreducible** if it stays connected when any one of its points is removed together with its bonds. A chain falls apart when its middle point is removed; a triangle does not. In the density series only irreducible graphs survive. With

$$
\beta_k=\frac{1}{k!\,V}\sum_{\substack{\text{irreducible graphs}\\\text{on }k+1\text{ points}}}\int\prod f_{ij}\,\dd^3r_1\dots\dd^3r_{k+1},\qquad B_{k+1}=-\frac{k}{k+1}\beta_k
$$

Here $\beta_k$ is a traditional symbol unrelated to $1/k_\text{B}T$. We proved the cases $k=1$ and $k=2$; the general proof is a counting argument on trees of irreducible pieces, which we do not give. The saving is large: on 4 points there are 38 connected graphs but 10 irreducible ones, and on 5 points 728 against 238.

## Worked example: hard spheres

For hard spheres of diameter $\sigma$, $f=-1$ when two centres are closer than $\sigma$ and $0$ otherwise. We know $B_2=\tfrac{2\pi}3\sigma^3\equiv b$. The triangle is $-1$ times the volume of configurations in which all three distances are below $\sigma$.

Fix molecules 1 and 2 at distance $r<\sigma$. Molecule 3 must lie in both spheres of radius $\sigma$ centred on them. Their overlap is a lens of volume

$$
v(r)=\frac{\pi}{12}(4\sigma+r)(2\sigma-r)^2=\pi\left(\frac43\sigma^3-\sigma^2r+\frac{r^3}{12}\right)
$$

Therefore

$$
B_3=\frac13\int_0^\sigma v(r)\,4\pi r^2\,\dd r=\frac{4\pi^2\sigma^6}{3}\left(\frac49-\frac14+\frac1{72}\right)=\frac{5\pi^2}{18}\sigma^6=\frac58b^2
$$

Now take spheres filling a fraction $\eta=\pi n\sigma^3/6=0.1$ of space. Then $bn=4\eta=0.4$ and

- up to $B_2$: $p/(nk_\text{B}T)=1.400$;
- up to $B_3$: $1+0.4+0.625\times0.16=1.500$.

The Carnahan–Starling formula $(1+\eta+\eta^2-\eta^3)/(1-\eta)^3$, an accurate empirical fit to hard-sphere pressures, gives $1.521$. At $\eta=0.2$ the three values are $1.80$, $2.20$ and $2.41$, and more terms are needed.

## Check: hard rods on a line

In one dimension everything can be tested against an exact result. Rods of length $a$ on a ring of length $L$ leave a free length $L-Na$, and the exact pressure is $\beta p=n/(1-na)$, so $B_l=a^{l-1}$.

The graphs agree. With $\int f\,\dd x=-2a$, $b_2=-a$. The triangle for three rods is $-3a^2L$, so $b_3=\tfrac16(3\times4a^2-3a^2)=\tfrac32a^2$ and $B_3=4a^2-3a^2=a^2$. Step 2 with $N=3$ gives $Q_3/3!=L^3/6-aL^2+\tfrac32a^2L$, which is exactly $L(L-3a)^2/6$.

This model also shows a limit of the method. The general coefficient is $b_l=(-la)^{l-1}/l!$, and the series in $\zeta$ converges only for $\zeta a\le1/\mathrm e=0.368$, that is up to $na=0.218$. Nothing physical happens there, as the figure shows: the obstacle is a singularity at the *negative* activity $\zeta a=-1/\mathrm e$. The virial series of the same gas converges for all $na<1$, that is until the rods touch.

![Left: the four connected graphs on three points, three chains and one irreducible triangle. Middle: pressure of hard rods against activity; the exact curve is smooth, but sums of 5 terms (dotted) and 6 terms (dashed) of the cluster series fly apart beyond ζa = 1/e. Right: against density, the virial sums of 2 terms (dotted) and 6 terms (dashed) approach the exact curve](../../../figures/statistical-mechanics/interacting-systems/cluster-graphs-and-series.svg)

**Dimensions.** $b_l\zeta^l$ has units $\mathrm{m^{3(l-1)}}\,\mathrm{m^{-3l}}=\mathrm{m^{-3}}$, a density, as $\beta p$ must. **No interaction.** If $f=0$, only $b_1=1$ survives and $\beta p=\zeta=n$.

## Common mistakes

- **Reading $b_l$ as the number of clusters of $l$ molecules.** For repulsive forces $b_2$ is negative. The bonds are factors in an integral.
- **Confusing $b_l$ with $B_l$.** The first belongs to powers of activity and uses all connected graphs, the second to powers of density and uses irreducible ones.
- **Truncating $Q_N$ instead of $\ln\Xi$.** Keeping only the graphs with at most one bond gives $Q_N\simeq V^N+\tfrac12N^2V^{N-1}\int f\,\dd^3r$, and the second term exceeds the first for large $N$. The exponential form avoids this.
- **Forgetting numbered graphs.** Three different chains enter $b_3$, not one.
- **Expecting the series to describe a liquid.** The expansion starts from the dilute gas. It gives the properties of the gas, not those of the phase it condenses into.

## Connections

The page completes the calculation begun in the [virial expansion](virial-expansion.md), whose assumption of pairwise forces it shares. The same graphs with two points held fixed give the *pair correlation function* as a series in density. The exponentiation in Step 3 returns in quantum field theory, where the logarithm of a generating functional contains only connected diagrams.
