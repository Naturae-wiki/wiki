---
id: condensed-matter-physics/soft-matter/polymers
title: "Polymers"
summary: "Long chain molecules whose size and elasticity are described statistically, as in ideal chains and random walks."
prerequisites: []
tags: [condensed-matter-physics, soft-matter, polymers, ideal-chain, random-walk, entropic-elasticity]
aliases: [polimeri, catena ideale, elasticità entropica]
references:
  - title: "Ideal chain"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Ideal_chain"
    license: "CC-BY-SA-4.0"
    note: "Freely jointed chain, Kuhn length, Gaussian end-to-end distribution from the central limit theorem, purely entropic Hookean force, Langevin function at large force."
  - title: "Polymer physics"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Polymer_physics"
    license: "CC-BY-SA-4.0"
    note: "Theta solvent, excluded-volume interaction, entropic spring, persistence length of about 50 nm for double-stranded DNA."
  - title: "Self-avoiding walk"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Self-avoiding_walk"
    license: "CC-BY-SA-4.0"
    note: "Size exponent 3/4 in two dimensions, close to 3/5 in three, random-walk value for four or more dimensions."
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
A polymer is a molecule made of many identical units, the monomers, joined end to end into a chain. Polyethylene, rubber, DNA and proteins are all polymers, and a single chain may contain thousands or millions of monomers. Each bond along the chain can swivel, so at room temperature the chain does not lie straight. It wriggles constantly into a loose, random coil, much smaller than its stretched length. That randomness is the key to polymer physics: one cannot follow every bond, but one does not need to. The coil is described by statistics, exactly like the path of a drunkard taking steps in random directions, and two striking results follow. The size of the coil grows only as the square root of the chain length, and pulling on the ends meets a restoring force that comes almost entirely from entropy, not from stretching any bond.

## The ideal chain

The simplest model is the **freely jointed chain**: $N$ rigid segments, each of length $b$, with each segment pointing in a direction independent of all the others. Segments may overlap, and there is no energy that depends on the shape. Let $\vec r_i$ be the vector along segment $i$, so that $|\vec r_i|=b$ and the **end-to-end vector** is

$$
\vec R=\sum_{i=1}^{N}\vec r_i .
$$

The chain is exactly a random walk of $N$ steps of length $b$. The fully stretched length, the **contour length**, is $L=Nb$.

A real chain is not freely jointed: neighbouring bonds keep fixed angles and prefer certain rotations, so nearby segments are correlated. But the correlations die out after a few bonds. Grouping consecutive bonds into longer effective segments gives units that are, to a good approximation, independent. The length of such a unit is the **Kuhn length** $b$, defined so that a chain of contour length $L$ has $N=L/b$ Kuhn segments and the same mean square size as a freely jointed chain with those values. Every flexible polymer is an ideal chain on scales larger than its Kuhn length; the chemistry only sets $b$.

## Size of the coil

**Mean square end-to-end distance.** Square $\vec R$ and average over all shapes:

$$
\langle R^2\rangle=\sum_{i=1}^N\sum_{j=1}^N\langle\vec r_i\cdot\vec r_j\rangle .
$$

For $i=j$ the term is $b^2$. For $i\neq j$ the two directions are independent and each is equally likely to point either way, so $\langle\vec r_i\cdot\vec r_j\rangle=0$. Only the $N$ diagonal terms survive:

$$
\langle R^2\rangle=Nb^2,\qquad R_\text{rms}=\sqrt{N}\,b .
$$

The coil is smaller than the stretched chain by a factor $\sqrt N$, the same law as for diffusion, where the distance travelled grows as the square root of time.

**Radius of gyration.** A coil's size can also be measured by the root mean square distance of its monomers from their centre of mass, the radius of gyration $R_g$, which is what light and neutron scattering measure. It can be written as an average over pairs of monomers, $R_g^2=\frac{1}{N^2}\sum_{i<j}\langle r_{ij}^2\rangle$, where $r_{ij}$ is the distance between monomers $i$ and $j$. The piece of chain between them is itself an ideal chain of $|i-j|$ segments, so $\langle r_{ij}^2\rangle=|i-j|\,b^2$. Summing $|i-j|$ over all pairs gives $(N^3-N)/6\approx N^3/6$, and therefore

$$
R_g^2=\frac{Nb^2}{6}=\frac{\langle R^2\rangle}{6}.
$$

## The Gaussian distribution and its free energy

$\vec R$ is a sum of $N$ independent random vectors, each with zero mean and with mean square $b^2/3$ along each axis. By the [central limit theorem](../../probability-and-statistics/probability/central-limit-theorem.md), for large $N$ each component of $\vec R$ follows a [Gaussian distribution](../../probability-and-statistics/probability/gaussian-distribution.md) with variance $Nb^2/3$. The three components are independent, so

$$
P(\vec R)=\left(\frac{3}{2\pi Nb^2}\right)^{3/2}\exp\!\left(-\frac{3R^2}{2Nb^2}\right),
$$

normalised over all of space. The probability of finding the end at a *distance* $R$ includes the area of a sphere, $4\pi R^2P(\vec R)$, which vanishes at $R=0$ and peaks at $R=\sqrt{2/3}\,\sqrt N b$.

![Left: one freely jointed chain of 300 segments drawn in two dimensions, with its end-to-end vector R and a dashed circle of radius √N b for scale. Right: histogram of the end-to-end distance of 4000 simulated three-dimensional chains of 100 segments, in units of √N b, with the Gaussian prediction as a dashed curve.](../../../figures/condensed-matter-physics/soft-matter/ideal-chain-random-walk.svg)

Now use Boltzmann's formula for [entropy](../../thermodynamics/second-law/entropy.md), $S=k_B\ln\Omega$. The number of shapes $\Omega(\vec R)$ with a given end-to-end vector is proportional to $P(\vec R)$, so

$$
S(\vec R)=S_0-\frac{3k_BR^2}{2Nb^2},
$$

where $S_0$ does not depend on $\vec R$. The ideal chain has no energy that depends on its shape, so its [Helmholtz free energy](../../thermodynamics/thermodynamic-potentials/helmholtz-free-energy.md) $F=U-TS$ is

$$
F(\vec R)=F_0+\frac{3k_BT}{2Nb^2}R^2 .
$$

Holding the ends apart takes a force $\vec f=\partial F/\partial\vec R$:

$$
\vec f=\frac{3k_BT}{Nb^2}\,\vec R .
$$

This is a [Hooke's-law spring](../../mechanics/newtonian-dynamics/spring-force.md) with constant $k=3k_BT/(Nb^2)$. It is an **entropic spring**: stretching does not strain any bond, it only reduces the number of available shapes, and the chain pulls back because disordered shapes vastly outnumber stretched ones. The spring constant is proportional to temperature, which is why a stretched rubber band, a network of such chains, contracts when heated.

The linear law holds while $R\ll Nb$. At large forces the freely jointed chain gives the mean extension $\langle x\rangle=L\left[\coth u-1/u\right]$ with $u=fb/(k_BT)$, the Langevin function; it reduces to the Hookean result for $u\ll1$ and approaches $L$ as $u\to\infty$.

## Worked example: a DNA molecule

Double-stranded DNA is stiff on short scales, with a persistence length of about $50\unit{nm}$; for a semiflexible chain the Kuhn length is twice the persistence length, so $b\approx100\unit{nm}$. Take a molecule $16\unit{\mu m}$ long at $T=298\unit{K}$.

- **Number of Kuhn segments.** $N=L/b=16\times10^{-6}/10^{-7}=160$.
- **Coil size.** $R_\text{rms}=\sqrt{160}\times0.10\unit{\mu m}=1.26\unit{\mu m}$ and $R_g=R_\text{rms}/\sqrt6=0.52\unit{\mu m}$, about thirty times smaller than the contour length.
- **Spring constant.** $k_BT=1.381\times10^{-23}\times298=4.11\times10^{-21}\unit{J}$, so $k=3\times4.11\times10^{-21}/(160\times10^{-14})=7.7\times10^{-9}\unit{N/m}$.
- **Force for $1\unit{\mu m}$ extension.** $f=kR=7.7\times10^{-15}\unit{N}$, under ten femtonewtons. The scale of entropic forces is $k_BT/b=4\times10^{-14}\unit{N}$; the extension is only $6\,\%$ of $L$, so the Gaussian law applies.

## Checks

- **Dimensions.** $k_BT$ is an energy and $Nb^2$ an area, so $3k_BT/(Nb^2)$ is in $\mathrm{J/m^2}=\mathrm{N/m}$, a spring constant.
- **Limits.** For $N=1$, $\langle R^2\rangle=b^2$, as it must be for a single rod. As $T\to0$ the entropic force vanishes; the model then says nothing, because energy terms, neglected here, take over.
- **The Gaussian fails at full stretch.** It gives a small but non-zero probability to $R>Nb$, which is impossible. This tail is irrelevant for long chains near equilibrium but matters at large forces, where the Langevin law replaces it.

## Real chains: excluded volume

Real monomers cannot overlap. In a **good solvent**, where monomers prefer contact with solvent, this **excluded volume** swells the coil. Paul Flory estimated the effect with a free energy that balances the entropic spring against the repulsion between monomers. If $v$ is the excluded volume of a monomer, the number of monomer contacts in a coil of size $R$ in three dimensions is about $N^2v/R^3$, each costing about $k_BT$:

$$
\frac{F(R)}{k_BT}\approx\frac{3R^2}{2Nb^2}+\frac{vN^2}{R^3}.
$$

Setting $\dd F/\dd R=0$ gives $R^5\propto vb^2N^3$, so $R\propto N^{3/5}$. In $d$ dimensions the same argument gives $R\propto N^{\nu}$ with $\nu=3/(d+2)$: $3/4$ in two dimensions and $1/2$ in four, which agree with the known behaviour of self-avoiding walks, and $3/5$ in three, close to it. For $N=160$ the two scaling laws differ by $160^{0.1}\approx1.7$; the actual swelling also depends on prefactors that this rough argument does not fix. In a **theta solvent**, at the theta temperature, the repulsion is cancelled by a weak attraction and the chain is ideal again.

## Common mistakes

- **"The coil is as large as the molecule is long."** Its size scales as $\sqrt N$, not $N$.
- **"Polymer elasticity comes from stretching bonds."** For a flexible chain near rest the force is entropic; its proportionality to $T$ is the signature.
- **Confusing monomer and Kuhn segment.** The random-walk formulas use the Kuhn length, which may contain several monomers.
- **Applying the ideal results to a good solvent.** Excluded volume changes the exponent; the ideal law holds in a melt or at the theta point.

## Connections

The page uses the *central limit theorem*, Boltzmann's *entropy* and the *Helmholtz free energy*. The same statistics describes diffusion and other random walks treated in [stochastic processes](../../probability-and-statistics/stochastic-processes/stochastic-processes.md). The next page, *Gels*, links many such chains into a network: its elasticity is the entropic spring of each strand, summed over the strands, and swelling a gel is a competition between this spring and the mixing free energy of chain and solvent, as in Flory's argument above.
