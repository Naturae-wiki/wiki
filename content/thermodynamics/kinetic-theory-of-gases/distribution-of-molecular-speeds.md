---
id: thermodynamics/kinetic-theory-of-gases/distribution-of-molecular-speeds
title: "Distribution of molecular speeds"
summary: "The Maxwell speed distribution and its most probable, mean and rms speeds."
prerequisites: [thermodynamics/kinetic-theory-of-gases/temperature-and-molecular-kinetic-energy]
tags: [kinetic-theory, probability, maxwell-distribution]
references:
  - title: "Maxwell–Boltzmann distribution"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Maxwell%E2%80%93Boltzmann_distribution"
    license: "CC-BY-SA-4.0"
    note: "Most probable and mean speed, cumulative distribution, and the dates of the work of Maxwell (1860) and Boltzmann (1872, 1877)."
aliases: [distribuzione delle velocità molecolari, distribuzione di Maxwell-Boltzmann]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
In a gas at rest at a fixed temperature the molecules are anything but uniform: at any instant some are nearly still and a few are racing at three times the average speed. Collisions change every individual speed billions of times per second, yet the *proportions* stay fixed. The pattern they settle into was found by James Clerk Maxwell in 1860, and derived more deeply by Ludwig Boltzmann in the 1870s. It is a lopsided hump: no molecules at zero speed, a peak, for the molecules of air, somewhat above the speed of sound, and a long, thin tail of fast molecules that matters far more than its size suggests.

## The Maxwell speed distribution

For molecules of mass $m$ at absolute temperature $T$, the fraction with speed between $v$ and $v + \dd v$ is $f(v)\,\dd v$, where

$$
f(v) = 4\pi\left(\frac{m}{2\pi k_\text{B}T}\right)^{3/2}v^2\exp\left(-\frac{mv^2}{2k_\text{B}T}\right)
$$

and $k_\text{B} = 1.381\times10^{-23}\unit{J/K}$ is Boltzmann's constant. The function $f$ is a **probability density**: it has units of $\mathrm{s/m}$, only its area over an interval is a fraction, and its total area is $\int_0^\infty f(v)\,\dd v = 1$.

The two factors compete. The exponential favours slow molecules, because high energies are improbable. The factor $v^2$ favours fast ones, because there are more *directions and components* that combine to give a large speed. Their product vanishes at both ends and peaks in between.

![Maxwell speed distribution of nitrogen at 100 K (tallest, narrowest curve), 300 K and 1000 K (lowest, broadest curve): as the temperature rises the peak moves to higher speeds and the curve broadens, while the area stays equal to 1.](../../../figures/thermodynamics/kinetic-theory-of-gases/maxwell-distribution.svg)

## Derivation

Maxwell's original argument uses only symmetry. Let $\varphi(v_x)\,\dd v_x$ be the fraction of molecules with $x$-component of velocity in $\dd v_x$. Assume that

1. the three components are statistically independent, so the density of velocity vectors is $\varphi(v_x)\varphi(v_y)\varphi(v_z)$;
2. no direction is special, so that density depends only on $v^2 = v_x^2 + v_y^2 + v_z^2$: call it $F(v^2)$.

**The form of the function.** Take the logarithm of $F(v^2) = \varphi(v_x)\varphi(v_y)\varphi(v_z)$, differentiate with respect to $v_x$, and divide by $2v_x$. With $G = \ln F$,

$$
G'(v^2) = \frac{1}{2v_x}\frac{\varphi'(v_x)}{\varphi(v_x)} .
$$

The left side is a function of $v^2$, the right side of $v_x$ alone. Changing $v_y$ alters $v^2$ but not the right side, so both must be a constant, which we call $-\alpha$. Then $\varphi'/\varphi = -2\alpha v_x$, and integrating,

$$
\varphi(v_x) = A\,e^{-\alpha v_x^2} .
$$

Each component follows a [Gaussian distribution](../../probability-and-statistics/probability/gaussian-distribution.md) centred on zero.

**The constants.** Normalization, $\int_{-\infty}^\infty\varphi\,\dd v_x = A\sqrt{\pi/\alpha} = 1$, gives $A = \sqrt{\alpha/\pi}$. The mean square of this Gaussian is $\langle v_x^2\rangle = 1/(2\alpha)$. From [temperature and molecular kinetic energy](temperature-and-molecular-kinetic-energy.md), $\langle v_x^2\rangle = \frac13\langle v^2\rangle = k_\text{B}T/m$. Hence $\alpha = m/(2k_\text{B}T)$.

**From velocity to speed.** Molecules with speed between $v$ and $v + \dd v$ have velocity vectors ending in a spherical shell of radius $v$ and volume $4\pi v^2\,\dd v$. The density is constant on the shell, so

$$
f(v) = 4\pi v^2F(v^2) = 4\pi v^2\left(\frac\alpha\pi\right)^{3/2}e^{-\alpha v^2},
$$

which is the stated formula. The first assumption, independence, is plausible rather than proved. Boltzmann's later work justified it, by studying how collisions drive any initial distribution towards this one.

## Three characteristic speeds

**Most probable speed**, at the maximum of $f$. Setting the derivative of $v^2e^{-\alpha v^2}$ to zero gives $2v - 2\alpha v^3 = 0$, so $v_\text{p}^2 = 1/\alpha$.

**Mean speed.** Using $\int_0^\infty v^3e^{-\alpha v^2}\,\dd v = 1/(2\alpha^2)$,

$$
\bar v = 4\pi\left(\frac\alpha\pi\right)^{3/2}\frac{1}{2\alpha^2} = \frac{2}{\sqrt{\pi\alpha}} .
$$

**Root-mean-square speed**, from the mean energy. Together,

$$
v_\text{p} = \sqrt{\frac{2k_\text{B}T}{m}}, \qquad \bar v = \sqrt{\frac{8k_\text{B}T}{\pi m}}, \qquad v_\text{rms} = \sqrt{\frac{3k_\text{B}T}{m}} ,
$$

always in the ratio $1 : 1.128 : 1.225$. For nitrogen at $300\unit{K}$ they are $422$, $476$ and $517\unit{m/s}$. The mean lies above the peak because the tail on the right is longer. Use $\bar v$ for rates of collision and $v_\text{rms}$ for energies.

![Left: speed distribution of nitrogen at 300 K with the most probable speed (solid line), mean speed (dashed) and rms speed (dotted); the shaded tail beyond 1000 m/s holds 1.05 % of the molecules. Right: the fraction of molecules faster than a given speed, on a logarithmic scale, at 300 K (solid) and 600 K (dashed). At 1000 m/s doubling the temperature raises the fraction from 1.05 % to 13.2 %.](../../../figures/thermodynamics/kinetic-theory-of-gases/maxwell-speeds-and-tail.svg)

## Worked example: counting nitrogen molecules

**In a band.** What fraction of nitrogen molecules at $300\unit{K}$ moves at between $500$ and $550\unit{m/s}$? In terms of $x = v/v_\text{p}$ the density is $f = \frac{4}{\sqrt\pi\,v_\text{p}}\,x^2e^{-x^2}$. At the middle of the band $x = 525/422 = 1.244$, so

$$
f = \frac{4}{\sqrt\pi\times422}\times1.548\times e^{-1.548} = 1.76\times10^{-3}\unit{s/m} .
$$

Multiplying by the width, $1.76\times10^{-3}\times50 = 0.088$: about $9\,\%$. Exact integration gives $0.0879$.

**In the tail.** Integrating $f$ by parts from $v$ to infinity gives the fraction faster than $v$,

$$
P(v) = \operatorname{erfc}(x) + \frac{2}{\sqrt\pi}\,x\,e^{-x^2}, \qquad x = \frac{v}{v_\text{p}},
$$

where $\operatorname{erfc}$ is the complementary error function. For $v = 1000\unit{m/s}$, $x = 2.37$ and $P = 1.05\,\%$. At $600\unit{K}$, $x = 1.68$ and $P = 13.2\,\%$. The mean speed has grown by a factor $1.41$, the tail by more than $12$.

This sensitivity explains why the tail controls so much. Chemical reactions that need an energy $E_a$ speed up roughly as $e^{-E_a/(k_\text{B}T)}$ (the *Arrhenius law*), and evaporation removes the fastest molecules of a liquid. It also decides which gases a planet keeps. High in the Earth's atmosphere, at about $1000\unit{K}$, the [escape velocity](../../mechanics/gravitation-and-central-forces/escape-velocity.md) is near $10.8\unit{km/s}$. For atomic hydrogen this is $2.7\,v_\text{p}$, exceeded by $0.3\,\%$ of the atoms, which steadily leak away. For atomic oxygen it is $10.6\,v_\text{p}$, and the fraction is about $10^{-48}$.

## Checks and experimental tests

- **Dimensions.** $(m/k_\text{B}T)^{3/2}$ has the dimensions of an inverse speed cubed; times $v^2$ it leaves $[L^{-1}T]$, as a density in speed must have.
- **Limits.** As $T \to 0$ the peak moves to $v = 0$ and narrows. For slow molecules $f \propto v^2$, the pure shell factor.
- **Experiment.** In 1920 Stern measured the mean speed of silver atoms leaving a hot silvered wire, from the shift of their trace when the apparatus rotated. Zartman and Ko in the early 1930s, and Miller and Kusch with high precision in 1955, let molecules escape from an oven and sorted them by speed with rotating devices. Fast molecules reach the hole more often, so the beam follows $v^3e^{-\alpha v^2}$ rather than $v^2e^{-\alpha v^2}$. With that correction theory and measurement agree.

## Common mistakes and limits

- **Reading $f(v)$ as a probability.** The chance of having *exactly* $500\unit{m/s}$ is zero; only intervals have probabilities.
- **Confusing velocity and speed.** The most probable *velocity* is zero, while the most probable *speed* is $v_\text{p}$. The shell factor makes the difference.
- **Taking $\frac12mv_\text{p}^2 = k_\text{B}T$ as the most probable energy.** Changing variable to $E = \frac12mv^2$ gives a density proportional to $\sqrt E\,e^{-E/(k_\text{B}T)}$, whose maximum is at $E = \frac12k_\text{B}T$. A density changes shape when its variable changes.

The distribution holds for a classical gas in equilibrium. It fails while the gas is being disturbed, at speeds near that of light, and at very low temperature and high density, where quantum statistics takes over.

## Connections

The mean speed found here enters the collision rate and the [mean free path](mean-free-path-of-gas-molecules.md); the average energy per component leads to [equipartition](equipartition-of-energy.md).
