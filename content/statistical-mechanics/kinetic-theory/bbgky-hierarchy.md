---
id: statistical-mechanics/kinetic-theory/bbgky-hierarchy
title: BBGKY hierarchy
summary: A chain of equations for reduced distribution functions from which the Boltzmann equation is derived.
prerequisites: [statistical-mechanics/kinetic-theory/boltzmann-equation]
tags: [statistical-mechanics, kinetic-theory, bbgky-hierarchy, liouville-equation, correlations]
aliases: [gerarchia BBGKY, gerarchia di Bogoljubov-Born-Green-Kirkwood-Yvon]
references:
  - title: BBGKY hierarchy
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/BBGKY_hierarchy
    license: CC-BY-SA-4.0
    note: Checked the reduced distributions, the coupling of level s to level s+1, the dates 1935 and 1946, and the closure by molecular chaos.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The motion of $N$ molecules is governed by an exact and reversible equation, the Liouville equation. The [Boltzmann equation](boltzmann-equation.md) describes one typical molecule, is approximate, and distinguishes past from future. The BBGKY hierarchy is the bridge between them. It rewrites the Liouville equation, without loss, as a chain of equations for one molecule, for pairs, for triples and so on. It shows exactly what must be neglected to obtain a closed equation. The letters stand for Bogoliubov, Born, Green, Kirkwood and Yvon: Yvon introduced the reduced distributions in 1935, and the articles of the others appeared in 1946.

## The idea in words

To predict how one molecule moves we must know the force on it. That force depends on where its neighbours are, so we need the distribution of *pairs*. The motion of a pair is in turn disturbed by third molecules, so we need the distribution of *triples*. Each question refers to the next one up. The chain ends only at the full system of $N$ molecules.

Written this way the problem is no easier than before. The gain is that the levels have a clear physical meaning. In a dilute gas, triples close together are very rare, and the chain can be cut after the pair. In a system with weak forces of long range, the pair is almost uncorrelated, and it can be cut even earlier. Such a cut is called a **closure**.

## Precise statement

Take $N$ identical molecules of mass $m$, with positions $\vec r_i$ and velocities $\vec v_i$. The force on molecule $i$ is an external force $\vec F(\vec r_i)$ plus pair forces $\vec F_{ij}$ exerted by each other molecule $j$, which depend on $\vec r_i-\vec r_j$ only. We abbreviate $(\vec r_i,\vec v_i)$ by $i$ and $\dd^3r_i\,\dd^3v_i$ by $\dd i$.

Let $\rho(1,\dots,N,t)$ be the probability density of the whole system, normalized to $1$ and symmetric under exchange of molecules. The **reduced distribution functions** are

$$
f_s(1,\dots,s,t) = \frac{N!}{(N-s)!}\int\rho(1,\dots,N,t)\;\dd(s+1)\cdots\dd N
$$

The factor counts the ordered ways of choosing $s$ molecules. Thus $f_1$ is the distribution $f$ of the Boltzmann equation, with integral $N$, and $f_2(1,2)\,\dd1\,\dd2$ is the expected number of ordered pairs with one member in $\dd1$ and the other in $\dd2$. The unit of $f_s$ is $(\mathrm{s^3/m^6})^s$.

The **BBGKY hierarchy** is, for $s = 1,\dots,N$ (with $f_{N+1} = 0$),

$$
\left[\frac{\partial}{\partial t}+\sum_{i=1}^s\vec v_i\cdot\nabla_{\vec r_i}+\sum_{i=1}^s\frac{1}{m}\Big(\vec F(\vec r_i)+\sum_{j\ne i}^s\vec F_{ij}\Big)\cdot\nabla_{\vec v_i}\right]f_s = -\sum_{i=1}^s\frac1m\int\vec F_{i,s+1}\cdot\nabla_{\vec v_i}f_{s+1}\;\dd(s+1)
$$

The left-hand side describes $s$ molecules moving as if they were alone. The right-hand side is the effect of all the others, and it contains the next function $f_{s+1}$.

## Derivation

By [Liouville's theorem](../../mechanics/hamiltonian-mechanics/liouvilles-theorem.md), $\rho$ is constant along the motion of the whole system:

$$
\frac{\partial\rho}{\partial t}+\sum_{i=1}^N\vec v_i\cdot\nabla_{\vec r_i}\rho+\sum_{i=1}^N\frac1m\Big(\vec F(\vec r_i)+\sum_{j\ne i}\vec F_{ij}\Big)\cdot\nabla_{\vec v_i}\rho = 0
$$

Multiply by $N!/(N-s)!$ and integrate over molecules $s+1,\dots,N$, assuming that $\rho$ vanishes at large distance and large velocity. Consider the terms in groups.

1. **Terms with $i>s$.** The streaming term is a divergence in $\vec r_i$, since $\vec v_i$ does not depend on $\vec r_i$. The force term is a divergence in $\vec v_i$, since the forces do not depend on velocity. Both integrate to surface terms at infinity, which vanish.
2. **Terms with $i\le s$ and only molecules up to $s$.** The derivatives and forces do not involve the integrated variables and can be taken outside. They act on $f_s$ and give the left-hand side.
3. **Terms with $i\le s$ and $j>s$.** There are $N-s$ possible partners $j$, and by symmetry each gives the same integral as $j = s+1$. The total prefactor is $(N-s)\,N!/(N-s)! = N!/(N-s-1)!$, precisely the one in the definition of $f_{s+1}$. These terms give the right-hand side.

No approximation has been made. For $s = N$ the equation is the Liouville equation again.

## From the hierarchy to the Boltzmann equation

The first equation, for $f = f_1$, already has the left-hand side of the Boltzmann equation:

$$
\frac{\partial f}{\partial t}+\vec v_1\cdot\nabla_{\vec r_1}f+\frac{\vec F}{m}\cdot\nabla_{\vec v_1}f = -\frac1m\int\vec F_{12}\cdot\nabla_{\vec v_1}f_2(1,2,t)\;\dd2
$$

The right-hand side must become the collision integral. Let the force have a short range $d$, and let $n$ be the number density. Three steps are needed.

**1. Cut the chain.** In the equation for $f_2$ the right-hand side requires a third molecule within the range of the force. Compared with the force between 1 and 2, its effect is smaller by about $nd^3$, the number of molecules in a volume $d^3$. For $nd^3\ll1$ we drop it. Then $f_2$ is constant along the orbit of an isolated pair.

**2. Separate the scales.** A collision lasts about $d/\bar v$, with $\bar v$ the mean speed, whereas $f$ changes over a mean free time and a mean free path. During a collision we can therefore neglect $\partial f_2/\partial t$, the external force and the variation of $f_2$ with the centre of mass. With $\vec r = \vec r_1-\vec r_2$, $\vec g = \vec v_1-\vec v_2$ and $\vec F_{21} = -\vec F_{12}$, the second equation reduces to

$$
\vec g\cdot\nabla_{\vec r}f_2 = -\frac{\vec F_{12}}{m}\cdot\left(\nabla_{\vec v_1}-\nabla_{\vec v_2}\right)f_2
$$

In the first equation we may add the term with $\nabla_{\vec v_2}$, because its integral over $\vec v_2$ vanishes. The right-hand side becomes an integral of a divergence over a sphere somewhat larger than $d$, and hence a flux through its surface:

$$
\int\dd^3v_2\int\vec g\cdot\nabla_{\vec r}f_2\;\dd^3r = \int\dd^3v_2\int g\left(f_2^\text{out}-f_2^\text{in}\right)b\,\dd b\,\dd\varphi
$$

Here $b$ is the impact parameter and $\varphi$ the azimuth of the incoming line; $f_2^\text{in}$ is taken where pairs enter the sphere and $f_2^\text{out}$ where they leave it.

**3. Assume molecular chaos before the collision.** For pairs about to collide set $f_2^\text{in} = f(\vec v_1)f(\vec v_2)$. For pairs that have just collided, step 1 says that $f_2$ has the value it had at the start of the same orbit, where the velocities were $\vec v_1'$ and $\vec v_2'$, so that $f_2^\text{out} = f(\vec v_1')f(\vec v_2')$. With $b\,\dd b\,\dd\varphi = \sigma\,\dd\Omega$, where $\sigma$ is the differential cross-section and $\dd\Omega$ the solid angle, the result is

$$
C[f] = \int\dd^3v_2\int\dd\Omega\;g\,\sigma\left[f(\vec v_1')f(\vec v_2')-f(\vec v_1)f(\vec v_2)\right]
$$

the Boltzmann collision integral. The direction of time enters only in step 3: pairs are taken as independent *before* they meet, not after, as in the left panel of the figure.

![Left: relative orbits of colliding pairs, computed for a steep repulsion, inside a sphere slightly larger than the range of the force; incoming parts (solid) are taken as uncorrelated, outgoing parts (dashed) carry the correlation made by the collision. Right: positions of two trapped beads joined by a spring; the exact one-standard-deviation contour (solid ellipse) shows a correlation that the mean-field closure (dashed circle) misses](../../../figures/statistical-mechanics/kinetic-theory/pair-correlations.svg)

## Worked example: two coupled beads

A small case shows what a closure loses. Two small beads move along two parallel lines. Each is held by a trap of stiffness $k = 1.0\times10^{-6}\unit{N/m}$, and a spring of the same stiffness $k$ joins them, so that $F_{12} = -k(x_1-x_2)$. The temperature is $T = 298\unit K$, so $k_\text{B}T = 4.11\times10^{-21}\unit J$, with $k_\text{B}$ the Boltzmann constant.

**First equation.** In equilibrium the velocities are Maxwellian and independent of the positions: $f_1 = n_1(x_1)M(v_1)$ and $f_2 = n_2(x_1,x_2)M(v_1)M(v_2)$, with $M$ the Maxwell distribution of one component. Because $\dd M/\dd v = -(mv/k_\text{B}T)M$, the first equation becomes a balance of forces:

$$
k_\text{B}T\,\frac{\dd n_1}{\dd x_1} = -kx_1\,n_1+\int F_{12}\,n_2\,\dd x_2
$$

Multiplying by $x_1$, integrating by parts and dividing by the normalization gives

$$
k_\text{B}T = k\langle x_1^2\rangle+k\left(\langle x_1^2\rangle-\langle x_1x_2\rangle\right)
$$

One equation contains two unknowns, the variance and the correlation. This is the hierarchy in miniature.

**Mean-field closure.** Assume independent beads, $\langle x_1x_2\rangle = 0$. Then $\langle x_1^2\rangle = k_\text{B}T/2k$, and the typical excursion is $45\unit{nm}$.

**Exact result.** The potential energy is $\tfrac12k(x_1^2+x_2^2)+\tfrac12k(x_1-x_2)^2$. In the variables $(x_1\pm x_2)/\sqrt2$ it separates into two oscillators of stiffness $k$ and $3k$, with variances $k_\text{B}T/k$ and $k_\text{B}T/3k$. Hence

$$
\langle x_1^2\rangle = \frac12\left(1+\frac13\right)\frac{k_\text{B}T}{k} = \frac23\,\frac{k_\text{B}T}{k},\qquad \langle x_1x_2\rangle = \frac13\,\frac{k_\text{B}T}{k}
$$

The excursion is $52\unit{nm}$. The exact values satisfy the first equation: $\tfrac23+(\tfrac23-\tfrac13) = 1$. Neglecting the correlation made the variance too small by a quarter.

**Many partners.** If each of $N$ beads is joined to all others by springs of stiffness $k/(N-1)$, the same calculation gives $\langle x_1x_2\rangle = 0.053\,k_\text{B}T/k$ for $N = 10$ and $0.005\,k_\text{B}T/k$ for $N = 100$. Correlations fade as $1/N$ when each particle feels many weak forces. This is the situation in which the mean-field closure is justified.

## Checks

**Dimensions.** Integrating $f_{s+1}$ over $\dd(s+1)$ gives the unit of $f_s$. With $\vec F/m$ in $\mathrm{m/s^2}$ and $\nabla_{\vec v}$ in $\mathrm{s/m}$, every term is $f_s$ divided by a time.

**Independent molecules.** Without pair forces every right-hand side vanishes, and each molecule follows its own orbit.

**Numbers for a gas.** For argon at $298\unit K$ and $1\unit{atm}$, with $d = 0.36\unit{nm}$, a collision lasts about $d/\bar v = 0.9\unit{ps}$, while the mean free time is $180\unit{ps}$. The small parameter is $nd^3 = 1.2\times10^{-3}$. Both separations used above are well satisfied.

## Common mistakes and limits

- **Saying that the hierarchy is irreversible.** It is equivalent to the Liouville equation and just as reversible. Irreversibility enters with the closure.
- **Thinking that the hierarchy solves the problem.** Without a closure it is an unclosed set of equations. A closure is a physical assumption that needs justification.
- **Assuming independence at all times.** If $f_2 = f_1f_1$ also held for outgoing pairs, the collision integral would vanish.
- **Extending the density expansion naively.** Keeping triples, quadruples and so on does not simply give better and better corrections. Repeated collisions among the same molecules produce long-lasting correlations, and a dense fluid requires other methods.
- **Forgetting the assumption of pair forces.** Forces among three bodies would couple $f_s$ also to $f_{s+2}$.

## Connections

The hierarchy starts from the density of [phase space](../foundations/phase-space-statistics.md) and leads to the [Boltzmann equation](boltzmann-equation.md). Setting $f_2 = f_1f_1$ everywhere, for a large system with long-range forces, gives instead the [Vlasov equation](../../plasma-physics/kinetic-theory-of-plasmas/vlasov-equation.md) of plasma physics. In equilibrium the function $f_2$ contains the *pair correlation function* of liquids. The *H-theorem* shows the consequences of assuming molecular chaos.
