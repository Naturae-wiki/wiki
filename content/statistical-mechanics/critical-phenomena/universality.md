---
id: statistical-mechanics/critical-phenomena/universality
title: Universality
summary: Different systems share the same critical exponents when they have the same symmetry and dimensionality.
prerequisites: [statistical-mechanics/critical-phenomena/scaling-hypothesis]
tags: [statistical-mechanics, universality, critical-exponents, lattice-gas, symmetry]
aliases: [universalità, classi di universalità]
references:
  - title: Universality class
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Universality_class
    license: CC-BY-SA-4.0
    note: Source of the exponents of the three-dimensional Ising, XY and Heisenberg classes in the table.
  - title: Universality (dynamical systems)
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Universality_(dynamical_systems)
    license: CC-BY-SA-4.0
    note: Checked the general meaning of universality, and the roles of relevant and irrelevant terms in the renormalization-group explanation.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Water at $647\unit K$ and a uniaxial magnet at a few tens of kelvin have different atoms, different forces and different critical temperatures. Yet the density difference between liquid and vapour vanishes with the same power of the temperature distance as the magnetization does. This agreement is called universality. Because of it, a very simple model can predict measured numbers of a complicated substance with high accuracy, provided the right questions are asked.

## The idea in words

Near a continuous transition the correlation length $\xi$ becomes enormous. Fluctuations then involve regions containing millions of atoms. A region of that size does not remember whether its atoms sit on a square or a triangular grid, or how the force between two of them varies over a fraction of a nanometre. Those details are averaged away.

What survives averaging are the features that every scale shares: the number of space dimensions, and the kind of quantity that is ordering. An order parameter that can only be positive or negative behaves differently from an arrow that can point anywhere in a plane, however large the region is.

Think of the sum of many independent random numbers. Its distribution approaches a Gaussian, whatever the distribution of each term, as stated by the [central limit theorem](../../probability-and-statistics/probability/central-limit-theorem.md). Critical universality has the same flavour, but the variables are strongly correlated and the limiting laws are not Gaussian below four dimensions.

## Precise statement

Two systems belong to the same **universality class** if they share

1. the space dimension $d$;
2. the symmetry of the order parameter, for example the number $n$ of its components when all directions are equivalent;
3. the range of the interactions, short or long. Forces that decay fast enough with distance all count as short.

Systems in the same class have the same critical exponents. They also share scaling functions, apart from the units on the axes. In the notation of the [scaling](scaling-hypothesis.md) page, with $t$ the reduced temperature, $h$ the field and $\Delta=\beta\delta$, the magnetization of system $A$ is

$$
m=B_A|t|^\beta\,\tilde M_\pm\!\left(\frac{C_A\,h}{|t|^{\Delta}}\right)
$$

The function $\tilde M_\pm$ and the exponents are **universal**. The two constants $B_A$ (a pure number) and $C_A$ (an inverse energy, if $h$ is in joules) depend on the system and are called **metric factors**. They are not universal, and neither is $T_\text{c}$.

Combinations in which the metric factors cancel are universal too. The susceptibility $\chi=\partial m/\partial h$ is $B_AC_A|t|^{-\gamma}\tilde M_\pm'(0)$, with $\gamma=\Delta-\beta$. The ratio of its amplitudes above and below $T_\text{c}$ is therefore $\tilde M_+'(0)/\tilde M_-'(0)$, with no reference to the system.

## Where it comes from: the Landau level

A full explanation needs the *renormalization group*. A simplified version is already visible in [Landau theory](landau-theory.md). Any system with a one-component order parameter and the symmetry $m\to-m$ has, close to $T_\text{c}$, the equation of state

$$
aT_\text{c}\,t\,m+bm^3=h
$$

with $a,b>0$. All microscopic physics is hidden in $a$, $b$ and $T_\text{c}$. Now set

$$
m=\sqrt{\frac{aT_\text{c}}{b}}\;|t|^{1/2}\,\mu,\qquad h=\sqrt{\frac{(aT_\text{c})^3}{b}}\;|t|^{3/2}\,x
$$

Each of the three terms contains the same factor $\sqrt{(aT_\text{c})^3/b}\,|t|^{3/2}$. Dividing by it leaves

$$
\pm\mu+\mu^3=x
$$

with the sign of $t$. No constant of the material is left. The metric factors are $B_A=\sqrt{aT_\text{c}/b}$ and $C_A=\sqrt{b/(aT_\text{c})^3}$. For $x\to0$ the susceptibility $\dd\mu/\dd x=1/(\pm1+3\mu^2)$ equals $1$ above $T_\text{c}$ and $1/(-1+3)=\tfrac12$ below, so the amplitude ratio is $2$ for every such system.

The exponents of this argument are wrong below four dimensions, because it ignores fluctuations. Its structure survives: symmetry fixes the form, and the material enters only through a few scale factors.

## Why a fluid is like a magnet

The link between a fluid and the [Ising model](ising-model.md) can be made exact in a simple model, the **lattice gas**. Divide space into cells. Cell $i$ is empty ($n_i=0$) or holds one molecule ($n_i=1$). Neighbouring occupied cells attract with energy $-\varepsilon$, with $\varepsilon>0$. At chemical potential $\mu_\text{c}$, the *grand canonical* weight $e^{-(E-\mu_\text{c}N)/k_\text{B}T}$ of a configuration with $N$ molecules contains

$$
E-\mu_\text{c}N=-\varepsilon\sum_{\langle ij\rangle}n_in_j-\mu_\text{c}\sum_in_i
$$

Write $n_i=(1+s_i)/2$ with $s_i=\pm1$. The product is $n_in_j=\tfrac14(1+s_i+s_j+s_is_j)$, and each cell belongs to $z$ neighbouring pairs, so

$$
E-\mu_\text{c}N=-\frac\varepsilon4\sum_{\langle ij\rangle}s_is_j-\left(\frac{\mu_\text{c}}2+\frac{z\varepsilon}4\right)\sum_is_i+\text{const}
$$

This is the Ising energy with $J=\varepsilon/4$ and $h=\mu_\text{c}/2+z\varepsilon/4$. Up spins are molecules, and the density in molecules per cell is $\rho=(1+m)/2$. The coexisting liquid and vapour are the two magnetized states at $h=0$, and $\rho_\text{liq}-\rho_\text{vap}=m_0$, the spontaneous magnetization.

A real fluid has no cells, and its liquid and vapour are not exact mirror images. Universality is the claim that these differences do not affect the leading critical behaviour. Precise experiments on fluids are consistent with Ising exponents.

## The main classes in three dimensions

| Class | Order parameter | Examples | $\beta$ | $\gamma$ | $\nu$ | $\alpha$ |
|---|---|---|---|---|---|---|
| Ising | one number, $\pm$ | liquid-vapour point, uniaxial magnets, demixing of liquids | 0.3264 | 1.2371 | 0.6300 | 0.110 |
| XY | arrow in a plane | superfluid helium-4, easy-plane magnets | 0.3487 | 1.3179 | 0.6718 | −0.015 |
| Heisenberg | arrow in space | isotropic magnets | 0.3689 | 1.3960 | 0.7112 | −0.134 |

The values are theoretical, for short-range forces. The differences between classes are small, which is why precise measurements were needed to separate them. Changing the dimension has a much larger effect: for the Ising class in two dimensions $\beta=\tfrac18$ and $\gamma=\tfrac74$.

## Worked example: three lattices

The spontaneous magnetization of the two-dimensional Ising model is known exactly on several lattices. Let $w=e^{-2J/k_\text{B}T}$ and $u=w^2$:

- honeycomb (3 neighbours): $m^8=1-\dfrac{16w^3(1+w^3)}{(1-w)^3(1-w^2)^3}$
- square (4 neighbours): $m^8=1-\sinh^{-4}(2J/k_\text{B}T)$
- triangular (6 neighbours): $m^8=1-\dfrac{16u^3}{(1+3u)(1-u)^3}$

The formulas look unrelated. Evaluate them at two distances from their own critical points:

| Lattice | $k_\text{B}T_\text{c}/J$ | $m$ at $t=-0.01$ | $m$ at $t=-0.001$ | slope |
|---|---|---|---|---|
| honeycomb | 1.519 | 0.7026 | 0.5283 | 0.1238 |
| square | 2.269 | 0.6859 | 0.5154 | 0.1241 |
| triangular | 3.641 | 0.6754 | 0.5073 | 0.1243 |

The slope is $\log_{10}$ of the ratio of the two magnetizations. The critical temperatures differ by a factor of $2.4$, while all slopes are within one per cent of $\tfrac18$ and tend to it as $t\to0$. The metric factors $B=1.253$, $1.222$ and $1.203$ are different, as they are allowed to be. Mean-field theory, which corresponds to another class, gives a line of slope $\tfrac12$.

![Left: exact magnetization of the two-dimensional Ising model on the honeycomb (dotted), square (dashed) and triangular (solid) lattices, vanishing at three different temperatures. Right: on logarithmic axes against the distance from the transition the three curves become parallel lines of slope 1/8, while mean field (dash-dotted) has slope 1/2](../../../figures/statistical-mechanics/critical-phenomena/universality-three-lattices.svg)

**A prediction for a fluid.** Xenon has its critical point near $290\unit K$. When it is brought from $2.9\unit K$ to $0.029\unit K$ below, $|t|$ falls by a factor of $100$. The Ising value predicts that $\rho_\text{liq}-\rho_\text{vap}$ falls by $100^{0.3264}=4.5$. Mean-field theory, and with it the [van der Waals equation](../../thermodynamics/thermodynamic-phase-transitions/van-der-waals-equation.md), would predict a factor of $10$.

## Checks

**Limits of the formulas.** At low temperature the most common excitation is a single reversed spin, which breaks as many bonds as it has neighbours. This gives $m\approx1-2w^3$, $1-2w^4$ and $1-2w^6$ on the three lattices, and the exact expressions reproduce these terms.

**Amplitude ratio.** For the square-lattice Ising model the ratio of susceptibility amplitudes is about $37.7$, far from the Landau value $2$. Universal numbers do depend on the class.

**High dimension.** For $d>4$ all classes with short-range forces and a quartic Landau term share the mean-field exponents.

## Common mistakes

- **Believing that everything is universal.** Critical temperatures and separate amplitudes are not. Neither is behaviour far from $T_\text{c}$.
- **Confusing universality with the [law of corresponding states](../../thermodynamics/thermodynamic-phase-transitions/law-of-corresponding-states.md).** That law compares similar fluids over a wide range of temperature and lets even the reduced amplitudes agree, approximately. Universality joins very different systems, but only asymptotically close to the critical point.
- **Counting the dimension of the arrow as that of space.** A thin film can have $d=2$ and $n=3$. The two numbers are independent.
- **Overlooking weak anisotropy.** A nearly isotropic magnet shows Heisenberg exponents at moderate $|t|$ and those of a lower symmetry very close to $T_\text{c}$. This change is called **crossover**.
- **Applying it to first-order transitions.** There $\xi$ stays finite, so microscopic details are never averaged out.

## Connections

Universality completes the [scaling hypothesis](scaling-hypothesis.md): scaling reduces a system to two exponents and a pair of functions, and universality says that whole families have the same ones. The *renormalization group* explains why, by showing that differences between members of a class shrink under a change of scale. The *O(n) models* are the standard representatives of the classes in the table.
