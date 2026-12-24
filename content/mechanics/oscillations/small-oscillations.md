---
id: mechanics/oscillations/small-oscillations
title: Small oscillations
summary: Motion near a stable equilibrium, approximated by a harmonic oscillator through expansion of the potential.
prerequisites: [mechanics/work-and-energy/stability-of-equilibrium, mechanics/lagrangian-mechanics/lagranges-equations]
tags: [oscillations, equilibrium, potential]
aliases: [piccole oscillazioni]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---
A ball at the bottom of a bowl, a hanging lamp, two atoms joined by a bond: disturb any of them slightly and it oscillates, and for a small disturbance the oscillation is a sinusoid. The systems have nothing in common except that each sits at a minimum of its potential energy. Look closely enough at the bottom of a smooth valley and it looks like a parabola, and a parabolic potential is that of a spring. That is why the [harmonic oscillator](harmonic-oscillator.md) appears everywhere in physics: it is what almost every stable system looks like close to rest. The method of **small oscillations** turns this into a recipe that needs only two numbers, the curvature of the potential and the inertia.

## Expanding the potential

Consider a particle of mass $m$ (in $\mathrm{kg}$) moving along $x$ with potential energy $V(x)$ (in $\mathrm{J}$). An [equilibrium](../work-and-energy/stability-of-equilibrium.md) $x_0$ is a point where the force vanishes, $V'(x_0) = 0$. Let $q = x - x_0$ be the displacement from it. The Taylor series about $x_0$ is

$$
V(x_0 + q) = V(x_0) + V'(x_0)\,q + \tfrac12 V''(x_0)\,q^2 + \tfrac16 V'''(x_0)\,q^3 + \cdots
$$

The first term is a constant and gives no force. The second is zero because $x_0$ is an equilibrium. The third is therefore the leading one, and if $q$ is small the rest can be dropped. The force is then $-\dd V/\dd q = -V''(x_0)\,q$, and Newton's second law reads

$$
m\ddot q = -V''(x_0)\,q .
$$

This is a spring of stiffness $k_\text{eff} = V''(x_0)$, in $\mathrm{J/m^2} = \mathrm{N/m}$. Three cases follow.

- $V''(x_0) > 0$, a minimum: $q = A\cos(\omega_0t + \varphi)$, with

$$
\omega_0 = \sqrt{\frac{V''(x_0)}{m}} .
$$

- $V''(x_0) < 0$, a maximum: with $\lambda = \sqrt{-V''(x_0)/m}$ the solutions are $e^{\pm\lambda t}$. A typical displacement grows exponentially until the approximation fails, so the equilibrium is unstable.
- $V''(x_0) = 0$: there is no quadratic term, and the next terms decide. In $V = cx^4$ with $c > 0$ the motion is a stable oscillation, but not a harmonic one however small it is.

## Any coordinate, any inertia

The natural coordinate is often an angle or some other quantity. With one [generalized coordinate](../lagrangian-mechanics/generalized-coordinates.md) $q$, the kinetic energy has the form $\tfrac12\mu(q)\,\dot q^2$, where the effective inertia $\mu$ may depend on position. [Lagrange's equation](../lagrangian-mechanics/lagranges-equations.md) for $L = \tfrac12\mu(q)\dot q^2 - V(q)$ is

$$
\mu(q)\,\ddot q + \tfrac12\mu'(q)\,\dot q^2 + V'(q) = 0 .
$$

Near the equilibrium $q_0$, write $q = q_0 + \eta$ with $\eta$ small. The middle term contains $\dot\eta^2$, a product of two small quantities, and drops out. In the first, $\mu(q)$ can be replaced by $\mu(q_0)$, since the difference again multiplies something small. What remains is $\mu(q_0)\,\ddot\eta = -V''(q_0)\,\eta$, so

$$
\omega_0 = \sqrt{\frac{V''(q_0)}{\mu(q_0)}} .
$$

The recipe is: find the minimum, evaluate the curvature of $V$ and the inertia there, divide, take the root.

- **Pendulum.** With $q = \theta$, $V = -mgL\cos\theta$ and $\mu = mL^2$. At $\theta = 0$, $V'' = mgL$ and $\omega_0 = \sqrt{g/L}$, as for the [simple pendulum](simple-pendulum.md). At $\theta = \pi$, $V'' = -mgL$: upside down is unstable.
- **Bead on a parabolic wire** $y = cx^2$. Here $\dot y = 2cx\dot x$, so $\mu = m(1 + 4c^2x^2)$ and $V = mgcx^2$. At $x = 0$, $\mu = m$ and $V'' = 2mgc$, so $\omega_0 = \sqrt{2gc}$. For $c = 5.0\unit{m^{-1}}$ the period is $2\pi/9.90 = 0.63\unit{s}$. The variation of $\mu$ with $x$ plays no part at this order.

## Worked example: a pair of argon atoms

Two neutral atoms attract at a distance and repel when squeezed. A common model is the Lennard-Jones potential, with depth $\varepsilon$ and equilibrium distance $r_0$,

$$
V(r) = \varepsilon\left[\left(\frac{r_0}{r}\right)^{12} - 2\left(\frac{r_0}{r}\right)^6\right] .
$$

Its derivative, $V' = \frac{12\,\varepsilon}{r}\left[-(r_0/r)^{12} + (r_0/r)^6\right]$, vanishes at $r = r_0$, where $V = -\varepsilon$. The second derivative there is

$$
V''(r_0) = \varepsilon\left(\frac{12\cdot13}{r_0^2} - \frac{2\cdot6\cdot7}{r_0^2}\right) = \frac{72\,\varepsilon}{r_0^2} .
$$

For argon take $\varepsilon = 1.65\times10^{-21}\unit{J}$ and $r_0 = 3.82\times10^{-10}\unit{m}$. Both atoms move, so the inertia is the [reduced mass](../gravitation-and-central-forces/reduced-mass.md), half the mass of one atom: $\mu = 3.32\times10^{-26}\unit{kg}$. Then

$$
k_\text{eff} = \frac{72\,(1.65\times10^{-21})}{(3.82\times10^{-10})^2} = 0.814\unit{N/m}, \qquad \omega_0 = \sqrt{\frac{0.814}{3.32\times10^{-26}}} = 4.95\times10^{12}\unit{rad/s} .
$$

The frequency is $f = \omega_0/2\pi = 0.79\unit{THz}$ and the period $1.3\unit{ps}$. The bond is about as stiff as a very soft laboratory spring; the vibration is fast only because the atoms are so light.

## How small is small?

![Left: the Lennard-Jones potential (solid) and the parabola with the same curvature at the minimum (dashed). The shaded band is the range of motion at an energy of 0.05 $\varepsilon$ above the bottom, where the two curves nearly coincide. Right: frequency of the vibration relative to $\omega_0$ against energy, exact (solid) and with the first correction only (dashed).](../../../figures/mechanics/oscillations/small-oscillations-lennard-jones.svg)

The neglected cubic term is small compared with the quadratic one when $|V'''(x_0)|\,A \ll 3\,V''(x_0)$, where $A$ is the amplitude. For the Lennard-Jones well $V'''(r_0) = -1512\,\varepsilon/r_0^3$, so the condition is $A \ll r_0/7$: an amplitude of a few percent of the bond length. "Small" always means small compared with the distance over which the curvature of the potential changes.

The error that builds up from one oscillation to the next is that of the period. The first correction to the frequency is proportional to $A^2$; perturbation theory, introduced under [anharmonic oscillations](anharmonic-oscillations.md), gives the standard result, with all derivatives at $x_0$,

$$
\frac{\omega}{\omega_0} \approx 1 + \frac{A^2}{16V''}\left(V'''' - \frac{5V'''^2}{3V''}\right) .
$$

Here $V'''' = 26\,712\,\varepsilon/r_0^4$ and the correction is $-22.75\,(A/r_0)^2$. The amplitude follows from the energy $E$ above the minimum, $A^2 = 2E/V'' = r_0^2E/36\varepsilon$. The table and the right panel compare this with the exact period, integrated numerically.

| $E/\varepsilon$ | $A/r_0$ | $\omega/\omega_0$, first correction | $\omega/\omega_0$, exact |
|---|---|---|---|
| $0.01$ | $0.017$ | $0.9937$ | $0.9937$ |
| $0.05$ | $0.037$ | $0.9684$ | $0.9681$ |
| $0.10$ | $0.053$ | $0.9368$ | $0.9355$ |
| $0.20$ | $0.075$ | $0.8736$ | $0.8682$ |

At one hundredth of the well depth the harmonic frequency is good to better than one percent, and at one fifth it is off by thirteen. The sign is typical of bonds: the well is softer than its parabola on the outer side, so vibrations slow down as they grow, and near the energy needed to break the bond the period becomes infinite. A potential that rises more steeply than its parabola does the opposite.

The well also opens more gently outwards than inwards, so the average distance grows with energy. This asymmetry, absent from the parabola, is the origin of [thermal expansion](../../thermodynamics/temperature-and-heat/thermal-expansion.md).

## Checks and common mistakes

- **Dimensions.** $V''/m$ is $[M][T]^{-2}/[M] = [T]^{-2}$, the square of a frequency. For an angle, $V''$ is an energy and $\mu$ a moment of inertia, with the same result.
- **Adding a constant to $V$** changes nothing, as it must.
- **Expanding about the wrong point.** The linear term vanishes only at the equilibrium. A mass hung on a spring oscillates about the *stretched* position.
- **Using $m$ for the inertia automatically.** For an angle, or for two moving bodies, it is $\mu(q_0)$ that counts.
- **Expecting validity from smallness alone.** If $V'' = 0$, or if $V$ has a corner, as $|x|$ does, no amplitude is small enough.

## Limits and connections

The treatment is classical. For the argon pair the quantum zero-point energy, $\tfrac12\hbar\omega_0 = 2.6\times10^{-22}\unit{J}$, is already $0.16\,\varepsilon$, so the real molecule never comes to rest at the bottom and feels the anharmonic part of the well. Friction, if present, is added as in the [damped oscillator](damped-oscillator.md).

With several coordinates the same expansion gives a potential $\tfrac12\sum K_{ij}q_iq_j$ and a kinetic energy $\tfrac12\sum M_{ij}\dot q_i\dot q_j$ with constant matrices. The result is a set of [coupled oscillators](coupled-oscillators.md), which separates into independent [normal modes](normal-modes.md).
