---
id: fluid-dynamics/ideal-fluids/gravity-waves
title: Surface gravity waves
summary: "Waves on a fluid surface restored by gravity, with a dispersion relation depending on depth."
prerequisites: [fluid-dynamics/ideal-fluids/potential-flow]
tags: [fluid-dynamics, water-waves, dispersion, potential-flow, group-velocity]
aliases: [onde di gravità superficiali, onde di superficie, onde sull'acqua]
references:
  - title: "Airy wave theory"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Airy_wave_theory"
    license: "CC-BY-SA-4.0"
    note: "Assumptions, boundary conditions, depth limits (1/2 and 1/20 wavelength), circular and elliptic orbits, 4% at half a wavelength, equal energies, flux at group velocity. Formulas not checked."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A cork on the sea bobs up and down while the waves run past it towards the shore. The water does not travel with the wave. What travels is a shape, handed on from one stretch of water to the next. Gravity does the handing on: water heaped into a crest is too high, falls, overshoots into a trough, and pushes up its neighbours. These are gravity waves on a surface, from ripples of a few centimetres to tsunamis hundreds of kilometres long. (They have nothing to do with *gravitational* waves, which are disturbances of space-time.)

## The idea in words

For the surface to sink here and rise there, water must flow sideways between crest and trough. The motion reaches down to a depth comparable with the wavelength. A longer wave has to set more water in motion, while the force that restores it, set by the height of the crest, is the same. So long waves oscillate more slowly. They also have farther to go in each oscillation, and the second effect wins: in deep water, *long waves travel faster*. If the bottom is closer than a wavelength, it limits how much water takes part, and the depth begins to decide the speed.

## Setting up the problem

Water of uniform density $\rho$ fills the region from a flat bottom at $z = -h$ to a free surface at $z = \eta(x, t)$, with $z = 0$ the level at rest. We assume that

- the water is incompressible and without viscosity, and the motion is irrotational, so that $\vec v = \nabla\phi$ with $\nabla^2\phi = 0$ ([potential flow](potential-flow.md));
- nothing depends on $y$;
- the air above has uniform pressure $p_0$, and surface tension is negligible;
- the waves are small: the amplitude $a$ is much less than both the wavelength $\lambda$ and the depth $h$.

Three boundary conditions close the problem.

**At the bottom** water cannot pass: $\partial\phi/\partial z = 0$ at $z = -h$.

**At the surface, kinematics.** A parcel on the surface stays on it. Its height $\eta(x(t), t)$ changes at the rate $\partial\eta/\partial t + v_x\,\partial\eta/\partial x$, which must equal $v_z$. The second term is a product of two small quantities and is dropped. We may also evaluate $v_z$ at $z = 0$ instead of $z = \eta$, since the difference is again a product of small terms:

$$
\frac{\partial\eta}{\partial t} = \frac{\partial\phi}{\partial z}\bigg|_{z=0} .
$$

**At the surface, dynamics.** Bernoulli's equation for potential flow is $\partial\phi/\partial t + \tfrac12v^2 + p/\rho + gz = f(t)$. At $z = \eta$ the pressure is $p_0$. Dropping $v^2$ and absorbing $f(t) - p_0/\rho$ in $\phi$,

$$
\frac{\partial\phi}{\partial t}\bigg|_{z=0} + g\eta = 0 .
$$

## The dispersion relation

Look for a wave that moves towards positive $x$,

$$
\eta = a\cos(kx - \omega t),
$$

with wavenumber $k = 2\pi/\lambda$ in $\mathrm{rad/m}$ and angular frequency $\omega$ in $\mathrm{rad/s}$. By the kinematic condition $\partial\phi/\partial z = a\omega\sin(kx - \omega t)$ at the surface, so we try $\phi = Z(z)\sin(kx - \omega t)$. Laplace's equation gives

$$
\frac{\dd^2Z}{\dd z^2} - k^2Z = 0 .
$$

The solution with $Z'(-h) = 0$ is $Z = C\cosh k(z + h)$. The kinematic condition requires $Ck\sinh kh = a\omega$. Hence

$$
\phi = \frac{a\omega}{k}\,\frac{\cosh k(z + h)}{\sinh kh}\,\sin(kx - \omega t).
$$

Finally the dynamic condition: $\partial\phi/\partial t = -(a\omega^2/k)\coth(kh)\cos(kx - \omega t)$ at $z = 0$ must be equal to $-ga\cos(kx - \omega t)$. Therefore

$$
\omega^2 = gk\tanh kh .
$$

This is the **dispersion relation** of surface gravity waves. The density has cancelled, because it measures both the restoring weight and the inertia. The phase speed, at which crests move, is

$$
c = \frac\omega k = \sqrt{\frac gk\tanh kh} .
$$

A disturbance made of several wavelengths spreads out, since each moves at its own speed. The envelope of a group of waves, and the energy, travel at the [group velocity](../../mechanics/mechanical-waves/phase-and-group-velocity.md) $c_\text{g} = \dd\omega/\dd k$. Differentiating $\omega^2$ and dividing by $2\omega$,

$$
c_\text{g} = \frac c2\left(1 + \frac{2kh}{\sinh 2kh}\right).
$$

## Deep and shallow water

**Deep water, $kh \gg 1$.** Then $\tanh kh \approx 1$ and the bottom does not matter:

$$
\omega^2 = gk,\qquad c = \sqrt{\frac{g\lambda}{2\pi}} = \frac{gT}{2\pi},\qquad c_\text{g} = \frac c2,
$$

where $T = 2\pi/\omega$ is the period. A depth of half a wavelength is enough: the error in $c$ is then $0.2$ per cent. Individual crests move twice as fast as the group. In a packet of waves they appear at the back, run forward through it and vanish at the front.

**Shallow water, $kh \ll 1$.** Then $\tanh kh \approx kh$ and

$$
c = c_\text{g} = \sqrt{gh} .
$$

All long waves travel at the same speed, without dispersion. At a depth of one twentieth of a wavelength the formula already gives $c$ to within $1.6$ per cent, and $c_\text{g}$ to within $5$.

![Left: orbits of the water under a wave that travels to the right, with the parcels at one instant; amplitudes are exaggerated. In deep water the orbits are circles that shrink quickly with depth. In shallow water they are flat ellipses, and the water slides back and forth along the bottom. Right: phase and group speed against wavelength. For short waves the group is half as fast as the crests; for waves much longer than the depth both approach the same limit](../../../figures/fluid-dynamics/ideal-fluids/gravity-wave-orbits-and-speed.svg)

## How the water moves

The velocity is the gradient of $\phi$. Integrating it in time, with each parcel staying near its mean position $(x, z)$, gives the displacements

$$
\xi_x = -a\,\frac{\cosh k(z + h)}{\sinh kh}\sin(kx - \omega t),\qquad
\xi_z = a\,\frac{\sinh k(z + h)}{\sinh kh}\cos(kx - \omega t).
$$

Each parcel goes round an ellipse: forwards under a crest, backwards under a trough. In deep water both coefficients become $a\,e^{kz}$. The orbits are circles, and their radius falls by a factor $e^{-\pi} = 0.043$ at a depth of half a wavelength. That is why a submarine at sufficient depth lies calm under a storm. In shallow water the horizontal motion is nearly the same at every depth.

## Energy

The potential energy per unit area, relative to the flat surface, is $\tfrac12\rho g\langle\eta^2\rangle = \tfrac14\rho ga^2$, the brackets being the mean over a wavelength. For the kinetic energy, the averages of $\sin^2$ and $\cos^2$ are both $\tfrac12$, and

$$
\frac\rho2\int_{-h}^0\langle v^2\rangle\,\dd z = \frac{\rho a^2\omega^2}{4\sinh^2kh}\int_{-h}^0\cosh 2k(z + h)\,\dd z = \frac{\rho a^2\omega^2\sinh 2kh}{8k\sinh^2kh} = \frac{\rho a^2\omega^2}{4k}\coth kh = \frac14\rho ga^2,
$$

where $\cosh^2 + \sinh^2 = \cosh$ of twice the argument, $\sinh 2kh = 2\sinh kh\cosh kh$, and the dispersion relation have been used. The two halves are equal, and the total is $E = \tfrac12\rho ga^2$ in $\mathrm{J/m^2}$. The power carried per metre of crest is $E\,c_\text{g}$.

## Worked examples

**An ocean swell.** Waves of period $10\unit{s}$ in deep water have $\lambda = gT^2/2\pi = 156\unit{m}$, $c = 15.6\unit{m/s}$ and $c_\text{g} = 7.8\unit{m/s}$. With amplitude $1.0\unit{m}$ and $\rho = 1025\unit{kg/m^3}$, $E = 5.0\unit{kJ/m^2}$ and the power is $39\unit{kW}$ per metre of crest. From a storm $3000\unit{km}$ away, this swell arrives after $107$ hours. Waves of period $15\unit{s}$ take only $71$ hours: *long waves arrive first*, and the period recorded on a beach falls from day to day.

**The same swell near the shore.** The period does not change, because as many crests must arrive as leave. In water $5\unit{m}$ deep, solving $\omega^2 = gk\tanh kh$ numerically gives $\lambda = 68\unit{m}$ and $c = 6.8\unit{m/s}$. The crests crowd together.

**A tsunami.** In an ocean $4000\unit{m}$ deep, a wave $200\unit{km}$ long has $kh = 0.13$: the deep ocean is "shallow" for it. Its speed is $\sqrt{9.81\times4000} = 198\unit{m/s}$, over $700\unit{km/h}$, and it crosses $5000\unit{km}$ in seven hours. In water $10\unit{m}$ deep it slows down to $9.9\unit{m/s}$. If no energy is lost or reflected, $\tfrac12\rho ga^2\sqrt{gh}$ is constant, so $a \propto h^{-1/4}$ and the wave becomes $400^{1/4} = 4.5$ times higher.

## Checks

- **Dimensions.** $gk$ is in $\mathrm{(m\,s^{-2})(m^{-1}) = s^{-2}}$, and $\tanh kh$ is a pure number.
- **No gravity.** With $g = 0$, $\omega = 0$: nothing brings the surface back.
- **Depth going to zero.** $c \to 0$. Waves that run up a beach turn to face it, because the end of a crest in deeper water goes faster.

## Common mistakes and limits

- **Thinking that the water travels with the wave.** Its speed is of order $a\omega$, here $0.63\unit{m/s}$ against $15.6$. (Beyond the linear theory there is a slow net drift forwards.)
- **Calling water "deep" in metres.** Only the ratio of depth to wavelength counts.
- **Using $c$ for the arrival of energy.** In deep water this halves the time of travel.
- **Applying the theory to breakers.** When $a$ is not small compared with $h$ or $\lambda$, the neglected terms matter: crests sharpen, steepen and break. For long waves the condition is stricter than $a \ll h$, because dispersion is also weak.
- **Extending it to ripples.** For wavelengths of about $2\unit{cm}$ in water, surface tension is as important as gravity, and it makes shorter waves go *faster*.

## Connections

The page is an application of [potential flow](potential-flow.md): the equation inside the water is linear, and all the physics is in the boundary conditions. Dispersion and the two velocities have the same meaning as for other [harmonic waves](../../mechanics/mechanical-waves/harmonic-waves.md). If the density varies inside the fluid, similar waves run through its interior (*stratification*). With a wind above the water, or two layers in relative motion, the same method leads to the *Kelvin-Helmholtz instability*; with the dense fluid on top, to the *Rayleigh-Taylor instability*.
