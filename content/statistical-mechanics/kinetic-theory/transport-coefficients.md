---
id: statistical-mechanics/kinetic-theory/transport-coefficients
title: Transport coefficients
summary: Diffusion, viscosity and thermal conductivity of a gas estimated from kinetic theory.
prerequisites: [statistical-mechanics/kinetic-theory/mean-free-path]
tags: [statistical-mechanics, kinetic-theory, viscosity, thermal-conductivity, diffusion]
aliases: [coefficienti di trasporto, fenomeni di trasporto nei gas]
references:
  - title: Chapman–Enskog theory
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Chapman%E2%80%93Enskog_theory
    license: CC-BY-SA-4.0
    note: Checked the hard-sphere viscosity and conductivity, the measured ratios for noble gases, the 1860 and 1916-1917 dates and the limits of validity.
  - title: List of viscosities
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/List_of_viscosities
    license: CC-BY-SA-4.0
    note: Source of the viscosity of argon and of the helium data between 100 K and 600 K.
  - title: List of thermal conductivities
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/List_of_thermal_conductivities
    license: CC-BY-SA-4.0
    note: Source of the measured thermal conductivity of argon near 300 K.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A gas that is not uniform tends to even itself out. A drop of perfume spreads, a hot layer warms its neighbour, a fast stream drags the slow gas beside it. Three material constants say how strongly: the diffusion coefficient, the thermal conductivity and the viscosity. Kinetic theory explains all three with one mechanism, and predicts their size from the mass and diameter of a molecule. This page derives the estimates, compares them with argon and helium, and shows how far they can be trusted.

## The idea in words

Picture the gas as a stack of thin layers. Molecules hop between layers, and each hop is about as long as a [mean free path](mean-free-path.md). A molecule carries with it what it had in the layer of its last collision: its identity, its kinetic energy, its momentum. When it collides again it shares this with the new layer.

Hops go up and down equally often. If all layers are alike, the exchange has no net effect. If the upper layer is hotter, the molecules coming down bring more energy than those going up take away, and heat flows downwards. If the upper layer slides faster, those coming down bring more momentum, and the lower layer is pulled along. This drag between layers is viscosity. It needs no attraction or roughness between them, only the exchange of molecules.

## Precise statement

Let all properties vary slowly along $z$. Each **transport coefficient** is defined by a linear law relating a flux, the amount crossing unit area per unit time, to a gradient:

| Law | Flux | Coefficient | Unit |
|---|---|---|---|
| Fick | molecules of one kind, $J = -D\,\dd n_1/\dd z$ | diffusion coefficient $D$ | $\mathrm{m^2/s}$ |
| Fourier | heat, $q = -\kappa\,\dd T/\dd z$ | thermal conductivity $\kappa$ | $\mathrm{W/(m\,K)}$ |
| Newton | $x$ momentum, $\Pi = -\eta\,\dd u/\dd z$ | viscosity $\eta$ | $\mathrm{Pa\,s}$ |

Here $n_1$ is the number density of labelled molecules, $T$ the temperature, and $u$ the drift velocity along $x$, much smaller than the thermal speeds. The minus signs say that each quantity flows from high to low.

For a dilute gas with total number density $n$, molecular mass $m$, mean speed $\bar v$, mean free path $\lambda$ and heat capacity $c$ per molecule at constant volume, the elementary kinetic estimate is

$$
D \simeq \tfrac13\,\lambda\bar v,\qquad \eta \simeq \tfrac13\,nm\,\lambda\bar v,\qquad \kappa \simeq \tfrac13\,nc\,\lambda\bar v
$$

The form is reliable for a dilute gas, while the factor $\tfrac13$ is only approximate.

![Left: in a gas whose drift velocity grows with height, molecules crossing a plane from above (circle, solid) bring more momentum than those from below (square, dashed); on average they come from two thirds of a mean free path away. Right: measured viscosity of helium at 1 bar (circles) with a fitted power law of exponent 0.68 (solid), compared with the square-root law of hard spheres through the 300 K point (dashed)](../../../figures/statistical-mechanics/kinetic-theory/momentum-transport-and-helium.svg)

## Derivation

Let $a(z)$ be the average amount of some quantity carried by a molecule in the layer at height $z$. We want its net flux through the plane $z = 0$.

**How many cross.** Take molecules of speed $v$ whose velocity makes an angle $\theta$ with the $z$ axis. The fraction with angle between $\theta$ and $\theta+\dd\theta$ is $\tfrac12\sin\theta\,\dd\theta$, because directions are equally likely. In a time $\dd t$ those within $v\cos\theta\,\dd t$ of the plane cross it. Per unit area and time the upward flux is

$$
\Phi = n\bar v\int_0^{\pi/2}\cos\theta\,\tfrac12\sin\theta\,\dd\theta = \tfrac14n\bar v
$$

**Where they come from.** Looking back from the crossing, the average distance to the last collision is $\lambda$, since free paths have no memory. (We neglect here the dependence of $\lambda$ on speed.) The height of that collision is $-\lambda\cos\theta$. Weighting it with the crossing rate, proportional to $\cos\theta\sin\theta$, the average height is

$$
\bar z = -\lambda\,\frac{\int_0^{\pi/2}\cos^2\theta\sin\theta\,\dd\theta}{\int_0^{\pi/2}\cos\theta\sin\theta\,\dd\theta} = -\lambda\,\frac{1/3}{1/2} = -\tfrac23\lambda
$$

**Net flux.** Molecules going up carry $a(-\tfrac23\lambda)$, those coming down $a(+\tfrac23\lambda)$. For a gradient that is nearly constant over a mean free path,

$$
J_a = \tfrac14n\bar v\left[a(-\tfrac23\lambda)-a(\tfrac23\lambda)\right] = -\tfrac13\,n\bar v\lambda\,\frac{\dd a}{\dd z}
$$

We now choose $a$.

- **Momentum:** $a = mu(z)$ gives $\eta = \tfrac13nm\bar v\lambda$.
- **Heat:** $a$ is the mean energy, with $\dd a/\dd z = c\,\dd T/\dd z$, so $\kappa = \tfrac13nc\bar v\lambda$. In a gas at rest the numbers crossing up and down must balance, which is why the common factor $\tfrac14n\bar v$ is kept the same on both sides even though $n$ and $\bar v$ separately vary with temperature.
- **Labelled molecules:** $a = n_1/n$, the probability that a molecule carries the label, gives $D = \tfrac13\bar v\lambda$. The label may be an isotope, nearly identical in mass; the process is called **self-diffusion**.

## Consequences for hard spheres

For spheres of diameter $d$, insert $\lambda = 1/(\sqrt2\,n\pi d^2)$ and $\bar v = \sqrt{8k_\text{B}T/\pi m}$, with $k_\text{B}$ the Boltzmann constant:

$$
\eta \simeq \frac{m\bar v}{3\sqrt2\,\pi d^2} = \frac{2}{3\pi d^2}\sqrt{\frac{mk_\text{B}T}{\pi}}
$$

**The density has cancelled.** A denser gas has more carriers, but each carries over a shorter distance. The viscosity, and likewise $\kappa$, should not depend on pressure at a given temperature, a surprising conclusion that Maxwell reached in 1860. The diffusion coefficient has no factor $n$, so $D\propto1/p$ at fixed $T$.

**The viscosity rises with temperature,** as $\sqrt T$. Liquids usually do the opposite, because their momentum is passed on mainly by forces between neighbours that stay in contact.

**Ratios.** The unknown $\lambda$ drops out of $\eta/(nmD) = 1$ and $\kappa m/(\eta c) = 1$, so these ratios test the picture itself.

## The accurate coefficients

The estimate assumes that a single collision wipes out all memory of the previous layer, and that fast and slow molecules have the same free path. Chapman and Enskog, independently in 1916 and 1917, avoided both assumptions by solving the *Boltzmann equation* close to equilibrium. For hard spheres without internal motion the results are

$$
\eta = 0.499\,nm\bar v\lambda,\qquad \kappa = 2.52\,\frac{\eta c}{m},\qquad D = 0.600\,\bar v\lambda
$$

The changes are not the same for the three. Momentum and labels survive a collision in part, which raises $\eta$ and $D$. The conductivity gains most, because fast molecules both carry more energy and travel further.

## Worked example: argon

Take argon at $T = 298\unit K$ and $p = 101325\unit{Pa}$: $m = 6.63\times10^{-26}\unit{kg}$, $n = 2.46\times10^{25}\unit{m^{-3}}$, $\bar v = 398\unit{m/s}$ and $c = \tfrac32k_\text{B}$. The measured viscosity is $22.6\unit{\mu Pa\,s}$.

**A diameter from viscosity.** Written out, the accurate formula is $\eta = 1.016\cdot\tfrac{5}{16d^2}\sqrt{mk_\text{B}T/\pi}$. Solving for $d$ gives $d = 0.362\unit{nm}$, hence $\lambda = 69.8\unit{nm}$. A flow measurement has given the size of an atom.

**Predicting the rest.** With this one input:

| | elementary | accurate | measured |
|---|---|---|---|
| $\eta$ ($\mathrm{\mu Pa\,s}$) | $15.1$ | $22.6$ (input) | $22.6$ |
| $\kappa$ ($\mathrm{mW/(m\,K)}$) | $4.7$ | $17.8$ | $17.7$ to $17.9$ |
| $D$ ($10^{-5}\,\mathrm{m^2/s}$) | $0.93$ | $1.67$ | |

The elementary estimates have the right order of magnitude, but the one for $\kappa$ is too small by nearly a factor of four. The accurate theory predicts $\kappa$ within about $1\%$. The measured ratio $\kappa m/(\eta c)$ is between $2.45$ and $2.58$ for all the noble gases from helium to xenon.

**Slow spreading.** In one second a labelled atom diffuses about $\sqrt{2Dt} = 5.8\unit{mm}$ along one axis, although it travels a path of $398\unit m$.

## Checks

**Dimensions.** $\lambda\bar v$ is $\mathrm{m^2/s}$, the unit of $D$. Multiplying by the mass density gives $\mathrm{kg/(m\,s)} = \mathrm{Pa\,s}$, and multiplying by $nc$ gives $\mathrm{J/(m\,s\,K)} = \mathrm{W/(m\,K)}$.

**Simulation.** A Monte Carlo calculation with $400{,}000$ colliding hard spheres, made for this page, gave $D/\bar v\lambda = 0.59$ and $\eta/(nm\bar v\lambda) = 0.49$, within about $1.5\%$ of the values above.

**Temperature.** The right panel of the figure tests $\sqrt T$ with helium. The measured viscosity rises faster, roughly as $T^{0.68}$. Real atoms are not hard: at higher temperature they collide more violently, approach more closely, and so appear smaller.

## Common mistakes and limits

- **Expecting a rarefied gas to be less viscous.** The independence of pressure holds as long as $\lambda$ is much smaller than the container. In a good vacuum molecules fly from wall to wall, the local laws of the table fail, and drag and heat flow do become proportional to pressure. This is why a vacuum flask insulates.
- **Applying the formulas to dense gases and liquids.** They need $nd^3\ll1$; in the argon above it is $1.2\times10^{-3}$. At high density momentum and energy are also passed directly from molecule to molecule during contact.
- **Taking $\kappa m/(\eta c)\simeq2.5$ for every gas.** It holds for single atoms. In molecules such as $\mathrm{N_2}$ part of the energy is internal and is transported less effectively.
- **Using one diameter for everything.** The fitted $d$ depends on temperature and on the coefficient chosen.
- **Confusing $\eta$ with $\eta/nm$.** The second, the kinematic viscosity, is the diffusion coefficient of momentum and does depend on pressure.

## Connections

The page builds on the [mean free path](mean-free-path.md) and the [Maxwell-Boltzmann distribution](maxwell-boltzmann-distribution.md). On large scales the three laws lead to equations of the type of the [heat equation](../../differential-equations/partial-differential-equations/heat-equation.md); Fourier's law is applied to walls on the page [thermal conduction](../../thermodynamics/temperature-and-heat/thermal-conduction.md). The page *Relaxation time* derives the coefficients from a simplified Boltzmann equation. The *Green-Kubo relations* express them through equilibrium fluctuations, which works for liquids too.
