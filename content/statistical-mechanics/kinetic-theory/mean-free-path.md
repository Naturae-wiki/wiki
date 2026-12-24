---
id: statistical-mechanics/kinetic-theory/mean-free-path
title: Mean free path
summary: The average distance a molecule travels between collisions.
prerequisites: [statistical-mechanics/kinetic-theory/maxwell-boltzmann-distribution]
tags: [statistical-mechanics, kinetic-theory, collisions, cross-section, knudsen-number]
aliases: [cammino libero medio, libero cammino medio]
references:
  - title: Mean free path
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Mean_free_path
    license: CC-BY-SA-4.0
    note: "Checked the definition, the exponential attenuation law, the factor sqrt(2), the range 64-68 nm for ambient air and the vacuum ranges."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Molecules of air move at several hundred metres per second, yet a smell takes a long time to cross a room. The reason is that each molecule changes direction every few tens of nanometres. The average length of these straight segments, the mean free path, decides how fast a gas mixes, conducts heat and transmits friction, and whether it behaves as a fluid at all. The thermodynamics page on the [mean free path](../../thermodynamics/kinetic-theory-of-gases/mean-free-path-of-gas-molecules.md) gives the basic estimate. Here we treat collisions as random events: we derive how free paths are distributed, prove the factor $\sqrt2$ from the Maxwell-Boltzmann distribution, and see how the result depends on speed and on the kind of molecule.

## The idea in words

Imagine walking blindfolded through a sparse forest. The chance of hitting a tree in the next step depends on how many trees there are and how wide they are, but not on how far you have already walked. A process without memory of this kind leads to an exponential distribution: short walks are common, long ones are rare, and there is no typical "end".

In a gas the trees move too. A molecule at rest would still be hit. What counts is therefore the *relative* speed of the two partners, which on average exceeds the speed of either. Collisions are more frequent than the picture of fixed targets suggests, and the mean free path is shorter.

## Precise statement

Let $n$ be the number of molecules per unit volume and $\sigma$ the total collision [cross-section](../../particle-physics/overview/cross-sections.md): two molecules collide if the line of their relative motion passes through an area $\sigma$ around the target. For hard spheres of diameter $d$, contact occurs when the centres are a distance $d$ apart, so $\sigma = \pi d^2$. Here $n$ is in $\mathrm{m^{-3}}$ and $\sigma$ in $\mathrm{m^2}$.

The **mean free path** $\lambda$ is the total distance travelled by the molecules divided by the number of free flights. If $\bar v$ is the mean speed and $\nu$ the mean number of collisions a molecule makes per unit time (the **collision rate**),

$$
\lambda = \frac{\bar v}{\nu}
$$

For a dilute gas of identical hard spheres in equilibrium at temperature $T$ and pressure $p$,

$$
\nu = \sqrt2\,n\sigma\bar v,\qquad \lambda = \frac{1}{\sqrt2\,n\sigma} = \frac{k_\text{B}T}{\sqrt2\,\pi d^2p}
$$

with $k_\text{B}$ the Boltzmann constant. The **mean free time** is $\tau = 1/\nu = \lambda/\bar v$.

## The distribution of free paths

Consider first a fast particle among targets at rest. In a step $\dd x$ it sweeps a volume $\sigma\,\dd x$, which contains a target with probability $n\sigma\,\dd x$. Let $P(x)$ be the probability of travelling a distance $x$ without a collision. To survive to $x+\dd x$ the particle must survive to $x$ and then avoid a collision in $\dd x$. In a dilute gas with uncorrelated targets the two events are independent:

$$
P(x+\dd x) = P(x)\,(1-n\sigma\,\dd x)\quad\Rightarrow\quad \frac{\dd P}{\dd x} = -n\sigma P\quad\Rightarrow\quad P(x) = e^{-n\sigma x}
$$

using $P(0) = 1$. The probability that the first collision falls between $x$ and $x+\dd x$ is $-\dd P = n\sigma e^{-n\sigma x}\,\dd x$, and the mean distance is

$$
\langle x\rangle = \int_0^\infty x\,n\sigma e^{-n\sigma x}\,\dd x = \frac{1}{n\sigma}
$$

The same argument with time in place of distance applies to a molecule of fixed speed in a gas whose other molecules move. Its free paths are exponential, $P(x) = e^{-x/\lambda(v)}$, with a mean $\lambda(v)$ that depends on its speed. In the figure on the left, $37\%$ of the paths exceed the mean and half of them are shorter than $\lambda\ln2 = 0.69\lambda$.

![Left: the probability of travelling a distance x without a collision falls exponentially, to 1/2 at 0.693 mean free paths, 0.368 at one and 0.050 at three. Right: the mean free path of a hard sphere rises with its speed (solid), crosses the overall mean near the peak of the speed distribution (dash-dotted) and tends to √2 times it (dashed) for very fast molecules](../../../figures/statistical-mechanics/kinetic-theory/free-path-statistics.svg)

## Where the factor √2 comes from

A molecule with velocity $\vec v$ meets partners of velocity $\vec v_1$ at the rate $n\sigma|\vec v-\vec v_1|$, because in time $\dd t$ the relative motion sweeps a volume $\sigma|\vec v-\vec v_1|\,\dd t$. Averaging over both velocities, $\nu = n\sigma\langle g\rangle$ with $\vec g = \vec v-\vec v_1$.

By the [Maxwell-Boltzmann distribution](maxwell-boltzmann-distribution.md) each component of $\vec v$ and $\vec v_1$ is an independent Gaussian of variance $k_\text{B}T/m$, where $m$ is the molecular mass. The difference of two independent Gaussians is Gaussian, and the variances add:

$$
\langle g_x^2\rangle = \langle v_x^2\rangle + \langle v_{1x}^2\rangle = \frac{2k_\text{B}T}{m}
$$

The relative velocity is thus distributed like the velocity of a molecule at temperature $2T$. Since the mean speed is $\bar v = \sqrt{8k_\text{B}T/\pi m}$, the mean relative speed is

$$
\langle g\rangle = \sqrt{\frac{8k_\text{B}(2T)}{\pi m}} = \sqrt2\,\bar v
$$

This proves $\nu = \sqrt2\,n\sigma\bar v$.

**Dependence on speed.** Keeping $\vec v$ fixed and averaging only over the partner gives, with $s = v/v_\text{p}$ and $v_\text{p} = \sqrt{2k_\text{B}T/m}$ the most probable speed,

$$
\nu(v) = n\sigma v_\text{p}\left[\frac{e^{-s^2}}{\sqrt\pi} + \Big(s+\frac{1}{2s}\Big)\operatorname{erf}(s)\right],\qquad \lambda(v) = \frac{v}{\nu(v)}
$$

where $\operatorname{erf}(s) = \tfrac{2}{\sqrt\pi}\int_0^se^{-y^2}\,\dd y$ is the error function. For $s\gg1$ the partners are effectively at rest and $\lambda(v)\to1/(n\sigma)$. For $s\to0$ the rate stays finite, because others hit the slow molecule, so $\lambda(v)\to0$.

**Mixtures.** For a molecule of type $a$ among molecules of type $b$ the variance of $g_x$ is $k_\text{B}T(1/m_a+1/m_b)$. The mean relative speed is then $\bar v_a\sqrt{1+m_a/m_b}$, and

$$
\frac{1}{\lambda_a} = \sum_bn_b\,\sigma_{ab}\sqrt{1+\frac{m_a}{m_b}},\qquad \sigma_{ab} = \frac{\pi(d_a+d_b)^2}{4}
$$

Equal masses give back $\sqrt2$. For a light, fast particle such as an electron in a gas the square root tends to $1$, the case of fixed targets.

## Worked example: nitrogen

Take $T = 300\unit K$, $p = 101325\unit{Pa}$ and an effective diameter $d = 0.37\unit{nm}$.

- $n = p/k_\text{B}T = 2.45\times10^{25}\unit{m^{-3}}$ and $\sigma = \pi d^2 = 4.30\times10^{-19}\unit{m^2}$.
- $\lambda = 1/(\sqrt2\times2.45\times10^{25}\times4.30\times10^{-19})\unit m = 6.7\times10^{-8}\unit m = 67\unit{nm}$.
- With $\bar v = 476\unit{m/s}$, $\nu = 7.1\times10^9\unit{s^{-1}}$ and $\tau = 0.14\unit{ns}$.

Three lengths are well separated: the diameter $0.37\unit{nm}$, the mean spacing $n^{-1/3} = 3.4\unit{nm}$ and the mean free path $67\unit{nm}$. That separation is what "dilute" means, and it justifies treating collisions as isolated events between pairs.

**Vacuum.** At fixed temperature $\lambda\propto1/p$. It is $0.068\unit{mm}$ at $100\unit{Pa}$ and $68\unit m$ at $10^{-4}\unit{Pa}$. The ratio $\mathrm{Kn} = \lambda/L$ to the size $L$ of the container is the **Knudsen number**. For $\mathrm{Kn}\ll1$ the gas flows as a continuous fluid; for $\mathrm{Kn}\gg1$ molecules cross from wall to wall and collisions among them hardly matter.

## Checks

**Dimensions.** $n\sigma$ is $\mathrm{m^{-3}\,m^2} = \mathrm{m^{-1}}$, so $\lambda$ is a length.

**Consistency.** Averaging $\nu(v)$ numerically over the Maxwell distribution gives $1.5958\,n\sigma v_\text{p}$. This equals $\sqrt2\,n\sigma\bar v$, since $\bar v = 2v_\text{p}/\sqrt\pi$.

**Limits.** $\lambda\to\infty$ as $n\to0$ or $d\to0$: point particles never collide, and an ideal gas in the strictest sense has no mean free path.

## Common mistakes and limits

- **Equating the mean free path with the distance between molecules.** For the nitrogen above it is about twenty times larger. The spacing scales as $n^{-1/3}$, the free path as $n^{-1}$.
- **Thinking a collision becomes "due".** For a molecule of given speed, the expected distance to the next collision is always $\lambda(v)$, however far it has already gone.
- **Mixing up averages.** Averaging $\lambda(v)$ over the speed distribution gives $0.677/(n\sigma)$ instead of $\bar v/\nu = 0.707/(n\sigma)$. Both are used, so the definition must be stated.
- **Taking $d$ as a fixed property.** Real molecules attract at long range and are soft at short range, so $\sigma$ depends on the relative speed and on what is measured. An effective diameter fitted to viscosity data differs slightly from one fitted to other data.
- **Applying the formula to dense fluids.** When $nd^3$ is not small (here it is $1.2\times10^{-3}$), positions are correlated and the argument fails. In a liquid a molecule is always in contact with its neighbours.

## Connections

The page rests on the [Maxwell-Boltzmann distribution](maxwell-boltzmann-distribution.md). The mean free path is the basic ingredient of *Transport coefficients*, where diffusion, viscosity and thermal conductivity are estimated as fluxes carried over a distance $\lambda$. The *Boltzmann equation* replaces the single number $\lambda$ by a full description of how collisions change the velocities, with $\tau$ as its natural unit of time.
