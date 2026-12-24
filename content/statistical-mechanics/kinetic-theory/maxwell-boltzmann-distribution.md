---
id: statistical-mechanics/kinetic-theory/maxwell-boltzmann-distribution
title: Maxwell-Boltzmann distribution
summary: The distribution of molecular velocities in a gas at thermal equilibrium.
prerequisites: [statistical-mechanics/canonical-and-grand-canonical-ensembles/classical-ideal-gas]
tags: [statistical-mechanics, kinetic-theory, velocity-distribution, effusion]
aliases: [distribuzione di Maxwell-Boltzmann, distribuzione maxwelliana delle velocità]
references:
  - title: Maxwell–Boltzmann distribution
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Maxwell%E2%80%93Boltzmann_distribution
    license: CC-BY-SA-4.0
    note: Checked the Gaussian components, the speed density, the 1860, 1872 and 1877 dates, and the quantum and relativistic limits.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Molecules in a gas collide billions of times per second, and each collision changes their velocities. The velocity of one molecule is therefore unpredictable, but the way velocities are distributed over many molecules is not: in equilibrium it settles into one definite form that depends only on the temperature and the molecular mass. This page derives that form from the canonical ensemble, shows that it holds even when the molecules interact, and uses it to describe both the gas and a beam escaping from it. The resulting curve for speeds and its experimental tests are introduced on the page on the [distribution of molecular speeds](../../thermodynamics/kinetic-theory-of-gases/distribution-of-molecular-speeds.md).

## The idea in words

Pick one molecule and treat all the others as its heat bath. The canonical ensemble says that a state of energy $E$ has a probability proportional to $e^{-E/k_\text{B}T}$. The kinetic energy is a sum of three squares, one for each velocity component, and the exponential of a sum is a product. Each component is thus distributed independently of the other two, along the bell curve of a [Gaussian](../../probability-and-statistics/probability/gaussian-distribution.md).

The picture to keep in mind is a cloud of points in **velocity space**, a space whose axes are $v_x$, $v_y$, $v_z$ and in which every molecule is one dot. The cloud is spherical and densest at the origin. Heating the gas makes it swell; heavier molecules form a tighter cloud. The distribution of *speeds* is obtained by counting the dots in spherical shells. A shell near the origin has a small volume, so few molecules are very slow even though the cloud is densest there.

Maxwell found the distribution in 1860 by a symmetry argument. Boltzmann derived it from the mechanics of collisions in 1872 and from the counting of states in 1877.

## Precise statement

Consider a classical fluid in equilibrium at absolute temperature $T$, made of molecules of mass $m$, with no overall motion. The probability that the centre of mass of a given molecule has its velocity in the volume $\dd^3v = \dd v_x\,\dd v_y\,\dd v_z$ around $\vec v$ is $f(\vec v)\,\dd^3v$, with

$$
f(\vec v) = \left(\frac{m}{2\pi k_\text{B}T}\right)^{3/2}\exp\left(-\frac{m(v_x^2+v_y^2+v_z^2)}{2k_\text{B}T}\right)
$$

Here $k_\text{B}$ is the Boltzmann constant. The density $f$ has units $\mathrm{s^3/m^3}$. Each component is Gaussian with mean zero and standard deviation

$$
\sigma_v = \sqrt{\frac{k_\text{B}T}{m}}
$$

If the gas as a whole moves with velocity $\vec u$, replace $\vec v$ by $\vec v-\vec u$.

## Derivation from the canonical ensemble

Let $N$ molecules have positions $\vec r_i$, momenta $\vec p_i$ and total energy

$$
H = \sum_{i=1}^N\frac{\vec p_i^{\,2}}{2m} + U(\vec r_1,\dots,\vec r_N)
$$

where $U$ is the potential energy, including the forces between molecules and the effect of the walls. Set $\beta = 1/k_\text{B}T$. In the [canonical ensemble](../canonical-and-grand-canonical-ensembles/partition-function.md) the probability density in phase space is proportional to $e^{-\beta H}$, which factorizes:

$$
e^{-\beta H} = e^{-\beta U(\vec r_1,\dots,\vec r_N)}\;\prod_{i=1}^N e^{-\beta\vec p_i^{\,2}/2m}
$$

To find the distribution of the momentum of molecule 1, integrate over every other variable. The integral over all positions gives a constant, and so does the integral over each of the other momenta. What remains is proportional to $e^{-\beta\vec p_1^{\,2}/2m}$. Nothing about $U$ has survived. Substituting $\vec p_1 = m\vec v$, where the constant $m^3$ in $\dd^3p = m^3\dd^3v$ is absorbed in the normalization,

$$
f(\vec v) = C\,e^{-mv_x^2/2k_\text{B}T}\,e^{-mv_y^2/2k_\text{B}T}\,e^{-mv_z^2/2k_\text{B}T}
$$

The Gaussian integral $\int_{-\infty}^{\infty}e^{-av_x^2}\,\dd v_x = \sqrt{\pi/a}$ with $a = m/2k_\text{B}T$ gives $C(2\pi k_\text{B}T/m)^{3/2} = 1$, which fixes $C$.

Two facts come for free. The velocities of different molecules are statistically independent, and velocities are independent of positions. In a column of gas under gravity the density changes with height, but at uniform temperature the velocity distribution does not.

**From velocity to speed.** Molecules with speed between $v$ and $v+\dd v$ fill a spherical shell of volume $4\pi v^2\,\dd v$, on which $f$ is constant. The density of speeds is therefore $4\pi v^2f(v)$. It peaks at $v_\text{p} = \sqrt{2k_\text{B}T/m}$, and the mean speed is

$$
\bar v = \int_0^\infty v\;4\pi v^2f(v)\,\dd v = \sqrt{\frac{8k_\text{B}T}{\pi m}}
$$

## Molecules that hit a wall

Many experiments observe molecules that leave the gas through a small hole. They are not a fair sample. In a time $\Delta t$ a patch of area $A$ of the wall perpendicular to $x$ is reached by the molecules of velocity $\vec v$, with $v_x>0$, that lie in a slanted cylinder of volume $Av_x\Delta t$. Fast molecules are collected from further away. With $n$ molecules per unit volume, the number arriving per unit area and time is

$$
\Phi = n\int_0^\infty v_x\,\frac{e^{-v_x^2/2\sigma_v^2}}{\sqrt{2\pi}\,\sigma_v}\,\dd v_x = \frac{n\sigma_v}{\sqrt{2\pi}} = \tfrac14n\bar v
$$

The last step uses $\bar v = \sqrt{8/\pi}\,\sigma_v$. The factor $v_x = v\cos\theta$, with $\theta$ the angle from the normal, weights the speed distribution by $v$. The speeds in the escaping beam follow

$$
f_\text{beam}(v) = \frac{2v^3}{v_\text{p}^4}\,e^{-v^2/v_\text{p}^2}
$$

This holds when the hole is small compared with the [mean free path](../../thermodynamics/kinetic-theory-of-gases/mean-free-path-of-gas-molecules.md), so that molecules leave one by one (*effusion*) without disturbing the gas. The mean kinetic energy in the beam is $\tfrac12mv_\text{p}^2\int_0^\infty2x^5e^{-x^2}\,\dd x = mv_\text{p}^2 = 2k_\text{B}T$, larger than the $\tfrac32k_\text{B}T$ of the gas.

![Left: density of the velocity component along x at 300 K, a narrow Gaussian for nitrogen (solid) and a wide one for helium (dashed), both centred on zero. Right: speeds of nitrogen at 300 K in the gas (solid, mean 476 m/s) and in a beam escaping through a small hole (dashed, mean 561 m/s)](../../../figures/statistical-mechanics/kinetic-theory/velocity-and-beam-distributions.svg)

## Worked example: nitrogen at 300 K

For $\mathrm{N_2}$, $m = 4.652\times10^{-26}\unit{kg}$, so

$$
\sigma_v = \sqrt{\frac{4.142\times10^{-21}\unit J}{4.652\times10^{-26}\unit{kg}}} = 298\unit{m/s},\qquad v_\text{p} = 422\unit{m/s},\qquad \bar v = 476\unit{m/s}
$$

**One component.** The chance that $|v_x|<100\unit{m/s}$ is the Gaussian probability of lying within $100/298 = 0.335$ standard deviations, $26\%$.

**The tail.** The fraction of molecules faster than $xv_\text{p}$ is $\operatorname{erfc}(x) + \tfrac{2}{\sqrt\pi}xe^{-x^2}$, where $\operatorname{erfc}(x) = \tfrac{2}{\sqrt\pi}\int_x^\infty e^{-s^2}\dd s$ is the complementary error function. For $1000\unit{m/s}$, $x = 2.37$ and the fraction is $1.1\%$. At $600\unit K$ it is $13\%$. Doubling the temperature raises the mean speed by only $41\%$ but the number of these fast molecules by a factor of $12.5$.

**Impacts on a wall.** At $p = 101325\unit{Pa}$ the number density is $n = p/k_\text{B}T = 2.45\times10^{25}\unit{m^{-3}}$, and $\Phi = \tfrac14n\bar v = 2.9\times10^{27}\unit{m^{-2}\,s^{-1}}$: about $3\times10^{23}$ impacts per second on each square centimetre.

## Checks

**Dimensions.** $k_\text{B}T/m$ is $\mathrm{J/kg} = \mathrm{m^2/s^2}$, a velocity squared, and $f\,\dd^3v$ is a pure number.

**Equipartition.** $\tfrac12m\langle v_x^2\rangle = \tfrac12m\sigma_v^2 = \tfrac12k_\text{B}T$, as the [equipartition theorem](../canonical-and-grand-canonical-ensembles/equipartition-theorem.md) requires.

**Maxwell's symmetry argument.** Suppose only that the components are independent with the same even density $g$, and that $f$ depends on direction in no way: $f = F(v^2) = g(v_x)g(v_y)g(v_z)$. Then $\ln F$ is a sum of functions of $v_x^2$, $v_y^2$ and $v_z^2$ that depends only on the sum of the three, so it must be linear in $v^2$. This gives $f\propto e^{-av^2}$ without any mechanics; temperature enters only when $a$ is identified.

**Limit $T\to0$.** $\sigma_v\to0$ and all molecules come to rest. This is the classical answer, and it is where the classical theory breaks down.

## Common mistakes and limits

- **Confusing the most probable velocity with the most probable speed.** The density of velocity vectors is largest at $\vec v = 0$. The density of speeds vanishes there.
- **Believing that the law needs an ideal gas.** The derivation keeps the full interaction $U$. The same distribution holds in a classical liquid. It assumes equilibrium, classical mechanics, and an energy in which the momenta appear only through the kinetic terms.
- **Using the gas distribution for a beam.** Detectors that count molecules crossing a surface see the $v^3$ law, not the $v^2$ law.
- **Forgetting quantum mechanics.** The classical result for a gas needs $n\lambda_T^3\ll1$, with $\lambda_T = h/\sqrt{2\pi mk_\text{B}T}$ the thermal wavelength and $h$ the Planck constant. For the nitrogen above, $\lambda_T = 0.019\unit{nm}$ and $n\lambda_T^3 = 1.7\times10^{-7}$. For the conduction electrons in copper ($n\approx8.5\times10^{28}\unit{m^{-3}}$) it is about $7\times10^3$, and *Fermi-Dirac statistics* must be used.
- **Extrapolating to very hot, light particles.** When $k_\text{B}T$ is comparable with $mc^2$, with $c$ the speed of light, the kinetic energy is no longer $\tfrac12mv^2$.

## Connections

The page applies the [canonical ensemble](../canonical-and-grand-canonical-ensembles/partition-function.md) to the [classical ideal gas](../canonical-and-grand-canonical-ensembles/classical-ideal-gas.md) and beyond it. The distribution of *relative* velocities gives the collision rate on the page *Mean free path*. The *Boltzmann equation* describes how a gas that starts with another distribution reaches this one, and the *H-theorem* shows why it does. A heavy particle suspended in a fluid shares the same law, the starting point for *Brownian motion*.
