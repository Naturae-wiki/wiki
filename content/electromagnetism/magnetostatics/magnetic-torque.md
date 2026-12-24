---
id: electromagnetism/magnetostatics/magnetic-torque
title: Torque on current loops
summary: The torque and potential energy of a magnetic moment in an external magnetic field.
prerequisites:
- electromagnetism/magnetostatics/lorentz-force
- electromagnetism/magnetostatics/magnetic-dipole
tags: [electromagnetism, magnetostatics, magnetic-moment, torque, potential-energy, electric-motor]
aliases: [momento meccanico su una spira, momento torcente su una spira, azione di un campo magnetico su una spira]
references:
- title: Magnetic moment
  author: Wikipedia contributors
  url: https://en.wikipedia.org/wiki/Magnetic_moment
  license: CC-BY-SA-4.0
  note: Checked that the torque tends to align the moment with the field, its limits in a non-uniform field, the two models for the force, and the measured moment of the electron.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A compass needle swings round until it points north. A coil in an electric motor turns when a current is sent through it. The needle of an old-fashioned ammeter moves across its scale. In all three a [magnetic moment](magnetic-dipole.md) sits in a magnetic field produced by something else, and the field twists it.

A uniform field does not drag a loop anywhere. The forces on opposite sides of the loop are equal and opposite, so they cancel. But they do not act along the same line, and so they turn the loop, like two hands on a steering wheel. The turning stops when the moment points along the field. This page finds how strong the twist is, and shows that it can be described by an energy that depends only on the angle.

## A rectangular loop

Take a flat rectangular loop with sides $a$ and $b$, in metres, carrying a current $I$ in a uniform field $\vec B$. Its moment $\vec m$ has magnitude $m = Iab$, and $\theta$ is the angle between $\vec m$ and $\vec B$. Place the loop so that the two sides of length $a$ are perpendicular to $\vec B$, as on the left of the figure, where they are seen end on.

The [force on a straight wire](lorentz-force.md) is $I\vec\ell\times\vec B$. Look at the sides in pairs.

- **The sides of length $a$** are perpendicular to the field, and each feels a force $F = IaB$. The currents in them are opposite, so the forces are opposite.
- **The sides of length $b$** also feel opposite forces. These point along the axis of rotation, stretch the loop (or squeeze it, if $\theta > 90^\circ$), and lie on the same line, so they neither move nor turn it.

The net force is zero. The [torque](../../mechanics/angular-momentum/torque.md) about the centre comes from the first pair. Each force acts at a distance $b/2$ from the centre, and the angle between this arm and the force is $\theta$ or $180^\circ - \theta$. So

$$
\tau = 2\cdot\frac b2\,F\sin\theta = IabB\sin\theta = mB\sin\theta
$$

The unit is $\mathrm{N\,m}$. The torque turns $\vec m$ towards $\vec B$ by the shortest way.

![Left: a rectangular loop seen edge on, with the current out of the page at the dot and into the page at the cross. The two equal and opposite forces F turn the moment m clockwise, towards the field B. Right: torque (solid) and energy (dashed) against the angle, both divided by mB; the torque is counted positive when it increases the angle. The dot marks the stable position, where the energy is lowest](../../../figures/electromagnetism/magnetostatics/torque-on-loop.svg)

## A loop of any shape

The magnitude and direction are both contained in one vector formula,

$$
\vec\tau = \vec m\times\vec B
$$

It holds for a closed loop of any shape, flat or not, in a uniform field. To prove it, let $\vec r$ run along the wire, so that the element of wire is $\dd\vec r$.

**The force vanishes.** Both $I$ and $\vec B$ are constant, so they come out of the integral, and $\vec F = I\left(\oint\dd\vec r\right)\times\vec B = 0$, because the steps round a closed path add up to zero. When the total force is zero the torque is the same about every point, and we may choose any origin.

**The torque as two integrals.** Expanding the double [cross product](../../geometry/vector-algebra/cross-product.md),

$$
\vec\tau = I\oint\vec r\times(\dd\vec r\times\vec B) = I\oint(\vec r\cdot\vec B)\,\dd\vec r - I\vec B\oint\vec r\cdot\dd\vec r
$$

**The second is zero.** Since $\vec r\cdot\dd\vec r = \tfrac12\dd(r^2)$, it adds up the changes of $r^2$ over a closed path.

**The first is the area.** The product $(\vec r\cdot\vec B)\,\vec r$ returns to its starting value after one turn, so

$$
\oint(\dd\vec r\cdot\vec B)\,\vec r + \oint(\vec r\cdot\vec B)\,\dd\vec r = 0
$$

Now use the vector area $\vec S = \tfrac12\oint\vec r\times\dd\vec r$ from the page on the magnetic dipole. The identity $(\vec r\times\dd\vec r)\times\vec B = \dd\vec r\,(\vec r\cdot\vec B) - \vec r\,(\dd\vec r\cdot\vec B)$, integrated round the loop, gives $2\vec S\times\vec B$ on the left. On the right, the two terms are equal by the line above, so their sum is $2\oint(\vec r\cdot\vec B)\,\dd\vec r$. Therefore

$$
\vec\tau = I\,\vec S\times\vec B = \vec m\times\vec B
$$

If the field isn't uniform, the formula still gives the torque about the centre of a loop so small that $\vec B$ hardly changes across it.

## Potential energy

Consider a moment of constant magnitude. To turn it slowly from $\theta_1$ to $\theta_2$ against the field an external torque $mB\sin\theta$ is needed, and the work done is

$$
W = \int_{\theta_1}^{\theta_2}mB\sin\theta\,\dd\theta = -mB\cos\theta_2 + mB\cos\theta_1
$$

It depends only on the end positions, so it is the change of a potential energy. Choosing zero at $\theta = 90^\circ$,

$$
U = -mB\cos\theta = -\vec m\cdot\vec B
$$

The minimum, $-mB$, is at $\theta = 0$, which is stable. At $\theta = 180^\circ$ the torque is zero too, but the energy is at its maximum and the smallest push makes the moment turn away. Going from one to the other costs $2mB$.

**What this energy includes.** $U$ gives the right torque for a moment held constant, as in a permanent magnet or an electron. For a loop fed by a battery, turning the loop changes the flux through it and induces an electromotive force. The battery must then do extra work to keep $I$ constant, and $-\vec m\cdot\vec B$ is not the total energy of loop, field and battery. It remains a valid way to calculate the mechanical torque at fixed current.

## Force in a non-uniform field

If the field varies from place to place, so does $U$, and there is a net force. For a small loop with constant $\vec m$ it is minus the [gradient](../../geometry/vector-and-tensor-calculus/gradient.md) of $U$:

$$
\vec F = \nabla(\vec m\cdot\vec B)
$$

We can check this directly on a circular loop of small radius $a$ whose moment lies along the axis $z$ of a field with cylindrical symmetry. The lines of a field that gets stronger along $z$ converge. The flux of $\vec B$ out of a thin disc of radius $a$ and thickness $\dd z$ must be zero, so

$$
2\pi a\,\dd z\,B_\rho + \pi a^2\,\frac{\partial B_z}{\partial z}\,\dd z = 0\quad\Rightarrow\quad B_\rho = -\frac a2\,\frac{\partial B_z}{\partial z}
$$

where $B_\rho$ is the component pointing away from the axis. Only this component gives an axial force on the wire. By the right-hand rule its value is $F_z = -I(2\pi a)B_\rho$, that is

$$
F_z = I\pi a^2\,\frac{\partial B_z}{\partial z} = m\,\frac{\partial B_z}{\partial z}
$$

in agreement with the general formula. An aligned moment is pulled towards the stronger field; an opposed one is pushed out. This is why a magnet first turns a small magnet round and then attracts it.

## Worked examples

**A moving-coil meter.** A coil of $N = 100$ turns and area $2.0\unit{cm}\times3.0\unit{cm}$ carries $1.0\unit{mA}$. Its moment is $m = NIS = 6.0\times10^{-5}\unit{A\,m^2}$. The poles of the magnet are shaped so that the field, $0.25\unit T$, always lies in the plane of the coil. Then $\sin\theta = 1$ at every position and $\tau = 1.5\times10^{-5}\unit{N\,m}$. A spiral spring with constant $\kappa = 1.0\times10^{-5}\unit{N\,m/rad}$ balances it at the angle

$$
\alpha = \frac{NSB}{\kappa}\,I = 1.5\unit{rad} = 86^\circ
$$

The deflection is proportional to the current, which gives an even scale.

**A compass needle.** A thin needle of length $3.0\unit{cm}$ and mass $0.50\unit g$ has moment $m = 0.030\unit{A\,m^2}$ and turns about its middle, with moment of inertia $J = 3.75\times10^{-8}\unit{kg\,m^2}$. The horizontal field of the Earth is taken as $20\unit{\mu T}$. The equation of motion is $J\ddot\theta = -mB\sin\theta \approx -mB\,\theta$ for small angles, a [harmonic oscillator](../../mechanics/oscillations/harmonic-oscillator.md) with

$$
\omega = \sqrt{\frac{mB}{J}} = 4.0\unit{rad/s},\qquad T = \frac{2\pi}{\omega} = 1.6\unit s
$$

Timing the swings of a needle is an old way to compare fields.

**A motor.** A coil with $N = 100$, $S = 80\unit{cm^2}$ and $I = 5.0\unit A$ in a uniform field of $0.40\unit T$ feels at most $\tau = 1.6\unit{N\,m}$. Left alone it would stop at $\theta = 0$. A *commutator*, a rotating switch, reverses the current each time the coil passes that position, so the torque becomes $mB|\sin\theta|$, always in the same sense. Its average is $2/\pi$ of the maximum, $1.0\unit{N\,m}$. At $50$ turns per second this delivers $\tau\omega = 320\unit W$.

**An electron.** The moment of an electron is $9.28\times10^{-24}\unit{J/T}$. In a field of $1.0\unit T$, $2mB = 1.9\times10^{-23}\unit J$, while the thermal energy $k_BT$ at $300\unit K$ is $4.1\times10^{-21}\unit J$, over two hundred times larger. At room temperature thermal agitation leaves only a slight average alignment.

## When the moment carries angular momentum

A compass needle swings through the field direction and back. An electron or a nucleus behaves differently, because its moment is tied to an angular momentum, $\vec m = \gamma\vec L$, with $\gamma$ a constant in $\mathrm{rad/(s\,T)}$. Then $\dd\vec L/\dd t = \vec m\times\vec B$ becomes

$$
\frac{\dd\vec m}{\dd t} = \gamma\,\vec m\times\vec B
$$

The change is perpendicular to both $\vec m$ and $\vec B$. The length of $\vec m$ and its angle to the field stay fixed, and the moment turns about $\vec B$ at the rate $|\gamma|B$, like a [gyroscope](../../mechanics/rigid-body/gyroscope.md) under gravity. This is **Larmor precession**. To align with the field, the moment must lose energy to its surroundings.

## Checks and common mistakes

- **Dimensions.** $mB$ is in $\mathrm{(A\,m^2)(N/(A\,m)) = N\,m = J}$, correct for torque and energy.
- **Torque from energy.** $-\dd U/\dd\theta = -mB\sin\theta$: the minus sign says that the torque reduces $\theta$, as in the figure.
- **Using the wrong angle.** $\theta$ is measured from the *normal* to the loop. When the field lies in the plane of the loop, the torque is largest, not zero.
- **Expecting a uniform field to attract.** It only turns. Attraction needs a gradient.
- **Taking zero torque as stable.** It is zero at $180^\circ$ as well.
- **Forgetting the assumptions.** The loop is rigid, the field is that of *external* sources, and $\vec m$ doesn't change. A piece of soft iron has a moment that depends on the field, and its energy is not $-\vec m\cdot\vec B$.

## Connections

The page applies the [Lorentz force](lorentz-force.md) on a wire to the [magnetic dipole](magnetic-dipole.md). An electric dipole obeys the same formulas with $\vec p$ and $\vec E$. The alignment of atomic moments against thermal agitation produces the *magnetization* of *paramagnetic* materials. Turned by an external force, the same coil becomes a generator, through the *Faraday-Neumann-Lenz law*.
