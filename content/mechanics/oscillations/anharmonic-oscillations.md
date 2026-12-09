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

When the amplitude of an oscillation is not small, the potential differs from a parabola and the restoring force is no longer proportional to the displacement. The motion stays periodic, but it acquires new features that [small oscillations](small-oscillations.md) cannot show.

## Nonlinear restoring force

Expand the force about equilibrium beyond the linear term. The simplest nonlinear case is the Duffing oscillator with a cubic term,

$$
\ddot x + \omega_0^2\,x + \alpha\,x^3 = 0 ,
$$

where $\omega_0$ is the small-amplitude frequency and $\alpha$ a constant, with $\alpha>0$ meaning a hardening force. Energy is still conserved: $E = \tfrac12 m\dot x^2 + \tfrac12m\omega_0^2x^2 + \tfrac14 m\alpha x^4$, so the motion is periodic, but it is not sinusoidal.

## Amplitude-dependent frequency and harmonics

Try a first approximation $x = A\cos\omega t$ and use $\cos^3\theta = \tfrac34\cos\theta + \tfrac14\cos3\theta$. The cubic term contributes $\tfrac34\alpha A^3\cos\omega t$ at the fundamental, which acts like an extra stiffness, plus a term $\tfrac14\alpha A^3\cos3\omega t$. Balancing the fundamental terms gives the Lindstedt result

$$
\omega \approx \omega_0\left(1 + \frac{3\alpha A^2}{8\,\omega_0^2}\right).
$$

The frequency depends on amplitude: it rises with $A$ for a hardening force ($\alpha>0$) and falls for a softening force ($\alpha<0$), so isochronism is lost. The leftover $\cos3\omega t$ term forces a component at $3\omega$ of relative size $\alpha A^2/(32\,\omega_0^2)$, which means the motion contains higher harmonics. A quadratic term, $V\propto x^3$, generates the second harmonic $2\omega$ and a shift of the average position, which is the cause of thermal expansion of solids. When an anharmonic oscillator is driven, these nonlinearities bend the resonance curve and can produce jumps in amplitude.

## The pendulum

For a simple pendulum, $\ddot\theta + \omega_0^2\sin\theta=0$ with $\omega_0^2=g/L$. Expanding $\sin\theta\approx\theta-\theta^3/6$ gives a softening cubic term with $\alpha = -\omega_0^2/6$ and amplitude $\theta_0$, hence

$$
T \approx T_0\left(1 + \frac{\theta_0^2}{16}\right), \qquad T_0 = 2\pi\sqrt{L/g}.
$$

The exact period is $T = (2/\pi)\,K\!\left(\sin\tfrac{\theta_0}{2}\right)T_0$ with $K$ the complete [elliptic integral](../../differential-equations/special-functions/elliptic-integrals-and-functions.md) of the first kind.

**Example.** For $\theta_0 = 30^\circ = 0.524\unit{rad}$, the approximation gives $T/T_0 = 1 + 0.2742/16 = 1.0171$, while the elliptic integral gives $1.0174$. For $L = 1\unit{m}$, $T_0 = 2.006\unit{s}$, so the period is longer by about $0.034\unit{s}$, enough to make a pendulum clock lose roughly $1.7\%$ of its time if its amplitude were this large. For $\theta_0\to0$ the correction vanishes and the harmonic result returns; for $\theta_0\to\pi$ the period diverges, as the pendulum spends longer and longer near the unstable upright position.
