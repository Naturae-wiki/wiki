---
id: fluid-dynamics/instabilities-and-turbulence/rayleigh-taylor-instability
title: Rayleigh-Taylor instability
summary: "A dense fluid above a lighter one becomes unstable and forms interpenetrating plumes."
prerequisites: [fluid-dynamics/viscous-fluids/navier-stokes-equations]
tags: [fluid-dynamics, instability, buoyancy, surface-tension, mixing]
aliases: [instabilità di Rayleigh-Taylor]
references:
  - title: "Rayleigh–Taylor instability"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Rayleigh%E2%80%93Taylor_instability"
    license: "CC-BY-SA-4.0"
    note: "Atwood number, instability only with heavy fluid on top, surface tension stabilizing short waves, equivalence with acceleration, spikes, turbulent mixing, supernovae, fusion. Rates not compared."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Fill a glass with water, cover it with a card, turn it upside down and let go of the card. It stays, and so does the water. The atmosphere pushes up on the card with a pressure equal to that of ten metres of water, far more than is needed. Now pull the card away. Atmospheric pressure is still there and still sufficient, and yet the water falls out. The card was not holding the weight. It was keeping the surface *flat*. Without it, a surface with dense fluid above light fluid cannot stay flat, and the reason is the Rayleigh-Taylor instability.

## The idea in words

A layer of dense fluid resting on a light one can be in perfect equilibrium, like a pencil on its point. If the interface is exactly level, the pressure is the same all along it and nothing moves. Suppose now that it has a small ripple. Where the interface is higher, the column of fluid above a given level contains more of the light fluid and less of the dense one, and so it weighs less. There the light fluid is pushed up with less opposition. Where the interface hangs down, the column is heavier and sinks. Every deviation is amplified.

The energy comes from gravity: exchanging the two fluids lowers the centre of mass. What limits the process at the start is inertia, since both fluids have to be moved out of each other's way.

## Statement

Let the fluid above have density $\rho_2$ and the fluid below $\rho_1 < \rho_2$, both in $\mathrm{kg/m^3}$, and let $g$ be the gravitational acceleration. A small ripple of wavenumber $k = 2\pi/\lambda$ on the interface grows as $e^{st}$ with the rate

$$
s = \sqrt{A\,gk},\qquad A = \frac{\rho_2 - \rho_1}{\rho_2 + \rho_1} .
$$

The pure number $A$, between 0 and 1, is the **Atwood number**. The result assumes that

- the fluids are incompressible, of uniform density, without viscosity and at rest before the disturbance;
- the interface is sharp and has no surface tension;
- both layers are much deeper than $\lambda$, and the ripple is much lower than $\lambda$.

## Derivation

Let $z$ point upwards, with the undisturbed interface at $z = 0$ and its displacement $\zeta(x, t)$. We include surface tension $\gamma$, in $\mathrm{N/m}$, since it costs little.

**In the bulk.** Write the pressure as its value at equilibrium plus a small change $p'$. For small velocities the term $(\vec v\cdot\nabla)\vec v$ is a product of two small quantities and is dropped. Without viscosity, the [Navier-Stokes equations](../viscous-fluids/navier-stokes-equations.md) reduce in each fluid to

$$
\rho\,\frac{\partial\vec v}{\partial t} = -\nabla p',\qquad \nabla\cdot\vec v = 0 .
$$

Taking the divergence gives $\nabla^2p' = 0$. For a ripple proportional to $\cos kx$, Laplace's equation requires $\partial^2p'/\partial z^2 = k^2p'$. The disturbance must vanish far away, so

$$
p_1' = P_1(t)\,e^{kz}\cos kx\quad(z < 0),\qquad p_2' = P_2(t)\,e^{-kz}\cos kx\quad(z > 0).
$$

**Motion of the interface.** Let $\zeta = Z(t)\cos kx$. For small ripples the vertical velocity at $z = 0$ is $\partial\zeta/\partial t$ on both sides. The vertical component of the equation of motion at $z = 0$ then reads

$$
\rho_1\ddot Z = -kP_1,\qquad \rho_2\ddot Z = +kP_2 .
$$

**Balance of forces.** At the displaced interface the total pressures are $p_0 - \rho_1g\zeta + p_1'$ just below and $p_0 - \rho_2g\zeta + p_2'$ just above. Surface tension requires the pressure below to exceed that above by $-\gamma\,\partial^2\zeta/\partial x^2 = \gamma k^2\zeta$. Therefore

$$
P_1 - P_2 = \left[-(\rho_2 - \rho_1)g + \gamma k^2\right]Z .
$$

From the previous step, $P_1 - P_2 = -(\rho_1 + \rho_2)\ddot Z/k$. Equating the two,

$$
\ddot Z = s^2Z,\qquad s^2 = \frac{(\rho_2 - \rho_1)gk - \gamma k^3}{\rho_1 + \rho_2} .
$$

With $\gamma = 0$ this is the result stated above. The general solution is $Z = ae^{st} + be^{-st}$. Unless the start is chosen with infinite care, the growing part takes over.

If the dense fluid is *below*, the first term changes sign and $s^2 < 0$: the ripple oscillates with $\omega^2 = Agk$, where $A$ is now computed with the absolute value. Waves on a lake and the overturning glass obey one formula with opposite signs.

## What stops the short waves

Without other effects $s \propto \sqrt k$, so the shortest ripples would be infinitely fast. In reality something always limits them.

**Surface tension.** Bending the interface stretches it, and this costs energy. From $s^2 > 0$, only wavelengths longer than

$$
\lambda_\text{c} = 2\pi\sqrt{\frac{\gamma}{(\rho_2 - \rho_1)g}}
$$

are unstable. Setting the derivative of $(\rho_2 - \rho_1)gk - \gamma k^3$ to zero, growth is fastest at $\lambda_\text{m} = \sqrt3\,\lambda_\text{c}$.

**Viscosity.** For fluids that mix, $\gamma = 0$, and friction does the job. If both have the same kinematic viscosity $\nu$, a good approximation, which we quote, is $s \approx \sqrt{Agk + \nu^2k^4} - \nu k^2$. Its maximum is at $k_\text{m} = \tfrac12(Ag/\nu^2)^{1/3}$. Viscosity slows all ripples and shifts the preference to longer ones. Unlike surface tension, it does not make any wavelength stable.

![Left: computed evolution of the interface between two fluids of nearly equal density. The ripple grows, the light fluid rises as a rounded bubble, and its edges roll up. Right: growth rate of a small ripple when water lies above air. Surface tension makes wavelengths below 1.7 cm stable and gives a fastest wavelength of 3.0 cm](../../../figures/fluid-dynamics/instabilities-and-turbulence/overturning-interface-and-growth.svg)

## After the beginning

Exponential growth ends when the height of the ripple is comparable with $\lambda$. If $A$ is close to 1, the light fluid rises in broad **bubbles** and the heavy one falls between them in narrow **spikes**, almost in free fall. If $A$ is small, the two sides look alike, as in the figure. Along their flanks the fluids slide past one another, and the *Kelvin-Helmholtz instability* rolls them up into mushrooms.

Starting from irregular disturbances, structures of many sizes compete and a turbulent mixing zone forms. How thick is it after a time $t$? Let $h$ be the depth to which it has penetrated. The potential energy released per unit area is proportional to $(\rho_2 - \rho_1)gh^2$, and the kinetic energy to $(\rho_1 + \rho_2)h\dot h^2$. If a fixed fraction of one goes into the other, $\dot h^2 \propto Agh$. We write the constant as $4\alpha$:

$$
\dot h^2 = 4\alpha Agh \quad\Rightarrow\quad h = \alpha\,Ag\,t^2,
$$

as one checks by substitution. The initial wavelength has been forgotten, and only $Ag$ remains to set the scale. The pure number $\alpha$ has to be measured or simulated. Values are typically a few hundredths (a laser-driven experiment gave $0.038 \pm 0.008$), and they depend somewhat on the initial disturbances.

## Worked examples

**The glass of water.** With $\rho_2 = 998\unit{kg/m^3}$, $\rho_1 = 1.2\unit{kg/m^3}$ and $\gamma = 0.073\unit{N/m}$, $A \approx 1$ and $\lambda_\text{c} = 1.7\unit{cm}$. The fastest wavelength is $3.0\unit{cm}$, with $s = 37\unit{s^{-1}}$: the amplitude grows by a factor $e$ every $27\unit{ms}$. A ripple of $10\unit{\mu m}$ reaches $1\unit{cm}$, a factor of $1000$, in about $\ln1000/s = 0.19\unit{s}$. (The last part of this growth is no longer in the linear regime, so this is an estimate.)

In a tube so narrow that no unstable ripple fits in it, water does stay up. Take a flat gap, whose walls let the edges of the surface slide freely. The volume of water is fixed, so the longest ripple that fits rises at one wall and sinks at the other: it is half a wavelength. The surface is stable if the gap is narrower than $\lambda_\text{c}/2 = 9\unit{mm}$. If the edges are held fixed, the gap can be wider. This is why a drinking straw closed at the top holds its water with an open lower end, while a glass does not.

**Salt water over fresh water.** Densities $1025$ and $1000\unit{kg/m^3}$ give $A = 0.0123$. A ripple of $10\unit{cm}$ grows at $\sqrt{0.0123\times9.81\times62.8}\unit{s^{-1}} = 2.8\unit{s^{-1}}$, nine times more slowly than it would for water over a vacuum. With $\nu = 1.0\times10^{-6}\unit{m^2/s}$, the approximate viscous formula gives a fastest wavelength of $2.5\unit{mm}$: fine fingers appear first. Taking $\alpha = 0.05$ as an example, the mixing zone reaches $h = 0.15\unit{m}$ after $5\unit{s}$ and $0.61\unit{m}$ after $10\unit{s}$.

## Acceleration in place of gravity

In the frame of an accelerated body there is an apparent gravity opposite to the acceleration. The interface between two fluids is therefore unstable **whenever the light fluid pushes the dense one**, with $g$ replaced by the acceleration, plus or minus gravity. In Rayleigh's name goes the analysis for gravity, in Taylor's the extension to accelerated fluids.

This matters where a hot, thin gas pushes dense matter: the shell of a young supernova remnant slowed by the gas around it, or the capsule of an inertial-fusion experiment, squeezed by light from many laser beams. With an acceleration of $10^{14}\unit{m/s^2}$, assumed here for illustration, and $A = 1$, a ripple of $50\unit{\mu m}$ grows at $3.5\times10^9\unit{s^{-1}}$. In $2\unit{ns}$ that would be a factor of about a thousand. In practice, the evaporation of matter from the surface and the smoothness of the density profile reduce the growth, but it remains a main obstacle to symmetric compression.

## Checks

- **Dimensions.** $gk$ is in $\mathrm{(m/s^2)(m^{-1}) = s^{-2}}$, and $\gamma/(\rho g)$ in $\mathrm{(N/m)/(N/m^3) = m^2}$.
- **Equal densities.** $A = 0$ and $s = 0$: nothing drives the motion.
- **Heavy fluid over a vacuum.** $A = 1$ and $s = \sqrt{gk}$, independent of the density, as for free fall.

## Common mistakes and limits

- **Thinking that atmospheric pressure cannot support the water.** It can. What fails is the stability of the surface, not the balance of forces.
- **Using $e^{st}$ for long times.** At $t = 1\unit{s}$ the example of the glass would give a factor of $10^{16}$.
- **Applying it to a gradual density change.** If the density varies over a thickness $\ell$, ripples much shorter than $\ell$ grow at a rate of about $\sqrt{g/\ell_\rho}$, with $1/\ell_\rho = (1/\rho)\,\dd\rho/\dd z$, independent of $k$.
- **Confusing it with thermal convection.** There the density difference is made by heating and is erased by conduction, so a threshold exists. Here, without surface tension or walls, there is none.

## Connections

The page applies the equations of [Navier and Stokes](../viscous-fluids/navier-stokes-equations.md) to an equilibrium that satisfies them but is not realized in nature. With streams added, the same calculation gives the *Kelvin-Helmholtz instability*. With density decreasing upwards it gives the oscillations of *stratification*. *Rayleigh-Bénard convection* is its counterpart when heat diffuses.
