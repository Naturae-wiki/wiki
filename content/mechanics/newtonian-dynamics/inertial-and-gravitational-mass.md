---
id: mechanics/newtonian-dynamics/inertial-and-gravitational-mass
title: "Inertial and gravitational mass"
summary: "The two meanings of mass and the experimental evidence that they are proportional."
prerequisites: [mechanics/newtonian-dynamics/newtons-laws]
tags: [dynamics, mass, gravity]
references:
  - title: "Simple Nature"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/sn/"
    license: "CC-BY-SA-3.0"
    note: "Ch. 1, sections \"Mass\" and \"Equivalence of Gravitational and Inertial Mass\"."
  - title: "Equivalence principle"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Equivalence_principle"
    license: "CC-BY-SA-4.0"
    note: "Table of tests of the weak form: Newton, Bessel, Eötvös, Roll–Krotkov–Dicke, Schlamminger et al. and MICROSCOPE, with years and approximate sensitivities."
aliases: [massa inerziale e massa gravitazionale]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
A bowling ball is hard to throw and hard to lift. These look like one property, but they are two. It is hard to throw because it resists being accelerated, and that would be just as true far from any planet. It is hard to lift because the Earth pulls on it, and that has nothing to do with how fast anything changes speed. Mechanics uses the word "mass" for both. **Inertial mass** measures resistance to acceleration; **gravitational mass** measures the strength of the pull of gravity. Nothing in Newton's laws of motion requires the two to be related. Experiment shows that they are proportional, to an extraordinary precision, and that is why bodies of every kind fall together.

## Inertial mass

[Newton's second law](newtons-laws.md) defines it: a force $\vec F$, in newtons, gives a body the acceleration

$$
\vec a = \frac{\vec F}{m_\text{i}} ,
$$

where $m_\text{i}$, in kilograms, is the inertial mass. It can be compared without any use of gravity. Put two carts, initially at rest on a level frictionless track, with a compressed spring between them, and release them. By [conservation of momentum](conservation-of-momentum.md) the total stays zero, so $m_{\text{i}1}v_1 = m_{\text{i}2}v_2$, with $v_1$ and $v_2$ the final speeds, and

$$
\frac{m_{\text{i}2}}{m_{\text{i}1}} = \frac{v_1}{v_2} .
$$

If one cart leaves at $0.40\unit{m/s}$ and the other at $0.25\unit{m/s}$, the second has $1.6$ times the inertial mass of the first. The track must be level so that the weight plays no part.

A second method is the *inertia balance*: a body fixed to a spring of constant $k$ and oscillating horizontally has the period $2\pi\sqrt{m_\text{i}/k}$ of a [harmonic oscillator](../oscillations/harmonic-oscillator.md), if the spring and holder are light. It works in a spacecraft in orbit, where an ordinary scale reads zero.

## Gravitational mass

In [universal gravitation](../gravitation-and-central-forces/universal-gravitation.md) mass appears in another role. The force on a small body at a distance $r$ from the centre of a planet is

$$
W = \frac{GM}{r^2}\,m_\text{g} = m_\text{g}\,g_0 ,
$$

where $G$ is the gravitational constant, $M$ the mass of the planet and $m_\text{g}$ the **gravitational mass** of the body, which plays the part that electric charge plays in electrostatics. The factor $g_0$, in $\mathrm{N/kg}$, is the field strength and does not depend on the body. A balance with two pans compares the pulls on the two sides, so it compares gravitational masses.

Strictly, there are two gravitational roles: feeling a field (*passive*) and producing one (*active*). Newton's third law links them. If bodies 1 and 2 pull on each other with equal forces, the ratio of active to passive mass must be the same for both, so one symbol is enough.

## What proportionality means

Let gravity be the only force. Putting $W$ into the second law,

$$
m_\text{i}\,a = m_\text{g}\,g_0 \quad\Longrightarrow\quad a = \frac{m_\text{g}}{m_\text{i}}\,g_0 .
$$

If all bodies fall with the same acceleration at a given place, then $m_\text{g}/m_\text{i}$ is the same number for all of them. The number itself has no meaning: multiplying every gravitational mass by a factor $s$ and dividing $G$ by $s^2$ leaves every force unchanged. We therefore choose units in which the ratio is $1$, write a single $m$, and call $g_0$ the [free-fall acceleration](../kinematics/free-fall.md) $g$. What is *not* a choice is that the ratio is universal. Lead, water and wood could have had different ones, and then no choice of units would have helped.

A departure is described by comparing two bodies $A$ and $B$. The **Eötvös parameter** is

$$
\eta = \frac{2\,|a_A - a_B|}{a_A + a_B} ,
$$

a pure number, zero if the two fall alike.

## Testing it with pendulums

Dropping things is a poor test: falls are short and air interferes. A pendulum falls slowly and repeatedly. For a bob on a string of length $L$, the force along the arc at angle $\theta$ is $-m_\text{g}g_0\sin\theta$ and the acceleration $L\ddot\theta$, so for small angles

$$
m_\text{i}L\ddot\theta = -m_\text{g}g_0\,\theta \quad\Longrightarrow\quad T = 2\pi\sqrt{\frac{m_\text{i}}{m_\text{g}}\,\frac L{g_0}} .
$$

The mass drops out of the usual formula for the [simple pendulum](../oscillations/simple-pendulum.md) only because the two masses are proportional. Newton compared pendulums with bobs of different materials and found equal periods.

**Worked example.** How well can this be done? Take two pendulums of equal length $L = 2.00\unit{m}$, for which $T = 2.84\unit{s}$ with $g_0 = 9.81\unit{N/kg}$. Suppose that $m_\text{i}/m_\text{g}$ is larger by one part in a thousand for the second bob. Since $T$ goes as the square root, its period is longer by half that fraction: $\Delta T = 2.84\times5.0\times10^{-4} = 1.4\unit{ms}$. This is invisible in one swing. But the delay accumulates. After $1000$ full swings, about $47$ minutes, it amounts to $1.4\unit{s}$, half a period, and two pendulums started together are now swinging in opposite directions. Staying in step that long would show that the ratios agree to much better than $10^{-3}$. The practical limits are friction, which stops the swing, and the lengths, which must be equal to the same precision.

## Eötvös and the torsion balance

For a body hanging at rest on the turning Earth both masses matter at once. Treat the Earth as a sphere. Gravity pulls it towards the centre with $m_\text{g}g_0$. In the frame of the ground there is also the [centrifugal force](../kinematics/centrifugal-force.md), an effect of inertia, which at latitude $\lambda$ is $m_\text{i}\,\omega^2R\cos\lambda$, directed away from the axis, with $\omega = 7.29\times10^{-5}\unit{rad/s}$ and $R = 6.37\times10^6\unit{m}$. Its component along the ground, towards the equator, is $m_\text{i}\,\omega^2R\cos\lambda\sin\lambda$. A plumb line therefore leans away from the direction of the centre by the small angle

$$
\varepsilon \approx \frac{m_\text{i}}{m_\text{g}}\,\frac{\omega^2R\cos\lambda\sin\lambda}{g_0} ,
$$

which at $\lambda = 45^\circ$ is $0.0169/9.8 = 1.7\times10^{-3}\unit{rad}$, or $0.10^\circ$. If two materials had different ratios, their plumb lines would lean differently.

![Left: forces on a body hanging at latitude $\lambda = 45$ degrees, seen from the turning Earth, with the centrifugal force much enlarged. Gravity (solid) is proportional to the gravitational mass, the centrifugal force (dashed) to the inertial mass, so the direction of the plumb line depends on their ratio. Right: the largest relative difference in free fall still allowed after a series of tests, by year.](../../../figures/mechanics/newtonian-dynamics/inertial-gravitational-mass-tests.svg)

Loránd Eötvös hung two different materials from the ends of a horizontal rod on a fine wire. If their ratios differed, the horizontal forces on the two ends would not match, and with the rod lying east–west they would twist the wire. Turning the whole apparatus by $180^\circ$ would reverse the twist, so a real effect could be told from a crooked wire. For $30\unit{g}$ of each material and $\eta = 10^{-9}$, the difference in force is $0.030\times0.0169\times10^{-9} = 5\times10^{-13}\unit{N}$, within reach of a [torsion pendulum](../oscillations/torsion-pendulum.md). He found no difference at the level of a few parts in $10^9$. Later torsion balances reached about $2\times10^{-13}$, and the MICROSCOPE satellite, comparing two test masses in orbit, a few parts in $10^{15}$. No violation has been found.

## Common mistakes

- **"Heavier bodies fall faster because gravity pulls harder."** The pull is larger, and so is the inertia, in the same ratio.
- **"The equality is a matter of definition."** Setting the ratio to $1$ is a choice of units. That one choice works for every material is a fact.
- **Confusing gravitational mass with [weight](weight.md).** The weight changes from the Earth to the Moon; $m_\text{g}$ does not.
- **"In orbit bodies have no mass."** They have no apparent weight, but it takes the same force as on the ground to accelerate them.
- **Testing the law with a feather in air.** Drag, not a difference between the two masses, makes it lag.

## Connections

In Newtonian mechanics the proportionality is an unexplained coincidence; the theory would work as well without it. Einstein took it as a clue. If everything falls alike, then in a small freely falling laboratory gravity seems to disappear, which is the starting point of the [equivalence principle](../../relativity/foundations-of-general-relativity/equivalence-principle.md) and of describing gravity as the geometry of spacetime.
