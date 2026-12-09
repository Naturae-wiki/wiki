---
id: mechanics/oscillations/large-amplitude-pendulum
title: "Large-amplitude pendulum"
summary: "Exact period of the pendulum via elliptic integrals and its expansion in the amplitude."
prerequisites: [mechanics/oscillations/simple-pendulum, differential-equations/special-functions/elliptic-integrals-and-functions]
tags: [oscillations, pendulum, nonlinear, elliptic-integrals]
references:
  - title: "Light and Matter"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/lm/"
    license: "CC-BY-SA-3.0"
    note: "Section \"Period is approximately independent of amplitude, if the amplitude is small.\"."
aliases: [pendolo a grandi oscillazioni, pendolo semplice a grandi ampiezze]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
For large swings the equation of the pendulum, $\ddot\theta = -\omega_0^2\sin\theta$ with $\omega_0^2 = g/L$, is nonlinear and the period grows with the amplitude. The exact period is given by an elliptic integral.

## Period from energy conservation

With amplitude $\theta_0$, conservation of energy gives

$$
\tfrac12 L^2\dot\theta^2 = gL(\cos\theta - \cos\theta_0) \quad\Rightarrow\quad \dot\theta = \omega_0\sqrt{2(\cos\theta - \cos\theta_0)}
$$

The period is four times the time from $\theta = 0$ to $\theta_0$:

$$
T = \frac{4}{\omega_0}\int_0^{\theta_0}\frac{\dd\theta}{\sqrt{2(\cos\theta - \cos\theta_0)}}
$$

## Reduction to an elliptic integral

Use $\cos\theta = 1 - 2\sin^2(\theta/2)$, set $k = \sin(\theta_0/2)$ and substitute $\sin(\theta/2) = k\sin\psi$. The integral becomes

$$
T = \frac{4}{\omega_0}\int_0^{\pi/2}\frac{\dd\psi}{\sqrt{1 - k^2\sin^2\psi}} = \frac{4}{\omega_0}\,K(k) = T_0\,\frac{2}{\pi}K\!\left(\sin\frac{\theta_0}{2}\right)
$$

where $T_0 = 2\pi/\omega_0$ is the small-amplitude period and $K$ the complete [elliptic integral](../../differential-equations/special-functions/elliptic-integrals-and-functions.md) of the first kind.

## Series expansion

Expanding $K$ in powers of $k$:

$$
T = T_0\left(1 + \frac14 k^2 + \frac{9}{64}k^4 + \dots\right) \approx T_0\left(1 + \frac{\theta_0^2}{16} + \frac{11\,\theta_0^4}{3072} + \dots\right)
$$

| $\theta_0$ | $T/T_0$ |
|---|---|
| $10^\circ$ | $1.0019$ |
| $30^\circ$ | $1.0174$ |
| $60^\circ$ | $1.0732$ |
| $90^\circ$ | $1.1803$ |
| $150^\circ$ | $1.7622$ |
| $180^\circ$ | $\infty$ |

![Period of the pendulum relative to the small-amplitude value, as a function of the amplitude: exact result and the first correction $1 + \theta_0^2/16$.](../../../figures/mechanics/oscillations/pendulum-period.svg)

## The separatrix

At $\theta_0 \to 180^\circ$ the pendulum takes an infinite time to approach the unstable upright position. With more energy than $2mgL$ the motion is no longer an oscillation but a full rotation. In the [phase space](../nonlinear-dynamics-and-chaos/phase-space.md) $(\theta, \dot\theta)$ the curve that separates oscillations from rotations is called the **separatrix**; near it the motion is very sensitive to perturbations, which is where chaos first appears when the pendulum is driven.

## Waveform

At large amplitude the motion is no longer sinusoidal: it lingers near the turning points. It is described exactly by the Jacobi elliptic functions, $\sin(\theta/2) = k\,\mathrm{sn}(\omega_0 t, k)$, and contains odd harmonics of the fundamental frequency ([anharmonic oscillations](anharmonic-oscillations.md)).
