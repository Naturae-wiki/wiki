---
id: astrophysics/interstellar-medium-and-star-formation/jeans-instability
title: Jeans instability
summary: The criterion for gravitational collapse of a gas cloud when self-gravity overcomes thermal pressure.
prerequisites: [astrophysics/interstellar-medium-and-star-formation/molecular-clouds]
tags: [astrophysics, star-formation, jeans-mass, jeans-length, gravitational-instability, fragmentation]
aliases: [instabilità di Jeans, massa di Jeans, lunghezza di Jeans]
references:
  - title: Jeans instability
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Jeans_instability
    license: CC-BY-SA-4.0
    note: Checked the history (Newton to Bentley, Jeans 1902), the swindle and its justification by cosmic expansion, the crossing-time meaning of the Jeans length, and fragmentation below a critical index.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The air in a room has gravity too, and yet it does not fall together into a ball. A cold cloud in space does. What makes the difference? Squeeze a region of gas a little, and two effects compete. The pressure rises and tries to push the gas out again, as in a sound wave. The extra mass attracts its surroundings and tries to pull more gas in. Pressure forces act quickly over short distances, because sound has little way to go. Gravity gains with size, because a bigger region contains more mass. So there is a critical size: smaller disturbances bounce back and travel off as sound, larger ones grow without limit. This is the **Jeans instability**, and the critical size and mass are the **Jeans length** and the **Jeans mass**.

## A race between sound and free fall

A quick estimate already gives the answer. Pressure can restore balance in a region of size $\lambda$ in the time sound takes to cross it, $\lambda/c_s$, where $c_s$ is the speed of sound in $\mathrm{m/s}$. Gravity needs about the free-fall time, $1/\sqrt{G\rho}$, where $\rho$ is the density in $\mathrm{kg/m^3}$ and $G = 6.674\times10^{-11}\unit{m^3\,kg^{-1}\,s^{-2}}$. Collapse wins if

$$
\frac{\lambda}{c_s}\gtrsim\frac{1}{\sqrt{G\rho}}\quad\Longrightarrow\quad\lambda\gtrsim\frac{c_s}{\sqrt{G\rho}} .
$$

The news that the middle has been squeezed must reach the edge before the edge has fallen in. In a large cloud it arrives too late.

## The dispersion relation

James Jeans did the calculation properly in 1902. Take gas at rest, of uniform density $\rho_0$ and uniform temperature, without rotation, turbulence or magnetic field. Let $\vec v$ be the velocity, $P$ the pressure and $\phi$ the gravitational potential. The gas obeys three equations: conservation of mass, Newton's second law per unit mass (the Euler equation) and Poisson's equation, the local form of [Gauss's law for gravity](../../mechanics/gravitation-and-central-forces/gausss-law-for-gravity.md):

$$
\frac{\partial\rho}{\partial t}+\nabla\cdot(\rho\vec v) = 0,\qquad
\frac{\partial\vec v}{\partial t}+(\vec v\cdot\nabla)\vec v = -\frac{\nabla P}{\rho}-\nabla\phi,\qquad
\nabla^2\phi = 4\pi G\rho .
$$

Now disturb the gas slightly: $\rho = \rho_0+\rho_1$, $\phi = \phi_0+\phi_1$, with $\rho_1\ll\rho_0$ and $\vec v$ small. The pressure changes by $P_1 = c_s^2\rho_1$, which defines the speed of sound. Keep only terms of first order in small quantities, which removes $(\vec v\cdot\nabla)\vec v$ and $\rho_1\vec v$:

$$
\frac{\partial\rho_1}{\partial t}+\rho_0\nabla\cdot\vec v = 0,\qquad
\frac{\partial\vec v}{\partial t} = -\frac{c_s^2}{\rho_0}\nabla\rho_1-\nabla\phi_1,\qquad
\nabla^2\phi_1 = 4\pi G\rho_1 .
$$

Differentiate the first with respect to time and insert the divergence of the second:

$$
\frac{\partial^2\rho_1}{\partial t^2} = -\rho_0\nabla\cdot\frac{\partial\vec v}{\partial t}
= c_s^2\nabla^2\rho_1+\rho_0\nabla^2\phi_1
= c_s^2\nabla^2\rho_1+4\pi G\rho_0\,\rho_1 .
$$

Without the last term this is the wave equation for sound. Try a plane wave $\rho_1\propto e^{i(\vec k\cdot\vec r-\omega t)}$, of wavenumber $k = 2\pi/\lambda$ and angular frequency $\omega$. Each time derivative gives $-i\omega$ and $\nabla^2$ gives $-k^2$, so

$$
\omega^2 = c_s^2k^2-4\pi G\rho_0 .
$$

The sign of the right side decides everything. It vanishes at the **Jeans wavenumber** $k_J = \sqrt{4\pi G\rho_0}/c_s$, that is, at the wavelength

$$
\lambda_J = \frac{2\pi}{k_J} = c_s\sqrt{\frac{\pi}{G\rho_0}} .
$$

- For $\lambda<\lambda_J$, $\omega$ is real: a sound wave, slowed by gravity.
- For $\lambda>\lambda_J$, $\omega = \pm i\Gamma$ with $\Gamma = \sqrt{4\pi G\rho_0-c_s^2k^2}$. The disturbance contains a part $e^{+\Gamma t}$, which grows exponentially.

The estimate was right except for a factor $\sqrt\pi$. The fastest growth is at the longest wavelengths, where $\Gamma\to\sqrt{4\pi G\rho_0}$.

![Left: squared frequency of a disturbance against its wavenumber in units of the Jeans value. Gravity lowers the parabola of pure sound (dashed) by a constant, and in the shaded region the squared frequency is negative, so the disturbance grows. Right: Jeans mass during a collapse. While the gas cools freely at 10 K it falls as the density rises (dashed), so ever smaller pieces can collapse. When heat is trapped it rises again (solid); the dot marks the smallest value, about 0.005 solar masses](../../../figures/astrophysics/interstellar-medium-and-star-formation/jeans-dispersion-and-mass.svg)

## The Jeans mass

The **Jeans mass** is the mass in a sphere whose *diameter* is $\lambda_J$:

$$
M_J = \frac43\pi\left(\frac{\lambda_J}{2}\right)^3\rho_0 = \frac{\pi^{5/2}}{6}\,\frac{c_s^3}{G^{3/2}\rho_0^{1/2}}
\approx2.9\,\frac{c_s^3}{G^{3/2}\rho_0^{1/2}} .
$$

For gas that stays at one temperature, $c_s = \sqrt{k_BT/(\mu m_\mathrm H)}$, where $m_\mathrm H$ is the mass of a hydrogen atom and $\mu$ the mean mass per particle in that unit ($\mu = 2.33$ in molecular gas with helium). So $M_J\propto T^{3/2}\rho^{-1/2}$. Cold and dense gas collapses in small pieces, warm and thin gas only in huge ones.

**A second route: energy.** Consider an isolated uniform sphere of mass $M$ and radius $R$. By the virial theorem it contracts if the size of its gravitational energy exceeds twice its thermal energy, $\tfrac35GM^2/R>2\cdot\tfrac32Mc_s^2$, that is, if $M>5c_s^2R/G$. Eliminating $M = \tfrac43\pi R^3\rho$ gives

$$
R>\sqrt{\frac{15}{4\pi}}\,\frac{c_s}{\sqrt{G\rho}}\approx1.09\,\frac{c_s}{\sqrt{G\rho}} .
$$

The scaling is the same, and the corresponding mass is $1.9\,M_J$. Different definitions differ by such factors, and none is "the" exact limit of a real cloud. For a sphere of gas at one temperature, in equilibrium and squeezed by outside pressure, the exact greatest stable mass is $1.18\,c_s^4/(G^{3/2}P_\text{ext}^{1/2})$, the *Bonnor–Ebert mass*. With $P_\text{ext} = \rho c_s^2$ at the edge it is $0.40\,M_J$, where $M_J$ is computed with the edge density.

## Worked example: a dense core

Take molecular gas at $T = 10\unit K$ with $10^4$ hydrogen molecules per $\mathrm{cm^3}$. Then

$$
c_s = \sqrt{\frac{1.381\times10^{-23}\times10}{2.33\times1.674\times10^{-27}}}\unit{m/s} = 188\unit{m/s},\qquad
\rho = 2.8\,m_\mathrm H\times10^{10}\unit{m^{-3}} = 4.7\times10^{-17}\unit{kg/m^3},
$$

$$
\lambda_J = 188\unit{m/s}\times\sqrt{\frac{\pi}{6.674\times10^{-11}\times4.7\times10^{-17}}}
= 6.0\times10^{15}\unit m = 0.19\unit{pc},\qquad M_J = 2.6\,M_\odot .
$$

These are the size and mass of observed dense cores, and stars are of this order of mass. The growth time $1/\sqrt{4\pi G\rho}$ is $1.6\times10^5$ years, and the free-fall time $3.1\times10^5$ years.

Other gas behaves very differently:

| Gas | $T$ (K) | Density ($\mathrm{cm^{-3}}$) | $\lambda_J$ (pc) | $M_J$ ($M_\odot$) |
|---|---|---|---|---|
| warm atomic gas | 8000 | 0.4 (H atoms) | 1700 | $3\times10^7$ |
| cold atomic cloud | 80 | 30 (H atoms) | 19 | 3800 |
| molecular cloud | 10 | $10^2$ ($\mathrm H_2$) | 1.9 | 26 |
| dense core | 10 | $10^4$ ($\mathrm H_2$) | 0.19 | 2.6 |
| very dense core | 10 | $10^6$ ($\mathrm H_2$) | 0.019 | 0.26 |

(For atomic gas $\mu = 1.27$ and $\rho = 1.4\,m_\mathrm Hn$ were used.) The Jeans length of warm gas is larger than the thickness of the galactic disk, so for that gas the uniform medium is not even a rough model. Stars form where the gas has become cold and molecular. And the air? With $c_s = 340\unit{m/s}$ and $\rho = 1.2\unit{kg/m^3}$, $\lambda_J = 6.7\times10^4\unit{km}$, five times the diameter of the Earth. The room is safe.

## Fragmentation, and why it stops

A giant cloud has thousands of Jeans masses. As it contracts at constant temperature $M_J$ falls as $\rho^{-1/2}$, so parts that were stable become unstable on their own. Such **fragmentation** was proposed by Fred Hoyle in 1953 as the reason why clouds make many stars and not one giant one.

It must end somewhere. Suppose the pressure follows $P\propto\rho^{\gamma}$, with $\gamma$ an effective exponent. Then $c_s^2 = \dd P/\dd\rho\propto\rho^{\gamma-1}$ and

$$
M_J\propto c_s^3\rho^{-1/2}\propto\rho^{\frac32\left(\gamma-\frac43\right)} .
$$

For $\gamma<\tfrac43$, compression lowers the Jeans mass. For $\gamma>\tfrac43$ it raises it, and collapse halts itself. Gas at constant temperature has $\gamma = 1$. It keeps this value while its radiation escapes. At densities around $10^{10}\unit{cm^{-3}}$ dust makes a fragment opaque, the heat stays inside, and $\gamma$ rises to $\tfrac53$ or $\tfrac75$. The figure uses a simple formula for this change and finds a smallest fragment near $0.005\,M_\odot$, five Jupiters. Detailed estimates of this **opacity limit** give values from a few to about ten Jupiter masses. Most fragments then grow by collecting more gas.

## Checks, common mistakes and limits

- **Dimensions.** $\mathrm{(m/s)\big/\sqrt{(m^3\,kg^{-1}\,s^{-2})(kg\,m^{-3})}} = \mathrm{(m/s)/(1/s)} = \mathrm m$.
- **Limits.** For $G\to0$ we recover sound, $\omega = c_sk$. For $T\to0$, $\lambda_J\to0$: without pressure everything collapses.
- **The Jeans swindle.** Uniform gas at rest is not an equilibrium: Poisson's equation with $\rho_0\ne0$ does not allow $\nabla\phi_0 = 0$ everywhere. Jeans simply applied the equation to the disturbance only. In an expanding universe the step is legitimate, but [growth is then slower](../../cosmology/large-scale-structure/cosmological-perturbations.md) than exponential. In real clouds the background itself contracts on a similar time, so the exponential law holds only roughly.
- **Radius or diameter?** Some authors use a sphere of radius $\lambda_J$, which multiplies $M_J$ by 8. Always check the definition before comparing numbers.
- **"Above the Jeans mass" does not mean "collapsing now".** Magnetic fields, rotation and turbulence can delay it. Replacing $c_s^2$ by $c_s^2+\sigma^2$ to include turbulence of velocity spread $\sigma$ is common, but only a rough recipe: turbulence also *makes* dense lumps, in which $M_J$ is small.
- **The peak of stellar masses** (a few tenths of a solar mass) is not simply $M_J$ at one density. Why it falls there is a question for *star formation*.

## Connections

The criterion explains which parts of [molecular clouds](molecular-clouds.md) turn into stars and sets the starting point for *star formation*. Replace the sound speed by the random speeds of stars, and add rotation, and the same reasoning decides whether a galactic disk is stable, in *galactic dynamics*.
