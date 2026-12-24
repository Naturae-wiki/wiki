---
id: mechanics/gravitation-and-central-forces/reduced-mass
title: "Reduced mass"
summary: "How the two-body problem reduces to one body of mass m1 m2/(m1+m2)."
prerequisites: [mechanics/gravitation-and-central-forces/two-body-problem]
tags: [dynamics, two-body-problem]
references:
  - title: "Light and Matter"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/lm/"
    license: "CC-BY-SA-3.0"
    note: "Section \"The center of mass frame of reference\"."
aliases: [massa ridotta]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Two people on ice hold the ends of a rope, and one of them pulls. Both slide. The gap between them shrinks faster than if either had been nailed to the ground, because the same tension accelerates both ends. For the *gap*, then, the pair behaves like a single body that is easier to move than either person. The **reduced mass** is the inertia of that single body. It lets us replace two bodies acting on each other by one body and a fixed centre, without any approximation, and it enters wherever two things vibrate, orbit or collide.

## Definition

For two bodies of masses $m_1$ and $m_2$, in kilograms, the reduced mass is

$$
\mu = \frac{m_1m_2}{m_1 + m_2}, \qquad\text{or equivalently}\qquad \frac1\mu = \frac1{m_1} + \frac1{m_2} .
$$

The two forms agree because $1/m_1 + 1/m_2 = (m_1 + m_2)/(m_1m_2)$. The second one explains the name and the behaviour. The inverse of a mass measures how readily a body accelerates, and here the two readinesses add. Hence $1/\mu$ is larger than either term, and $\mu$ is *smaller than both masses*.

- **Equal masses:** $\mu = m/2$.
- **One very heavy body:** if $m_2 \gg m_1$, write $\mu = m_1/(1 + m_1/m_2) \approx m_1(1 - m_1/m_2)$. The reduced mass is almost the *lighter* mass, and the heavy body might as well be fixed.

**Dimensions.** A product of two masses divided by a mass is a mass.

![Left: two carts joined by a spring, and one cart of mass $\mu$ tied to a wall by the same spring; the two lengths $r$ obey the same equation. Right: reduced mass divided by the lighter mass, against the ratio of the masses. It rises from one half for equal masses to nearly one.](../../../figures/mechanics/gravitation-and-central-forces/reduced-mass-ratio.svg)

## Where it comes from

Let the bodies be at $\vec r_1$ and $\vec r_2$ and let no external force act. Body 1 pushes body 2 with a force $\vec F$, in newtons; by [Newton's third law](../newtonian-dynamics/newtons-laws.md) body 2 pushes body 1 with $-\vec F$. The equations of motion are

$$
m_1\ddot{\vec r}_1 = -\vec F, \qquad m_2\ddot{\vec r}_2 = \vec F .
$$

Divide each by its mass and subtract the first from the second. For the separation $\vec r = \vec r_2 - \vec r_1$,

$$
\ddot{\vec r} = \ddot{\vec r}_2 - \ddot{\vec r}_1 = \frac{\vec F}{m_2} + \frac{\vec F}{m_1} = \frac{\vec F}{\mu}
\quad\Rightarrow\quad \mu\,\ddot{\vec r} = \vec F .
$$

If $\vec F$ depends only on $\vec r$, this is a closed equation: Newton's second law for one body of mass $\mu$ at position $\vec r$ from a fixed centre. The third law is essential, since it is what lets the two accelerations add with the same $\vec F$. The other half of the motion, that of the centre of mass, is followed in the [two-body problem](two-body-problem.md).

## Energy and angular momentum

The reduced mass also carries the kinetic energy of the relative motion. In the [centre-of-mass frame](../newtonian-dynamics/center-of-mass-frame.md) the momenta are opposite, so with $M = m_1 + m_2$ and relative velocity $\vec v = \dot{\vec r}$ the two velocities are

$$
\vec v_1 = -\frac{m_2}{M}\,\vec v, \qquad \vec v_2 = \frac{m_1}{M}\,\vec v .
$$

Their difference is $\vec v$ and the total momentum is zero, as required. Then

$$
K^* = \tfrac12m_1\frac{m_2^2}{M^2}v^2 + \tfrac12m_2\frac{m_1^2}{M^2}v^2 = \tfrac12\,\frac{m_1m_2(m_2 + m_1)}{M^2}\,v^2 = \tfrac12\mu v^2 .
$$

The same algebra with $\vec r_i$ and $\vec v_i$ in place of $v^2$ gives $\vec L^* = \mu\,\vec r\times\vec v$. This energy is also the part of the kinetic energy that a collision can turn into something else, because the motion of the centre of mass must survive. When a $1\unit{kg}$ ball strikes an identical one at rest, $\mu = 0.5\unit{kg}$: at most half of the kinetic energy can be lost, and a perfectly [inelastic collision](../newtonian-dynamics/inelastic-collisions.md) loses just that half.

## Worked example: two carts and a spring

Carts of $m_1 = 0.30\unit{kg}$ and $m_2 = 0.60\unit{kg}$ on a frictionless track are joined by a spring of constant $k = 80\unit{N/m}$. The spring is stretched by $x = 6.0\unit{cm}$ and both carts are released from rest. The stretch obeys $\mu\ddot x = -kx$, a [harmonic oscillator](../oscillations/harmonic-oscillator.md), with

$$
\mu = \frac{0.30\cdot0.60}{0.90} = 0.20\unit{kg}, \qquad \omega = \sqrt{\frac k\mu} = 20\unit{rad/s}, \qquad T = \frac{2\pi}{\omega} = 0.314\unit{s}.
$$

If the heavier cart were clamped, the lighter one would take $2\pi\sqrt{0.30/80} = 0.385\unit{s}$: freeing the other end makes the oscillation faster. The largest relative speed is $\omega x = 1.2\unit{m/s}$, shared in inverse proportion to the masses: $0.80\unit{m/s}$ for the light cart and $0.40\unit{m/s}$ for the heavy one.

**Check.** The initial energy is $\tfrac12kx^2 = 0.144\unit{J}$. When the spring passes through its natural length, $\tfrac12\cdot0.30\cdot0.80^2 + \tfrac12\cdot0.60\cdot0.40^2 = 0.096 + 0.048 = 0.144\unit{J}$, which is also $\tfrac12\mu\cdot1.2^2$.

## Measuring isotopes

Isotopes have the same electric forces but different masses, so $\mu$ is what tells them apart.

**Molecules.** A diatomic molecule vibrates like the two carts, with frequency proportional to $\sqrt{k/\mu}$. In atomic mass units, $\mu = 0.980$ for hydrogen chloride ($^1\mathrm H\,^{35}\mathrm{Cl}$) and $1.904$ when deuterium replaces hydrogen. With the same bond stiffness, the frequencies should differ by a factor $\sqrt{1.904/0.980} = 1.394$. Using $\mu \approx m_\text{H}$, the light atom, already gives a good estimate, because chlorine is $35$ times heavier.

**Hydrogen atoms.** The energy levels of a one-electron atom are proportional to the reduced mass of electron and nucleus. For ordinary hydrogen, with $m_p = 1836\,m_e$, $\mu = m_e/(1 + 1/1836) = 0.99946\,m_e$; for deuterium, with a nucleus about twice as heavy, $\mu = 0.99973\,m_e$. Every deuterium line is therefore shifted to a wavelength shorter by $2.7$ parts in ten thousand, or $0.18\unit{nm}$ for the red line at $656.3\unit{nm}$. That faint companion line is how deuterium was discovered in 1931.

## Common mistakes and limits

- **Replacing the masses inside the force.** For gravity the equation is $\mu\ddot{\vec r} = -(Gm_1m_2/r^2)\,\vers r$. The force still contains the real masses; $\mu$ replaces the mass only on the left. Dividing by $\mu$ leaves $\ddot{\vec r} = -(GM/r^2)\,\vers r$ with the *total* mass $M$, which is why Kepler's third law reads $T^2 = 4\pi^2a^3/(GM)$.
- **Thinking of $\mu$ as a real body.** No object of mass $\mu$ exists, and none sits at the end of $\vec r$ in the centre-of-mass frame.
- **Mixing it up with the total mass.** The centre of mass moves with $M$; the separation moves with $\mu$. For two equal masses the two differ by a factor of four.
- **Using it with external forces.** The derivation needs an isolated pair. A uniform gravitational field is harmless, since it accelerates both bodies equally and cancels in the subtraction; other external fields generally do not.
- **Extending it to three bodies.** There is no single separation there, and the [three-body problem](three-body-problem.md) does not reduce this way.

## Connections

The reduced mass is the tool that turns the [two-body problem](two-body-problem.md) into motion under a [central force](central-forces.md). It is the mass that appears in the [effective potential](effective-potential.md) and in the formulas for [orbits](orbits.md). For planets the correction is small: for the Sun and Jupiter, $m_1/m_2$ is $1/1047$, and $T^2$ changes by about $0.1\,\%$.
