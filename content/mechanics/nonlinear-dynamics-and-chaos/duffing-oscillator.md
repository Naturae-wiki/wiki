---
id: mechanics/nonlinear-dynamics-and-chaos/duffing-oscillator
title: "Duffing oscillator"
summary: "The driven oscillator with a cubic restoring force: hysteresis, jumps and chaos."
prerequisites: [mechanics/oscillations/anharmonic-oscillations, mechanics/oscillations/driven-oscillator, mechanics/nonlinear-dynamics-and-chaos/poincare-sections]
tags: [chaos, oscillations, nonlinear]
aliases: [oscillatore di Duffing]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
The **Duffing oscillator** is a driven, damped oscillator with a cubic term in the restoring force. It is the simplest model of a nonlinear spring and shows, as the drive increases, jumps, hysteresis and finally chaos.

## The equation

$$
\ddot x + \gamma\dot x + \alpha x + \beta x^3 = F\cos\omega t
$$

- $\beta > 0$: **hardening** spring (stiffer at large amplitude);
- $\beta < 0$: **softening** spring;
- $\alpha < 0$, $\beta > 0$: **double-well** potential $U = \frac12\alpha x^2 + \frac14\beta x^4$, with two stable equilibria at $x = \pm\sqrt{-\alpha/\beta}$.

## Amplitude-dependent frequency

Without drive and damping, the frequency depends on amplitude $A$ ([anharmonic oscillations](../oscillations/anharmonic-oscillations.md)). To first order,

$$
\omega(A) \approx \omega_0 + \frac{3\beta A^2}{8\omega_0}, \qquad \omega_0 = \sqrt\alpha
$$

## Bent resonance curve and jumps

With weak drive and damping, the steady-state amplitude obeys, in the same approximation,

$$
A^2\left[\left(\omega_0^2 - \omega^2 + \tfrac34\beta A^2\right)^2 + \gamma^2\omega^2\right] = F^2
$$

The resonance peak bends towards higher frequencies for a hardening spring. For strong enough drive the curve folds over: for some frequencies there are three steady states, two stable and one unstable. Sweeping the frequency up, the amplitude follows the upper branch and then **jumps down**; sweeping down, it jumps up at a different frequency: **hysteresis**.

![Resonance curve of a hardening Duffing oscillator: the peak bends to the right and folds, giving two stable amplitudes in a range of frequencies and jumps when the frequency is swept.](../../../figures/mechanics/nonlinear-dynamics-and-chaos/duffing-resonance.svg)

## Chaos

In the double-well case, a periodic force can push the particle back and forth over the central barrier. For a range of parameters (for example $\alpha = -1$, $\beta = 1$, $\gamma = 0.3$, $\omega = 1.2$, $F \approx 0.5$) the motion becomes chaotic: the number of oscillations in each well before hopping to the other is unpredictable. The stroboscopic [Poincaré section](poincare-sections.md) is then a fractal [strange attractor](strange-attractors.md). Increasing $F$ shows a cascade of period doublings leading to chaos, as in the [logistic map](logistic-map.md).

## Physical examples

A steel beam buckled between two magnets (Moon and Holmes, 1979, the classic experimental demonstration of chaos), the large-amplitude [pendulum](../oscillations/large-amplitude-pendulum.md) (softening), electrical circuits with nonlinear inductors, and micromechanical resonators driven hard.
