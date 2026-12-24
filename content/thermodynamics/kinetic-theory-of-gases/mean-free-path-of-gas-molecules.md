---
id: thermodynamics/kinetic-theory-of-gases/mean-free-path-of-gas-molecules
title: "Mean free path"
summary: "The average distance between collisions, lambda = 1/(sqrt 2 n sigma)."
prerequisites: [thermodynamics/kinetic-theory-of-gases/molecular-model-of-an-ideal-gas]
tags: [kinetic-theory, collisions, transport]
references:
  - title: "Mean free path"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Mean_free_path"
    license: "CC-BY-SA-4.0"
    note: "The factor of the square root of 2 for moving targets, and the values for air from ambient pressure to high vacuum."
aliases: [cammino libero medio]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Molecules in the air of a room fly at nearly $500\unit{m/s}$, yet a drop of perfume opened in a still corner takes a very long time to be noticed at the other end. The reason is that no molecule gets far. It flies straight for a tiny distance, hits another, sets off in a new direction, and so on, billions of times a second. The average length of one straight flight is the **mean free path**, $\lambda$. It is the length that decides how fast gases mix, how they conduct heat, why they are viscous, and when a vacuum is good enough for molecules to cross a chamber undisturbed.

## The collision cylinder

Treat the molecules as hard spheres of diameter $d$. Two of them touch when their centres are a distance $d$ apart. As a molecule advances, it therefore hits every other molecule whose *centre* lies within $d$ of its line of flight. It is as if a disc of radius $d$ swept through a gas of points. The area of the disc is the **collision cross-section**

$$
\sigma = \pi d^2 ,
$$

in square metres. For non-spherical molecules or other forces $\sigma$ is an effective target area; the same idea, applied to subatomic collisions, is described in [cross-sections](../../particle-physics/overview/cross-sections.md).

![A molecule of diameter d, starting at the left, sweeps out a band of half-width d, the section of the collision cylinder. It bounces off the five shaded molecules, whose centres (dots) lie within d of its path, and misses the white ones, whose centres lie outside the band even when their edges overlap it. The path is made of straight flights of very different lengths.](../../../figures/thermodynamics/kinetic-theory-of-gases/collision-cylinder.svg)

**Targets at rest.** While travelling a distance $s$ the molecule sweeps a volume $\sigma s$, which contains $n\sigma s$ other centres, where $n = N/V$ is the number density. That is the number of collisions, so the distance per collision is $1/(n\sigma)$.

**Targets in motion.** The other molecules move too, and the rate of collisions depends on the *relative* speed: collisions per unit time $= n\sigma\,\bar v_\text{rel}$. In equilibrium each component of a molecular velocity is a Gaussian of variance $k_\text{B}T/m$ ([distribution of speeds](distribution-of-molecular-speeds.md)). The difference of two independent Gaussian variables is again Gaussian, with twice the variance. Relative velocities therefore follow the same distribution with $k_\text{B}T/m$ doubled, and since speeds scale as the square root of that quantity, $\bar v_\text{rel} = \sqrt2\,\bar v$, where $\bar v$ is the mean speed. The collision frequency and the mean free path are

$$
\nu = \sqrt2\,n\sigma\bar v, \qquad \lambda = \frac{\bar v}{\nu} = \frac{1}{\sqrt2\,n\pi d^2} .
$$

For an ideal gas $n = p/(k_\text{B}T)$, so

$$
\lambda = \frac{k_\text{B}T}{\sqrt2\,\pi d^2p} .
$$

At fixed temperature $\lambda$ is inversely proportional to the pressure. At fixed *density* the speed cancels: faster molecules collide more often, but travel just as far between collisions.

## Free paths are not all equal

The value $\lambda$ is an average. Let $P(x)$ be the probability that a molecule flies a distance $x$ without colliding. In the next short stretch $\dd x$ it collides with probability $\dd x/\lambda$, regardless of how far it has already come, so

$$
P(x + \dd x) = P(x)\left(1 - \frac{\dd x}{\lambda}\right) \quad\Rightarrow\quad \frac{\dd P}{\dd x} = -\frac P\lambda \quad\Rightarrow\quad P(x) = e^{-x/\lambda} .
$$

Only $37\,\%$ of flights are longer than $\lambda$, and $5\,\%$ are longer than $3\lambda$. The mean is $\int_0^\infty P\,\dd x = \lambda$, as it should be, and the mean square, used below, is $\int_0^\infty2xP\,\dd x = 2\lambda^2$. (Treating the chance per unit length as the same for slow and fast molecules is a slight simplification.)

## Worked example: air and vacuum

For air at $293\unit{K}$ and $1.013\times10^5\unit{Pa}$ take $d = 0.37\unit{nm}$. Then $\sigma = 4.30\times10^{-19}\unit{m^2}$, $n = 2.50\times10^{25}\unit{m^{-3}}$ and

$$
\lambda = \frac{1}{1.414\times2.50\times10^{25}\times4.30\times10^{-19}} = 6.6\times10^{-8}\unit{m} = 66\unit{nm} .
$$

This is about $180$ molecular diameters and $19$ times the average spacing of $3.4\unit{nm}$. With $\bar v = 463\unit{m/s}$ the molecule makes $\nu = \bar v/\lambda = 7.0\times10^9$ collisions per second.

| Pressure (Pa) | Situation | $\lambda$ at $293\unit{K}$ |
|---|---|---|
| $10^5$ | atmosphere | $67\unit{nm}$ |
| $1$ | medium vacuum | $6.7\unit{mm}$ |
| $10^{-4}$ | high vacuum | $67\unit{m}$ |

In a chamber $0.10\unit{m}$ wide, $\lambda$ equals the width at $p = 0.067\unit{Pa}$. Well below that pressure molecules fly from wall to wall without meeting: this is *molecular flow*, used to deposit thin films by evaporation. The ratio of $\lambda$ to the size of the vessel is the *Knudsen number*, and a gas behaves as a continuous fluid only when it is small.

## Diffusion: a random walk

After $N_c$ collisions the displacement is a sum of flights, $\vec R = \sum_i\vec\ell_i$. If each new direction is unrelated to the last, the cross terms $\langle\vec\ell_i\cdot\vec\ell_j\rangle$ vanish, and only the squares remain:

$$
\langle R^2\rangle = N_c\langle\ell^2\rangle = 2N_c\lambda^2 .
$$

In a time $t$ there are $N_c = \bar vt/\lambda$ collisions, so $\langle R^2\rangle = 2\lambda\bar vt$. For diffusion in three dimensions $\langle R^2\rangle = 6Dt$, where $D$ is the diffusion coefficient in $\mathrm{m^2/s}$. Comparing,

$$
D \approx \tfrac13\lambda\bar v .
$$

For air this is $1.0\times10^{-5}\unit{m^2/s}$. In one second a molecule travels a zig-zag path of $463\unit{m}$ but ends up only about $\sqrt{6D\times1\unit{s}} = 8\unit{mm}$ from where it began. Since distance grows as $\sqrt t$, moving $5\unit{m}$ by diffusion alone would take $25/(6D) \approx 4\times10^5\unit{s}$, several days. Smells cross a room in minutes because the air is never perfectly still: currents carry them.

## Viscosity and heat conduction

Molecules also carry momentum and energy from where they last collided, about $\lambda$ away. Suppose that a gas flows along $x$ with speed $u(y)$. Roughly $\frac16n\bar v$ molecules cross unit area per unit time in each direction along $y$. Those from above bring momentum $m\,u(y + \lambda)$ and those from below $m\,u(y - \lambda)$. The net flow of momentum, which is a shear stress, is

$$
\tfrac16n\bar v\,m\cdot2\lambda\,\frac{\dd u}{\dd y} \quad\Rightarrow\quad \eta \approx \tfrac13\rho\lambda\bar v ,
$$

with $\eta$ the viscosity and $\rho = nm$ the density. The same argument for energy gives the [thermal conductivity](../temperature-and-heat/thermal-conduction.md) $\kappa \approx \frac13\rho c_V\lambda\bar v$, with $c_V$ the heat capacity per unit mass.

Since $\rho \propto p$ and $\lambda \propto 1/p$, **the viscosity of a gas does not depend on its pressure**. Fewer carriers each reach further. Maxwell found this prediction surprising and confirmed it by experiment. It fails when $\lambda$ becomes comparable with the apparatus. For air the estimate gives $\eta = 1.2\times10^{-5}\unit{Pa\,s}$; the measured value is $1.8\times10^{-5}\unit{Pa\,s}$. The scaling is right, but a numerical factor of order one needs a more careful theory.

## Checks and common mistakes

- **Dimensions.** $n\sigma$ is $[L^{-3}][L^2] = [L^{-1}]$, so $\lambda$ is a length; $\lambda\bar v$ is $[L^2T^{-1}]$, as a diffusion coefficient must be.
- **Limit $d \to 0$.** Point molecules never meet and $\lambda \to \infty$. The size neglected in the [ideal-gas model](molecular-model-of-an-ideal-gas.md) must be restored here.
- **Confusing $\lambda$ with the spacing.** The spacing goes as $n^{-1/3}$, the free path as $n^{-1}$.
- **Using the molecular radius for the cylinder.** Its radius is the *diameter* $d$, because both molecules have size.
- **Adding flights in a straight line.** $N_c$ flights lead to a distance of order $\lambda\sqrt{N_c}$, not $\lambda N_c$.

The formula assumes a dilute gas, $\lambda \gg d$. In a liquid a molecule is always in contact with its neighbours, and the idea of free flight no longer applies.

## Connections

The page builds on the [molecular model](molecular-model-of-an-ideal-gas.md) and uses the mean speed from the [distribution of molecular speeds](distribution-of-molecular-speeds.md). The molecular size measured through $\lambda$ also appears in the [van der Waals equation](../thermodynamic-phase-transitions/van-der-waals-equation.md).
