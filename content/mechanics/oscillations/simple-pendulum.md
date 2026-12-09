---
id: mechanics/oscillations/simple-pendulum
title: "Simple pendulum"
summary: "The pendulum for small amplitudes: period 2 pi sqrt(l/g) and its independence of mass."
prerequisites: [mechanics/oscillations/harmonic-oscillator, mechanics/newtonian-dynamics/weight]
tags: [oscillations, pendulum, gravity]
references:
  - title: "Light and Matter"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/lm/"
    license: "CC-BY-SA-3.0"
    note: "Section \"Period is approximately independent of amplitude, if the amplitude is small.\"."
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 5.5 \"Simple Harmonic Motion\": the simple pendulum."
aliases: [pendolo semplice]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
A **simple pendulum** is a point mass $m$ hanging from a massless, inextensible string of length $L$, swinging in a vertical plane. For small swings it is a harmonic oscillator whose period depends only on $L$ and $g$.

## Equation of motion

Let $\theta$ be the angle from the vertical. The tension acts along the string and has no torque about the pivot; gravity has torque $-mgL\sin\theta$. With the [angular momentum theorem](../angular-momentum/angular-momentum-theorem.md), $mL^2\ddot\theta = -mgL\sin\theta$:

$$
\ddot\theta = -\frac gL\sin\theta
$$

The mass cancels, a consequence of the equality of [inertial and gravitational mass](../newtonian-dynamics/inertial-and-gravitational-mass.md).

## Small oscillations

For small angles $\sin\theta \approx \theta$ (in radians), and the equation becomes that of the [harmonic oscillator](harmonic-oscillator.md):

$$
\ddot\theta = -\omega_0^2\theta, \qquad \omega_0 = \sqrt{\frac gL}, \qquad T = 2\pi\sqrt{\frac Lg}
$$

The solution is $\theta(t) = \theta_0\cos(\omega_0 t + \varphi)$.

- The period does not depend on the mass, nor (for small amplitudes) on the amplitude: Galileo's **isochronism**, the basis of pendulum clocks.
- A "seconds pendulum", whose swing from one side to the other takes $1\unit{s}$ ($T = 2\unit{s}$), has $L = g/\pi^2 \approx 0.994\unit{m}$.

![Simple pendulum: the component $mg\sin\theta$ of gravity along the arc pulls the bob back towards the vertical.](../../../figures/mechanics/oscillations/simple-pendulum.svg)

## Accuracy of the approximation

The relative error of $\sin\theta \approx \theta$ is about $\theta^2/6$; the actual period is longer by approximately $\theta_0^2/16$: $0.05\,\%$ at $5^\circ$, $0.2\,\%$ at $10^\circ$, $1.7\,\%$ at $30^\circ$. The exact treatment is in [large-amplitude pendulum](large-amplitude-pendulum.md).

## Measuring g

Since $g = 4\pi^2L/T^2$, a pendulum measures $g$ from a length and a time. **Example.** $L = 1.200\unit{m}$, 20 oscillations in $43.95\unit{s}$: $T = 2.1975\unit{s}$, $g = 4\pi^2\cdot1.200/2.1975^2 \approx 9.81\unit{m/s^2}$. Measured with precision, $g$ varies from place to place, which geophysicists use to map density variations under the ground.

## Tension

The tension is not constant. At angle $\theta$ with speed $v$, the radial equation gives $T_\text{s} = mg\cos\theta + mv^2/L$, largest at the bottom of the swing.

## Real pendulums

A real pendulum is a rigid body: its period depends on its moment of inertia ([physical pendulum](physical-pendulum.md)). Air drag and friction at the pivot slowly reduce the amplitude ([damped oscillator](damped-oscillator.md)); in a clock an escapement mechanism restores the lost energy each swing.
