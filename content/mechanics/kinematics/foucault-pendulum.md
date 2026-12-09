---
id: mechanics/kinematics/foucault-pendulum
title: "Foucault pendulum"
summary: "The slow rotation of a pendulum's plane of oscillation, which shows the rotation of the Earth."
prerequisites: [mechanics/kinematics/coriolis-force, mechanics/oscillations/simple-pendulum]
tags: [dynamics, rotation, pendulum]
references:
  - title: "Simple Nature"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/sn/"
    license: "CC-BY-SA-3.0"
    note: "Ch. 1, section \"Galilean Relativity\": mention of the Foucault pendulum as evidence of the Earth's rotation."
aliases: [pendolo di Foucault]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
A long pendulum free to swing in any vertical plane slowly changes its plane of oscillation relative to the ground. In 1851 Léon Foucault used this effect, in the Panthéon in Paris, to show the rotation of the Earth without looking at the sky.

## The idea at the pole

At the North Pole the Earth rotates once per sidereal day under the pendulum. Seen from an inertial frame, nothing makes the plane of oscillation turn: the forces on the bob (gravity and the tension in the wire) both lie in that plane. Seen from the ground, the plane therefore turns once per day, clockwise when viewed from above.

## At latitude λ

Only the vertical component of the Earth's angular velocity, $\omega\sin\lambda$, rotates the horizontal plane of the local ground. The plane of oscillation therefore precesses at the rate

$$
\Omega = \omega\sin\lambda
$$

clockwise in the northern hemisphere, counterclockwise in the southern one, and not at all on the equator. The period of a full turn is

$$
T_\text{F} = \frac{T_\text{sid}}{\sin\lambda}, \qquad T_\text{sid} \approx 23.93\unit{h}
$$

**Example.** In Paris, $\lambda \approx 48.85^\circ$: $T_\text{F} \approx 23.93/0.753 \approx 31.8\unit{h}$. In Palermo, $\lambda \approx 38.1^\circ$: about $38.8\unit{h}$.

## Derivation with the Coriolis force

For small oscillations of a pendulum of length $l$ the bob moves almost horizontally. With $x$ east and $y$ north, the horizontal equations including the horizontal part of the [Coriolis force](coriolis-force.md) are

$$
\ddot x = -\omega_0^2 x + 2\Omega\,\dot y, \qquad \ddot y = -\omega_0^2 y - 2\Omega\,\dot x
$$

with $\omega_0^2 = g/l$ and $\Omega = \omega\sin\lambda$. In complex form, $\xi = x + iy$:

$$
\ddot\xi + 2i\Omega\,\dot\xi + \omega_0^2\,\xi = 0
$$

Substituting $\xi = \eta\,e^{-i\Omega t}$ and neglecting $\Omega^2 \ll \omega_0^2$ gives $\ddot\eta + \omega_0^2\eta = 0$: the ordinary [simple pendulum](../oscillations/simple-pendulum.md) in a frame that turns at the rate $-\Omega$, i.e. clockwise in the northern hemisphere.

## Practical requirements

Because $\Omega$ is tiny ($\approx 10^{-4}\unit{rad/s}$), the pendulum must be long (tens of metres) with a heavy bob, so that it keeps swinging for hours, and it must be started without any sideways velocity. Otherwise the slight ellipticity of the motion produces a spurious precession that can mask the effect.
