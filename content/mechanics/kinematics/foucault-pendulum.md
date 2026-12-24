---
id: mechanics/kinematics/foucault-pendulum
title: "Foucault pendulum"
summary: "The slow rotation of a pendulum's plane of oscillation, which shows the rotation of the Earth."
prerequisites: [mechanics/kinematics/coriolis-force, mechanics/oscillations/simple-pendulum]
tags: [dynamics, rotation, pendulum]
references:
  - title: "Foucault pendulum"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Foucault_pendulum"
    license: "CC-BY-SA-4.0"
    note: "First shown at the Paris Observatory in February 1851; Panthéon pendulum (67 m wire, 28 kg bob, about 11.3 degrees per hour); sidereal day over sin(latitude)."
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
Hang a heavy ball from a long wire, pull it aside, burn the thread that holds it, and watch. The ball swings back and forth, but over the hours the line of its swing creeps round, clockwise in the northern hemisphere. In 1851 Léon Foucault showed this in Paris, first at the Observatory and then at the Panthéon, with a $28\unit{kg}$ bob on a $67\unit{m}$ wire. It was a proof, inside a closed building, that the Earth rotates. The picture to keep is that the pendulum tries to go on swinging in the same direction while the floor turns underneath it. How much of the Earth's rotation the floor takes part in depends on the latitude, and that is the whole content of the formula below.

## The idea at the pole

Put the pendulum at the North Pole. The forces on the bob are gravity and the pull of the wire, and both lie in the vertical plane of the swing. Seen from an inertial frame, nothing can push the bob out of that plane, so the plane keeps its direction among the stars. The ground turns anticlockwise beneath it, once per sidereal day, $T_\text{sid} = 23.93\unit{h}$. Seen from the ground, the plane turns clockwise at the same rate.

At the equator the situation is the opposite. The floor there does not turn about the vertical at all, and the plane of the swing stays put.

## The rate at latitude λ

At latitude $\lambda$ the Earth's angular velocity $\vec\omega$, of magnitude $\omega = 7.292\times10^{-5}\unit{rad/s}$, can be split into a vertical part $\omega\sin\lambda$ and a horizontal part $\omega\cos\lambda$ pointing north, as on the right of the figure. The vertical part turns the floor like a merry-go-round. The horizontal part tips the floor and does not turn it about the vertical. The plane of the swing therefore turns relative to the floor at the rate

$$
\Omega = \omega\sin\lambda ,
$$

in $\mathrm{rad/s}$, clockwise seen from above when $\lambda > 0$ and anticlockwise in the southern hemisphere. A full turn takes

$$
T_\text{F} = \frac{T_\text{sid}}{\sin\lambda} .
$$

![Left: track of the bob seen from above during three oscillations after release from rest at 0, with the turning exaggerated to 18 degrees per oscillation; the true value in Paris is 0.05 degrees. The turning points move clockwise and the track misses the centre slightly. Right: the Earth's angular velocity split into its vertical part $\omega\sin\lambda$, which turns the floor under the pendulum, and its horizontal part $\omega\cos\lambda$.](../../../figures/mechanics/kinematics/foucault-pendulum-precession.svg)

## Derivation with the Coriolis force

The argument above is made precise by the equations of motion. Take $x$ to the east and $y$ to the north, and a [simple pendulum](../oscillations/simple-pendulum.md) of length $l$, in metres. For small swings the bob moves almost horizontally and the wire pulls it back with acceleration $-\omega_0^2(x, y)$, where $\omega_0^2 = g/l$. The horizontal [Coriolis acceleration](coriolis-force.md) is $2\Omega\,(\dot y, -\dot x)$. The [centrifugal force](centrifugal-force.md) is already contained in $g$ and in the direction of the plumb line. Hence

$$
\ddot x = -\omega_0^2x + 2\Omega\dot y, \qquad \ddot y = -\omega_0^2y - 2\Omega\dot x .
$$

What has been left out is the vertical velocity of the bob, which is smaller than the horizontal one by a factor of the order of the swing angle. It is only through that velocity, and through a tiny change in the tension, that $\omega\cos\lambda$ enters.

Combine the two equations by writing the position as one complex number, $\xi = x + iy$. Adding the first equation to $i$ times the second, and using $\dot y - i\dot x = -i(\dot x + i\dot y)$,

$$
\ddot\xi + 2i\Omega\,\dot\xi + \omega_0^2\,\xi = 0 .
$$

Multiplying a complex number by $e^{-i\Omega t}$ turns it clockwise by the angle $\Omega t$. So try $\xi = \eta\,e^{-i\Omega t}$, where $\eta$ is the position seen by someone who turns at that rate. The derivatives are

$$
\dot\xi = (\dot\eta - i\Omega\eta)\,e^{-i\Omega t}, \qquad \ddot\xi = (\ddot\eta - 2i\Omega\dot\eta - \Omega^2\eta)\,e^{-i\Omega t} .
$$

Substituting, the terms in $\dot\eta$ cancel and the terms in $\Omega^2$ add up to $-\Omega^2 + 2\Omega^2 = +\Omega^2$:

$$
\ddot\eta + \left(\omega_0^2 + \Omega^2\right)\eta = 0 .
$$

This is exact for the equations above. In the turning axes the bob is an ordinary harmonic oscillator, so a plane swing stays plane there and, on the floor, turns clockwise at the rate $\Omega$. The correction $\Omega^2$ is utterly negligible: for the Panthéon pendulum $(\Omega/\omega_0)^2 = 2\times10^{-8}$.

## Worked example: Paris

At $\lambda = 48.85^\circ$, $\sin\lambda = 0.753$, so $\Omega = 5.49\times10^{-5}\unit{rad/s}$, which is $11.3^\circ$ per hour, and

$$
T_\text{F} = \frac{23.93}{0.753} = 31.8\unit{h} .
$$

With $l = 67\unit{m}$ the period of the swing is $2\pi\sqrt{l/g} = 16.4\unit{s}$. In one swing there and back the plane turns by $\Omega\times16.4\unit{s} = 9.0\times10^{-4}\unit{rad}$, or $0.05^\circ$. For an amplitude of, say, $a = 3.0\unit{m}$ the turning point moves along the circle by $2.7\unit{mm}$ each time. At the Panthéon a pointer under the bob traced its path in a thin layer of sand, so the audience could watch the line turn. In Palermo, at $38.1^\circ$, a full turn takes $38.8\unit{h}$.

The release leaves a small trace. A bob let go *at rest relative to the floor* has, in the turning axes, a sideways velocity $\Omega a$. There it moves on a very thin ellipse, whose half-width is $a\,\Omega/\omega_0 = 0.43\unit{mm}$. The track misses the centre by this much, as the exaggerated figure shows.

## Why the pendulum must be long

A slightly sideways push at the start does more harm. A real pendulum is not exactly harmonic, and when it moves on an ellipse of half-axes $a$ and $b$ the ellipse itself turns, even without any rotation of the Earth, at the rate

$$
\Omega_\text{sp} \approx \frac38\,\frac{ab}{l^2}\,\omega_0 ,
$$

in the sense in which the bob goes round. (This known result comes from the first correction to small swings and is quoted here without proof.) How large must $b$ be to imitate Foucault's effect in Paris?

| Pendulum | $a$ | $b$ that gives $\Omega_\text{sp} = \Omega$ |
|---|---|---|
| $l = 67\unit{m}$ | $3.0\unit{m}$ | $0.57\unit{m}$ |
| $l = 2.0\unit{m}$ | $0.20\unit{m}$ | $1.3\unit{mm}$ |

On a table-top pendulum an error of a millimetre hides the rotation of the Earth; on a long one it hardly matters. This is why the classic recipe asks for a long wire, small angles, a release by burning a thread, and a suspension that is equally free in all directions. The heavy bob serves another purpose: it loses energy to the air slowly, and the swing lasts for hours.

## Checks and common mistakes

**Limits.** For $\lambda = 90^\circ$, $T_\text{F} = T_\text{sid}$, as at the pole; for $\lambda \to 0$, $T_\text{F} \to \infty$. **Dimensions.** $\Omega$ is $\omega$ times a pure number.

- **"The plane stays fixed among the stars everywhere."** Only at the poles. Elsewhere the direction of the vertical is itself carried round. After one sidereal day the floor is back where it was, yet the plane has turned by $360^\circ\sin\lambda$ relative to it: $271^\circ$ in Paris.
- **"It turns once a day."** That is true only at the poles.
- **Using 24 hours.** The rotation period relative to the stars is the sidereal day.
- **Confusing the two frequencies.** $\omega_0$ depends on the length of the wire; $\Omega$ depends only on the latitude. Neither depends on the mass.

## Connections

This page combines the [Coriolis force](coriolis-force.md) with the [simple pendulum](../oscillations/simple-pendulum.md). It is the cleanest demonstration that the ground is a [non-inertial frame](non-inertial-frames.md). The leftover angle after a closed trip round a circle of latitude is a geometrical effect: it reflects the [curvature](../../geometry/differential-geometry/curvature.md) of the sphere on which the vertical is carried round.
