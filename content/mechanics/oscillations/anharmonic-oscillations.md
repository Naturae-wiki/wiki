---
id: mechanics/oscillations/anharmonic-oscillations
title: Anharmonic oscillations
summary: Oscillations beyond the linear approximation, with amplitude-dependent frequency and harmonic generation.
prerequisites: [mechanics/oscillations/harmonic-oscillator]
tags: [oscillations, nonlinear, pendulum]
aliases: [oscillazioni anarmoniche]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---
A mass on a good spring keeps the same rhythm whether it swings by a millimetre or a centimetre. Most real oscillators do not. Stretch a rubber cord, bend a ruler or swing a pendulum far enough and the restoring force is no longer proportional to the displacement. The motion near a stable equilibrium still repeats itself, if friction is negligible, but three things change: the frequency depends on the amplitude, the motion is no longer a pure sinusoid, and the average position may shift. These are **anharmonic oscillations**. The picture to keep in mind is a ball rolling in a valley that is not quite a parabola: steeper walls send it back sooner, flatter walls later, and a lopsided valley makes it spend more time on the gentle side.

## The equation of motion

Take a particle of mass $m$ with displacement $x$ (in $\mathrm{m}$) from a stable equilibrium. [Small oscillations](small-oscillations.md) keep only the linear term of the force. Keeping the next two gives

$$
\ddot x + \omega_0^2\,x + \beta x^2 + \alpha x^3 = 0 .
$$

Here $\omega_0$, in $\mathrm{rad/s}$, is the frequency at vanishing amplitude, $\beta$ is in $\mathrm{m^{-1}\,s^{-2}}$ and $\alpha$ in $\mathrm{m^{-2}\,s^{-2}}$. The force comes from the potential energy

$$
V(x) = m\left(\tfrac12\omega_0^2x^2 + \tfrac13\beta x^3 + \tfrac14\alpha x^4\right),
$$

so the energy $\tfrac12m\dot x^2 + V(x)$ is conserved, and a particle held between two turning points moves back and forth periodically. The two terms play different parts.

- The **cubic force** $\alpha x^3$ is symmetric: it changes both sides of the well alike. With $\alpha > 0$ the force is *hardening*, stronger than linear; with $\alpha < 0$ it is *softening*. When $\beta = 0$ this is the undriven, undamped [Duffing oscillator](../nonlinear-dynamics-and-chaos/duffing-oscillator.md), where the cubic coefficient is usually called $\beta$ instead of $\alpha$.
- The **quadratic force** $\beta x^2$ makes the well lopsided: stiffer on one side, softer on the other.

![Left: a lopsided well (solid) with quadratic force coefficient $\beta < 0$ and the parabola of the same curvature (dashed). Horizontal lines join the turning points at five energies; the dots mark their midpoints, which move towards the gentle side as the energy grows. Right: frequency against squared amplitude for a cubic force, exact (solid) and with the first correction only (dashed). The dot marks the worked example.](../../../figures/mechanics/oscillations/anharmonic-wells-and-frequency.svg)

## Frequency and harmonics by successive approximation

The terms $\beta x^2$ and $\alpha x^3$ are assumed small compared with $\omega_0^2x$. A plain expansion around $\cos\omega_0t$ fails after many periods, because the true frequency is slightly different and the two motions drift out of step. The remedy, due to Lindstedt and Poincaré, is to let the frequency be unknown too. Write $\theta = \omega t$ and

$$
x = A\cos\theta + x_2(\theta) + x_3(\theta), \qquad \omega^2 = \omega_0^2 + \delta ,
$$

where $x_2$ is of order $A^2$, $x_3$ of order $A^3$ and $\delta$ of order $A^2$. A prime denotes $\dd/\dd\theta$, so $\ddot x = \omega^2x''$.

**Order $A^2$.** Since $\cos^2\theta = \tfrac12(1 + \cos2\theta)$,

$$
\omega_0^2\,(x_2'' + x_2) = -\tfrac12\beta A^2(1 + \cos2\theta) .
$$

A constant on the right gives a constant, and $\cos2\theta$ has $(\cos2\theta)'' + \cos2\theta = -3\cos2\theta$. Therefore

$$
x_2 = -\frac{\beta A^2}{2\omega_0^2} + \frac{\beta A^2}{6\omega_0^2}\cos2\theta .
$$

**Order $A^3$.** Collecting all terms of third order,

$$
\omega_0^2\,(x_3'' + x_3) = \delta A\cos\theta - 2\beta A\cos\theta\;x_2 - \alpha A^3\cos^3\theta .
$$

Use $\cos\theta\cos2\theta = \tfrac12(\cos\theta + \cos3\theta)$ and $\cos^3\theta = \tfrac34\cos\theta + \tfrac14\cos3\theta$. A term in $\cos\theta$ on the right would drive $x_3$ at its own resonance and make it grow without limit, which a bounded periodic motion cannot do. Its total coefficient must vanish:

$$
\delta A + \frac{\beta^2A^3}{\omega_0^2} - \frac{\beta^2A^3}{6\omega_0^2} - \frac34\alpha A^3 = 0 .
$$

This fixes $\delta$. With $\omega \approx \omega_0 + \delta/2\omega_0$,

$$
\omega \approx \omega_0\left(1 + \frac{3\alpha A^2}{8\,\omega_0^2} - \frac{5\beta^2A^2}{12\,\omega_0^4}\right).
$$

## What the result says

**The frequency shifts as $A^2$.** A hardening cubic force raises it and a softening one lowers it. The quadratic force always lowers it at this order, whatever the sign of $\beta$: what the oscillator gains on the stiff side is more than lost on the soft side. The two effects can cancel, when $9\alpha\omega_0^2 = 10\beta^2$, so a constant period at this order does not prove that the force is linear.

**Harmonics appear.** The quadratic term adds a second harmonic, of amplitude $\beta A^2/6\omega_0^2$. For $\beta = 0$ the leftover $-\tfrac14\alpha A^3\cos3\theta$ gives a third harmonic of amplitude $\alpha A^3/32\omega_0^2$, a fraction $\alpha A^2/32\omega_0^2$ of the fundamental. A symmetric well produces only odd multiples of $\omega$.

**The mean position moves.** The constant in $x_2$ is $-\beta A^2/2\omega_0^2$: the average displacement grows with the square of the amplitude, towards the gentle side. Atoms in a solid sit in such lopsided wells, and this is the usual origin of [thermal expansion](../../thermodynamics/temperature-and-heat/thermal-expansion.md).

## Worked example: a bead between two stretched springs

A bead of $m = 0.10\unit{kg}$ lies on a frictionless table between two equal springs, each with $k = 100\unit{N/m}$ and natural length $l_0 = 0.18\unit{m}$, stretched to $l = 0.20\unit{m}$. Pull the bead sideways by $y$. Each spring now has length $\sqrt{l^2 + y^2}$, and the sideways force is

$$
F = -2ky\left(1 - \frac{l_0}{\sqrt{l^2 + y^2}}\right) \approx -2k\left(1 - \frac{l_0}{l}\right)y - \frac{k\,l_0}{l^3}\,y^3 ,
$$

where $(l^2 + y^2)^{-1/2} \approx l^{-1}(1 - y^2/2l^2)$ was used. The springs themselves obey [Hooke's law](../newtonian-dynamics/spring-force.md); the geometry makes the oscillator anharmonic. By symmetry $\beta = 0$, and

- $\omega_0 = \sqrt{2k(1 - l_0/l)/m} = \sqrt{200} = 14.1\unit{rad/s}$, so $T_0 = 0.444\unit{s}$;
- $\alpha = k\,l_0/(m\,l^3) = 2.25\times10^4\unit{m^{-2}\,s^{-2}}$.

For $A = 4.0\unit{cm}$, $\alpha A^2/\omega_0^2 = 0.18$ and the formula gives $\omega/\omega_0 = 1 + \tfrac38(0.18) = 1.068$. Integrating the cubic equation numerically gives $1.065$, and the full force $1.064$. The period falls from $0.444$ to $0.418\unit{s}$. The third harmonic is only about $0.18/32 = 0.6\,\%$ of the fundamental: the shift of the frequency is far easier to notice than the change of shape.

At $A = 6.0\unit{cm}$ the formula predicts $1.152$ and the full force gives $1.134$. The approximation is wearing out, as the right panel of the figure shows.

## The pendulum as a check

For a [simple pendulum](simple-pendulum.md) of length $L$, $\ddot\theta + \omega_0^2\sin\theta = 0$ with $\omega_0^2 = g/L$. Expanding $\sin\theta \approx \theta - \theta^3/6$ gives $\alpha = -\omega_0^2/6$, a softening force. With amplitude $\theta_0$ in radians, $\omega \approx \omega_0(1 - \theta_0^2/16)$ and

$$
T \approx T_0\left(1 + \frac{\theta_0^2}{16}\right), \qquad T_0 = 2\pi\sqrt{\frac Lg} .
$$

At $\theta_0 = 30^\circ = 0.5236\unit{rad}$ this gives $1.0171\,T_0$. The exact solution, worked out for the [large-amplitude pendulum](large-amplitude-pendulum.md), gives $1.0174\,T_0$. For $L = 1.00\unit{m}$ the period is $0.035\unit{s}$ longer than $T_0 = 2.006\unit{s}$.

## Checks, limits and common mistakes

- **Dimensions.** $\alpha A^2$ is in $\mathrm{s^{-2}}$, like $\omega_0^2$. So is $\beta^2A^2/\omega_0^2$.
- **Small amplitude.** As $A \to 0$ every correction vanishes and the [harmonic oscillator](harmonic-oscillator.md) returns.
- **"Anharmonic means not periodic."** Without friction, a particle trapped in a one-dimensional well moves periodically, whatever the shape of the well. It is the sinusoid that is lost.
- **Dropping the cubic term because it is smaller than the quadratic one.** Both shift the frequency at order $A^2$, so keeping one alone is inconsistent unless the other vanishes.
- **Adding solutions.** The equation is not linear, so [superposition](superposition-of-harmonic-motions.md) fails: two solutions added together are in general not a solution.
- **Large amplitude.** The expansion needs $|\alpha|A^2 \ll \omega_0^2$ and $|\beta|A \ll \omega_0^2$. With $\alpha < 0$ and $\beta = 0$ the well itself ends at $A = \omega_0/\sqrt{|\alpha|}$, where the exact frequency falls to zero.

## Connections

Driving and damping this oscillator bends its resonance curve and can make the amplitude jump, as described for the [Duffing oscillator](../nonlinear-dynamics-and-chaos/duffing-oscillator.md). The same bookkeeping, done with Hamiltonians, becomes [canonical perturbation theory](../integrable-systems-and-perturbations/canonical-perturbation-theory.md).
