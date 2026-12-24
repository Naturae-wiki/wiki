---
id: electromagnetism/relativistic-electrodynamics/electromagnetic-lagrangian
title: Lagrangian of the electromagnetic field
summary: The action whose variation gives Maxwell's equations and the Lorentz force.
prerequisites:
- electromagnetism/relativistic-electrodynamics/covariant-maxwell-equations
tags: [electromagnetism, relativity, lagrangian-density, principle-of-least-action, gauge-invariance, four-potential]
aliases: [lagrangiana del campo elettromagnetico, lagrangiana di Maxwell, azione del campo elettromagnetico]
references:
- title: Covariant formulation of classical electromagnetism
  author: Wikipedia contributors
  url: https://en.wikipedia.org/wiki/Covariant_formulation_of_classical_electromagnetism
  license: CC-BY-SA-4.0
  note: Checked that the density is a field term plus a source term, that its Euler-Lagrange equations are the Gauss-Ampere equation, and the signature (+,-,-,-).
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A ray of light, a planet and a swinging pendulum obey laws that can all be put in the same words: among the motions one could imagine, the real one makes a certain number, the *action*, stationary. Small changes of the motion leave it unchanged to first order. Can the electromagnetic field be described in this way too?

It can, and with very little freedom of choice. The field has six components, the charges push it and are pushed by it, and there are Maxwell's four equations and the Lorentz force to reproduce. One scalar quantity contains them all. Relativity and gauge invariance nearly dictate its form.

## The action

We use the notation of the [covariant formulation](covariant-maxwell-equations.md): coordinates $x^\mu = (ct, x, y, z)$, signature $(+,-,-,-)$, four-potential $A^\mu = (\phi/c, \vec A)$, field tensor $F_{\mu\nu} = \partial_\mu A_\nu - \partial_\nu A_\mu$, four-current $J^\mu = (c\rho, \vec J)$. The fields are in vacuum and the frame is inertial. For a particle of mass $m$ and charge $q$ and its field, the action, in $\mathrm{J\,s}$, is

$$
S = -mc^2\int\dd\tau - q\int A_\mu\,\dd x^\mu - \frac{1}{4\mu_0c}\int F_{\mu\nu}F^{\mu\nu}\,\dd^4x
$$

with $\tau$ the proper time and $\dd^4x = c\,\dd t\,\dd V$. The first two integrals run along the path of the particle, the third over a region of spacetime. For many particles the first two terms are summed. For a continuous distribution of charge the second becomes $-\frac1c\int J^\mu A_\mu\,\dd^4x$. So the field and its coupling to the charges are described by the **Lagrangian density**

$$
\mathcal L = -\frac{1}{4\mu_0}F_{\mu\nu}F^{\mu\nu} - J^\mu A_\mu
$$

in $\mathrm{J/m^3}$, with $S = \int\mathcal L\,\dd t\,\dd V$. From $F_{\mu\nu}F^{\mu\nu} = 2(B^2 - E^2/c^2)$ and $\varepsilon_0\mu_0c^2 = 1$,

$$
\mathcal L = \frac{\varepsilon_0E^2}{2} - \frac{B^2}{2\mu_0} - \rho\phi + \vec J\cdot\vec A
$$

Two things are varied, one at a time: the potentials $A_\mu(x)$ at every point, and the path $x^\mu(\tau)$ of the particle. The potentials are the basic variables, not $\vec E$ and $\vec B$.

## Why this form

Suppose that we did not know it. We ask that the density

- be the same number for all inertial observers, so that the resulting laws have the same form for all;
- not change under a gauge transformation $A_\mu\to A_\mu - \partial_\mu\chi$, except by terms that cannot affect the equations;
- be quadratic in the potentials, with only their first derivatives, so that the equations are linear and of second order.

Gauge invariance leaves only $F_{\mu\nu}$ to build with. A quadratic invariant made of it must be a combination of $F_{\mu\nu}F^{\mu\nu}$ and $\vec E\cdot\vec B$. The second turns out to be a sum of derivatives of other quantities: it changes the action only through the boundary, and drops out of the equations. The first remains. Its coefficient fixes the unit of the fields, and its sign makes the energy positive.

The term $J^\mu A_\mu$ is not gauge invariant by itself. It changes by $-J^\mu\partial_\mu\chi = -\partial_\mu(J^\mu\chi) + \chi\,\partial_\mu J^\mu$. The first part is a pure boundary term. The second vanishes for every $\chi$ only if $\partial_\mu J^\mu = 0$. *Gauge invariance requires that charge be conserved.* A term proportional to $A_\mu A^\mu$ is excluded for the same reason.

## Varying the potentials: Maxwell's equations

Keep the charges fixed and change $A_\nu(x)$ by a small $\delta A_\nu(x)$ that vanishes on the boundary of the region. The change of the quadratic term is

$$
\delta(F_{\mu\nu}F^{\mu\nu}) = 2F^{\mu\nu}\,\delta F_{\mu\nu} = 2F^{\mu\nu}(\partial_\mu\delta A_\nu - \partial_\nu\delta A_\mu) = 4F^{\mu\nu}\,\partial_\mu\delta A_\nu
$$

In the last step the names of $\mu$ and $\nu$ are exchanged in the second term, and $F^{\nu\mu} = -F^{\mu\nu}$. So

$$
\delta\mathcal L = -\frac{1}{\mu_0}F^{\mu\nu}\,\partial_\mu\delta A_\nu - J^\nu\delta A_\nu
$$

By the product rule $F^{\mu\nu}\partial_\mu\delta A_\nu = \partial_\mu(F^{\mu\nu}\delta A_\nu) - (\partial_\mu F^{\mu\nu})\,\delta A_\nu$. The first piece, integrated over the region, becomes an integral over its boundary, by the divergence theorem in four dimensions, and there $\delta A_\nu = 0$. What remains is

$$
\delta S = \frac1c\int\left(\frac{1}{\mu_0}\partial_\mu F^{\mu\nu} - J^\nu\right)\delta A_\nu\,\dd^4x
$$

This must vanish for every choice of $\delta A_\nu$, so the bracket is zero at each point:

$$
\partial_\mu F^{\mu\nu} = \mu_0J^\nu
$$

These are Gauss's law ($\nu = 0$) and the Ampere-Maxwell law ($\nu = 1, 2, 3$). The other two equations are not a result of the variation. They hold from the start, because $F_{\mu\nu}$ is defined from potentials.

## Varying the path: the Lorentz force

Now keep $A_\mu(x)$ fixed and move the path by $\delta x^\mu(\tau)$, with fixed ends.

**Free term.** From $c^2\,\dd\tau^2 = \dd x_\mu\,\dd x^\mu$ it follows that $c^2\,\delta(\dd\tau) = u_\mu\,\dd(\delta x^\mu)$, with $u^\mu = \dd x^\mu/\dd\tau$. Integrating by parts,

$$
\delta\left(-mc^2\int\dd\tau\right) = -m\int u_\mu\,\dd(\delta x^\mu) = \int m\frac{\dd u_\mu}{\dd\tau}\,\delta x^\mu\,\dd\tau
$$

**Interaction.** The potential changes because the point has moved, and so does the step $\dd x^\mu$:

$$
\delta\left(-q\int A_\mu\,\dd x^\mu\right) = -q\int\left[\partial_\nu A_\mu\,\delta x^\nu\,\dd x^\mu + A_\mu\,\dd(\delta x^\mu)\right]
$$

In the second term integrate by parts, using $\dd A_\mu = \partial_\nu A_\mu\,u^\nu\,\dd\tau$ along the path; in the first exchange the names of the indices:

$$
= -q\int(\partial_\mu A_\nu - \partial_\nu A_\mu)\,u^\nu\,\delta x^\mu\,\dd\tau = -q\int F_{\mu\nu}u^\nu\,\delta x^\mu\,\dd\tau
$$

The sum vanishes for every $\delta x^\mu$ if

$$
m\frac{\dd u_\mu}{\dd\tau} = qF_{\mu\nu}u^\nu
$$

the Lorentz force in the form found for the [field tensor](electromagnetic-field-tensor.md). (Strictly, $\delta x^\mu$ also changes the length of the path in $\tau$; the formula for $\delta(\dd\tau)$ takes care of that.)

In ordinary notation $\dd\tau = \sqrt{1 - v^2/c^2}\,\dd t$ and $A_\mu\,\dd x^\mu = (\phi - \vec v\cdot\vec A)\,\dd t$, so the particle has the Lagrangian

$$
L = -mc^2\sqrt{1 - \frac{v^2}{c^2}} - q\phi + q\vec v\cdot\vec A
$$

For $v\ll c$ the root gives $-mc^2 + \tfrac12mv^2$, and we recover the [velocity-dependent potential](../../mechanics/lagrangian-mechanics/velocity-dependent-potentials.md) of a slow charge.

## Worked example: one mode of the field is an oscillator

Take empty space with $\phi = 0$ and $\vec A = \mathsf a(t)\sin(kz)\,\uI$, in a volume $V$ that contains a whole number of half waves along $z$. Then $\vec E = -\dot{\mathsf a}\sin(kz)\,\uI$ and $\vec B = k\,\mathsf a\cos(kz)\,\uJ$. The averages of $\sin^2$ and $\cos^2$ are $\tfrac12$, so the integral of $\mathcal L$ over the volume is

$$
L = \frac{\varepsilon_0V}{4}\left(\dot{\mathsf a}^2 - c^2k^2\mathsf a^2\right)
$$

It is the Lagrangian of a [harmonic oscillator](../../mechanics/oscillations/harmonic-oscillator.md), with $\mathsf a$ in place of the displacement. Its equation is $\ddot{\mathsf a} = -c^2k^2\mathsf a$: the mode oscillates at $\omega = ck$. The electric term plays the part of kinetic energy and the magnetic term that of potential energy. For half a wave in $1.0\unit m$, $k = \pi\unit{rad/m}$ and the frequency is $ck/2\pi = 150\unit{MHz}$. This is the starting point for the quantum theory of light.

## Worked example: the static field as a minimum

For static fields without currents, in a region without charge, $\mathcal L = \tfrac12\varepsilon_0|\nabla\phi|^2$. If the potential is given on the boundary, the stationary action means that the field energy

$$
W[\phi] = \frac{\varepsilon_0}{2}\int|\nabla\phi|^2\,\dd V
$$

is stationary. It is even a minimum: replace $\phi$ by $\phi + \eta$, with $\eta = 0$ on the boundary and $\phi$ the solution of $\nabla^2\phi = 0$. The term linear in $\eta$ vanishes after an integration by parts, and $W$ grows by $\frac{\varepsilon_0}{2}\int|\nabla\eta|^2\,\dd V\ge0$.

Use this for a coaxial cable with conductors of radii $a$ and $b = 5a$ at potentials $V_0$ and 0. Pretend not to know the solution, and try

$$
\phi_p(r) = V_0\,\frac{r^p - b^p}{a^p - b^p}
$$

which has the right values at $a$ and $b$ for every $p\ne0$. The energy per unit length is

$$
W_p = \frac{\varepsilon_0}{2}\int_a^b\frac{V_0^2\,p^2r^{2p-2}}{(a^p - b^p)^2}\,2\pi r\,\dd r = \frac{\pi\varepsilon_0V_0^2}{2}\,p\,\frac{b^p + a^p}{b^p - a^p}
$$

As $p\to0$, $b^p - a^p\approx p\ln(b/a)$, and $W_p$ tends to $\pi\varepsilon_0V_0^2/\ln(b/a)$, its smallest value. There $\phi_p$ becomes the logarithm $V_0\ln(b/r)/\ln(b/a)$, the exact solution. Writing $W = \tfrac12CV_0^2$, the crude choice $p = 1$, a straight line, gives a capacitance of $41.7\unit{pF/m}$, and the exact value is $34.6\unit{pF/m}$. Even this wrong shape misses by only $21\%$, because errors in the potential count only to second order. The estimate is always in excess, because the true energy is the minimum.

![Left: three trial potentials between the conductors of a coaxial cable, all with the right values at both ends: a straight line (dashed), a steep curve (dotted) and the logarithm that solves Laplace's equation (solid). Right: the field energy of the trial potentials against the exponent p, relative to the true value. The minimum is at the true field, p = 0](../../../figures/electromagnetism/relativistic-electrodynamics/coax-trial-potentials.svg)

## Checks

- **Dimensions.** $B^2/\mu_0$ and $\rho\phi$ are in $\mathrm{J/m^3}$. $qA_\mu\,\dd x^\mu$ is in $\mathrm{C\,(T\,m)\,m = J\,s}$, the unit of action.
- **Light.** In a plane wave $E = cB$, so the field term is zero at every point, although the energy density is not. $\mathcal L$ is not an energy.
- **Statics.** With charges at rest, varying $\phi$ in $\tfrac12\varepsilon_0|\nabla\phi|^2 - \rho\phi$ gives $\nabla^2\phi = -\rho/\varepsilon_0$, Poisson's equation.

## Common mistakes and limits

- **Varying $\vec E$ and $\vec B$ directly.** Without potentials the field term would give $\vec E = \vec B = 0$. The fields are tied together by the two sourceless equations.
- **Expecting a minimum in general.** The action is stationary. It is a minimum only in special cases, such as the static one above.
- **Losing the factor 4.** Each pair $\mu\nu$ appears twice in $F_{\mu\nu}F^{\mu\nu}$, and the square brings another 2. The $\tfrac14$ cancels them.
- **Copying signs between books.** With signature $(-,+,+,+)$ the coupling is written $+J^\mu A_\mu$. The expression in $\vec E$, $\vec B$, $\phi$ and $\vec A$ is the same.
- **Looking for an equation of motion for $\phi$.** $\mathcal L$ contains no $\dot\phi$. Varying $\phi$ gives Gauss's law, a condition that the fields satisfy at each instant.
- **Applying it to a point charge without care.** The field of a point particle at its own position is infinite, and the variation treats the external field only. This is where *radiation reaction* enters.

## Connections

The page derives from one quantity the results of the [covariant formulation](covariant-maxwell-equations.md), by the method of [Lagrangian densities](../../mechanics/classical-field-theory/lagrangian-density.md) and the [principle of least action](../../mechanics/lagrangian-mechanics/principle-of-least-action.md). By [Noether's theorem for fields](../../mechanics/classical-field-theory/noethers-theorem-for-fields.md), its invariance under translations leads to the *electromagnetic stress-energy tensor*, and gauge symmetry to the conservation of charge. In quantum electrodynamics the same density describes photons, with $J^\mu$ made from the field of the electron.
