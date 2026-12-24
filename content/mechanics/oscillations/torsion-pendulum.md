---
id: mechanics/oscillations/torsion-pendulum
title: "Torsion pendulum"
summary: "Angular oscillations under an elastic restoring torque, as in the Cavendish balance."
prerequisites: [mechanics/oscillations/harmonic-oscillator, mechanics/rigid-body/fixed-axis-rotation]
tags: [oscillations, rotation, elasticity]
aliases: [pendolo di torsione]
references:
  - title: "Cavendish experiment"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Cavendish_experiment"
    license: "CC-BY-SA-4.0"
    note: "Apparatus, masses and distances, periods, deflection, date, Michell's design, density of the Earth 5.448 times water, no value of G stated by Cavendish."
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Hang a plate from a thin wire, turn it a little and let go. It turns back, overshoots, and keeps rotating to and fro about the wire. Nothing swings sideways and gravity plays practically no part: what pulls the plate back is the wire's resistance to being twisted. This is the **torsion pendulum**. The picture is that of a mass on a spring with every quantity replaced by its rotational partner: angle for displacement, torque for force, moment of inertia for mass. Because a thin wire twists so easily, the device responds to extremely weak torques, and it has measured some of the faintest forces in physics.

## Equation of motion

Let $\theta$ be the angle, in radians, by which the body is turned from rest, and $I$ its [moment of inertia](../rigid-body/moment-of-inertia.md) about the axis of the wire, in $\mathrm{kg\,m^2}$. For an elastic wire the restoring torque is proportional to the twist,

$$
\tau = -\kappa\,\theta ,
$$

where $\kappa$ is the **torsion constant** of the wire, in $\mathrm{N\,m/rad}$. The law of [rotation about a fixed axis](../rigid-body/fixed-axis-rotation.md), $I\ddot\theta = \tau$, gives

$$
\ddot\theta + \frac\kappa I\,\theta = 0 .
$$

This is the equation of the [harmonic oscillator](harmonic-oscillator.md), so $\theta = \theta_0\cos(\omega_0t + \varphi)$, with amplitude $\theta_0$, phase $\varphi$ and

$$
\omega_0 = \sqrt{\frac\kappa I}, \qquad T = \frac{2\pi}{\omega_0} = 2\pi\sqrt{\frac I\kappa} .
$$

**Dimensions.** $\mathrm{N\,m} = \mathrm{kg\,m^2/s^2}$ and the radian is a pure number, so $I/\kappa$ is in $\mathrm{s^2}$.

A [simple pendulum](simple-pendulum.md) is harmonic only for small angles, because its restoring torque goes as $\sin\theta$. Here the torque follows $\theta$ itself, and the period stays independent of the amplitude as long as the wire remains elastic, which for a long thin wire may include whole turns. The value of $g$ does not appear.

## Where the torsion constant comes from

Take a round wire of radius $a$ and length $\ell$ whose lower end is turned by $\theta$. A straight line drawn along its surface becomes a helix, as on the left of the figure. The bottom of the line moves sideways by $a\theta$ over the length $\ell$, so it tilts by the small angle $a\theta/\ell$. Inside the wire, at distance $r$ from the axis, the tilt is $r\theta/\ell$. This is a **shear**: neighbouring cross-sections slide round over each other.

The material resists with a tangential force per unit area proportional to the shear, $\sigma = \mu\,r\theta/\ell$, where $\mu$ is the **shear modulus** in pascals. (It is often written $G$; that letter is kept here for the gravitational constant.) A ring between $r$ and $r + \dd r$ has area $2\pi r\,\dd r$ and lever arm $r$, so it contributes the torque

$$
\dd\tau = \frac{\mu r\theta}\ell\cdot2\pi r\,\dd r\cdot r = \frac{2\pi\mu\theta}\ell\,r^3\,\dd r .
$$

Adding the rings from $0$ to $a$, with $\int_0^ar^3\,\dd r = a^4/4$, gives a torque of size $\kappa\theta$ with

$$
\kappa = \frac{\pi\mu a^4}{2\ell} .
$$

The fourth power matters most. Halving the radius divides $\kappa$ by $16$, while the load the wire can carry falls only by $4$. That is why sensitive balances use the finest fibre that will hold the weight.

![Left: a wire of length $\ell$ and radius $a$, drawn very thick, twisted by an angle $\theta$ by the disc below. A line drawn straight along the wire is tilted by the shear angle $a\theta/\ell$. Right: a torsion balance seen from above, not to scale. Large masses $M$ attract the small ones $m$ with forces $F$ that turn the rod by $\theta$ from its rest position (dashed).](../../../figures/mechanics/oscillations/torsion-wire-and-cavendish.svg)

## Worked example: a disc on a steel wire

A uniform disc of mass $1.0\unit{kg}$ and radius $10\unit{cm}$ hangs by its centre from a steel wire with $\ell = 1.0\unit{m}$, $a = 0.50\unit{mm}$ and $\mu = 8.0\times10^{10}\unit{Pa}$.

- **Moment of inertia.** $I = \tfrac12(1.0)(0.10)^2 = 5.0\times10^{-3}\unit{kg\,m^2}$.
- **Torsion constant.** $\kappa = \pi(8.0\times10^{10})(5.0\times10^{-4})^4/2 = 7.9\times10^{-3}\unit{N\,m/rad}$.
- **Period.** $T = 2\pi\sqrt{5.0\times10^{-3}/7.85\times10^{-3}} = 5.0\unit{s}$.

With a wire half as thick, $\kappa$ is $16$ times smaller and the period four times longer, $20\unit{s}$. As for the elastic limit, one full turn shears the surface of the thicker wire by $2\pi a/\ell = 0.3\,\%$, more than ordinary mild steel stands without deforming permanently, roughly $0.2\,\%$ (hard-drawn wire stands more). On a wire this thick, a safe swing is a fraction of a turn.

**Measuring moments of inertia.** Solving for $I$ gives $I = \kappa T^2/4\pi^2$. In practice $\kappa$ is eliminated by comparison. Time the empty holder ($T_\text{h}$), then the holder with a body of known moment $I_\text{ref}$ ($T_\text{ref}$), then with the unknown body ($T_x$). Moments of inertia about the same axis add, and each is proportional to $T^2$, so

$$
I_x = I_\text{ref}\,\frac{T_x^2 - T_\text{h}^2}{T_\text{ref}^2 - T_\text{h}^2} .
$$

With $T_\text{h} = 3.00\unit{s}$, $T_\text{ref} = 4.00\unit{s}$, $T_x = 5.00\unit{s}$ and $I_\text{ref} = 2.0\times10^{-3}\unit{kg\,m^2}$, the result is $I_x = 2.0\times10^{-3}\times16/7 = 4.6\times10^{-3}\unit{kg\,m^2}$.

## The torsion balance

Used statically, the same device weighs torques. A steady external torque $\tau_\text{ext}$ turns the body until $\kappa\theta = \tau_\text{ext}$. The constant $\kappa$ of a very fine fibre is hard to measure directly, but the free oscillation reveals it: $\kappa = 4\pi^2I/T^2$. Therefore

$$
\theta = \frac{\tau_\text{ext}}\kappa = \frac{\tau_\text{ext}\,T^2}{4\pi^2I} .
$$

A sensitive balance is a slow one: for given $I$, doubling the period makes the deflection four times larger.

**Weighing the Earth.** In 1797–98 Henry Cavendish used a balance devised by John Michell: a rod about $L = 1.83\unit{m}$ long with a lead ball of $m = 0.73\unit{kg}$ at each end, and two balls of $M = 158\unit{kg}$ whose centres came within $d = 0.225\unit{m}$ of the small ones. Each small ball feels $F = GMm/d^2$ at a distance $L/2$ from the axis, so $\tau_\text{ext} = 2F\cdot L/2 = FL$. Neglecting the rod, $I = 2m(L/2)^2 = \tfrac12mL^2$. Inserting both in the formula for $\theta$ and solving for $G$, the mass $m$ cancels:

$$
G = \frac{2\pi^2Ld^2\theta}{MT^2} .
$$

His first wire gave a period of about $15$ minutes, and the ends of the rod moved about $4.1\unit{mm}$ from rest, that is $\theta = 4.1\times10^{-3}/0.915 = 4.5\times10^{-3}\unit{rad}$. With $T = 900\unit{s}$ the formula gives $G \approx 6.4\times10^{-11}\unit{N\,m^2/kg^2}$, about four per cent below the modern $6.67\times10^{-11}$: good for an estimate that leaves out the rod and the pull of each large ball on the far small one. The force is about $1.5\times10^{-7}\unit{N}$, some fifty million times smaller than the weight of the small ball. Cavendish himself reported the mean density of the Earth, $5.45$ times that of water, and not $G$.

## Common mistakes and limits

- **Using the moment of inertia about the wrong axis.** $I$ is taken about the line of the wire, and the body must hang with its centre of mass on that line.
- **Confusing $\kappa$ with a spring constant $k$.** $\kappa$ is a torque per radian, not a force per metre.
- **Putting the diameter in $a^4$.** This makes $\kappa$ too large by a factor $16$.
- **Ignoring other motions.** The body can also swing like an ordinary pendulum. In a delicate balance this must be damped, and air currents and temperature drifts must be kept out.
- **Forgetting friction.** Air and the inner friction of the wire make the oscillation decay, as in the [damped oscillator](damped-oscillator.md).

## Connections

This page joins the [harmonic oscillator](harmonic-oscillator.md) to rotation about an axis. When gravity supplies the torque instead of a wire, the body is a [physical pendulum](physical-pendulum.md). The balance wheel of a mechanical watch obeys the same equation, although its spiral spring works mainly by bending. Torsion balances measured the constant in [universal gravitation](../gravitation-and-central-forces/universal-gravitation.md) and give some of the sharpest tests that [inertial and gravitational mass](../newtonian-dynamics/inertial-and-gravitational-mass.md) are proportional.
