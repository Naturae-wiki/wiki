---
id: mechanics/rigid-body/eulers-equations
title: Euler's equations
summary: The equations of motion of a rigid body in its principal-axes frame, describing free rotation.
prerequisites: [mechanics/rigid-body/principal-axes-of-inertia]
tags: [rigid-body, rotation, torque-free]
aliases: [equazioni di Eulero]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
references:
  - title: "Chandler wobble"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Chandler_wobble
    license: CC-BY-SA-4.0
    note: "Observed period 433 days, 305 days predicted for a rigid Earth, and the reason for the difference."
---
For a wheel on a fixed axle, torque equals moment of inertia times angular acceleration. What replaces this law when the body is free to turn in any direction, like a thrown phone or a satellite? The torque still equals the rate of change of the angular momentum, but there is a difficulty: seen from the ground, the mass is constantly being rearranged, so the [inertia tensor](inertia-tensor.md) changes from moment to moment. Euler's way out is to ride on the body. In axes attached to it the inertia is constant. The price is an extra term, because those axes are turning. The result is three equations for the components of the angular velocity along the body's own axes, and they contain a surprise: a free body with no torque on it can still change the way it spins.

## Statement

Let $I_1, I_2, I_3$ be the principal moments of the body, in $\mathrm{kg\,m^2}$, about its centre of mass or about a fixed point. Let $\omega_1, \omega_2, \omega_3$, in $\mathrm{rad/s}$, be the components of the angular velocity along the [principal axes](principal-axes-of-inertia.md), which turn with the body, and $\tau_1, \tau_2, \tau_3$, in $\mathrm{N\,m}$, those of the total external torque about the same point. Then

$$
\begin{aligned}
I_1\dot\omega_1 &= (I_2 - I_3)\,\omega_2\omega_3 + \tau_1,\\
I_2\dot\omega_2 &= (I_3 - I_1)\,\omega_3\omega_1 + \tau_2,\\
I_3\dot\omega_3 &= (I_1 - I_2)\,\omega_1\omega_2 + \tau_3 .
\end{aligned}
$$

Each line follows from the one before by the cyclic change $1\to2\to3\to1$. For rotation about one principal axis only, the products vanish and the familiar $I\dot\omega = \tau$ returns.

## Derivation

In an inertial frame $\dd\vec L/\dd t = \vec\tau$. The rate of change of a vector seen from the ground and the rate seen from the body differ by the motion of the body's axes ([rotating reference frames](../kinematics/rotating-reference-frames.md)):

$$
\left(\frac{\dd\vec L}{\dd t}\right)_\text{inertial} = \left(\frac{\dd\vec L}{\dd t}\right)_\text{body} + \vec\omega\times\vec L = \vec\tau .
$$

Along the principal axes $L_a = I_a\omega_a$ with constant $I_a$, so the first term on the right has components $I_a\dot\omega_a$. The first component of the cross product is

$$
\omega_2L_3 - \omega_3L_2 = \omega_2I_3\omega_3 - \omega_3I_2\omega_2 = (I_3 - I_2)\,\omega_2\omega_3 .
$$

Hence $I_1\dot\omega_1 + (I_3 - I_2)\,\omega_2\omega_3 = \tau_1$, which is the first equation. The other two follow by the cyclic change.

**Checks.** The terms $I\dot\omega$ and $I\omega^2$ both have dimensions $[M][L]^2[T]^{-2}$, those of a torque. For a sphere all the differences vanish and $\vec\tau = I\dot{\vec\omega}$ holds in every direction.

## Two conserved quantities

With no torque, multiply the three equations by $\omega_1$, $\omega_2$, $\omega_3$ and add. Each right-hand side contains the same product $\omega_1\omega_2\omega_3$:

$$
\sum_aI_a\omega_a\dot\omega_a = \left[(I_2 - I_3) + (I_3 - I_1) + (I_1 - I_2)\right]\omega_1\omega_2\omega_3 = 0 .
$$

The left side is $\dd K/\dd t$, so the kinetic energy $K = \frac12\sum I_a\omega_a^2$ is constant. Multiplying instead by $I_1\omega_1$, $I_2\omega_2$, $I_3\omega_3$ gives the bracket $I_1(I_2 - I_3) + I_2(I_3 - I_1) + I_3(I_1 - I_2) = 0$. So $L^2 = \sum I_a^2\omega_a^2$ is constant as well. The vector $\vec L$ is fixed in space, but in the body only its length stays the same. What these two laws imply for the motion is the subject of the page on the [torque-free rigid body](torque-free-rigid-body.md).

## Free symmetric body

Take $\vec\tau = 0$ and $I_1 = I_2$, as for a disc or a rocket. The third equation gives $\dot\omega_3 = 0$, so $\omega_3$ is constant. The other two become

$$
\dot\omega_1 = -\Omega\,\omega_2, \qquad \dot\omega_2 = \Omega\,\omega_1, \qquad \Omega = \frac{I_3 - I_1}{I_1}\,\omega_3 .
$$

Their solution is $\omega_1 = A\cos(\Omega t + \varphi)$, $\omega_2 = A\sin(\Omega t + \varphi)$, with constants $A$ and $\varphi$ set by the start. Seen from the body, $\vec\omega$ sweeps a cone around the symmetry axis with angular frequency $\Omega$. For a sphere $\Omega = 0$ and $\vec\omega$ stays put.

**Example: the Earth.** The Earth is slightly oblate, with $(I_3 - I_1)/I_1\approx1/305$. If it were rigid, its rotation axis would wander around the symmetry axis once in about $305$ days, since $\omega_3$ is essentially one turn per day. The observed motion, the *Chandler wobble*, takes about $433$ days, because the real Earth yields a little.

## Stability of rotation about a principal axis

A steady rotation about any principal axis solves the free equations, since all the products vanish. Is it stable? Let $I_1 < I_2 < I_3$ and suppose the body spins about axis 2, with $\omega_1$ and $\omega_3$ small. Then $\dot\omega_2$ contains the product of two small quantities, so $\omega_2$ is constant to first order. Differentiate the first equation and use the third:

$$
\ddot\omega_1 = \frac{I_2 - I_3}{I_1}\,\omega_2\dot\omega_3 = \frac{(I_2 - I_3)(I_1 - I_2)}{I_1I_3}\,\omega_2^2\,\omega_1 .
$$

Both brackets are negative, so the coefficient is positive and a small error grows like $e^{\lambda t}$, with

$$
\lambda = \omega_2\sqrt{\frac{(I_3 - I_2)(I_2 - I_1)}{I_1I_3}} .
$$

For a spin about axis 1 the same steps give $\ddot\omega_2 = \frac{(I_3 - I_1)(I_1 - I_2)}{I_2I_3}\,\omega_1^2\,\omega_2$. The brackets now have opposite signs, the coefficient is negative, and the error only oscillates. The same is true for axis 3. Rotation is stable about the axes of smallest and largest moment, and unstable about the intermediate one.

## Worked example: a tossed phone

Model a phone as a uniform box of mass $0.20\unit{kg}$ and sides $150\times75\times8\unit{mm}$. With $I = \frac1{12}M(b^2 + c^2)$ for each axis, where $b$ and $c$ are the sides perpendicular to it:

- axis 1, along the length: $I_1 = 0.95\times10^{-4}\unit{kg\,m^2}$;
- axis 2, across the screen: $I_2 = 3.76\times10^{-4}\unit{kg\,m^2}$;
- axis 3, perpendicular to the screen: $I_3 = 4.69\times10^{-4}\unit{kg\,m^2}$.

Spin it about axis 2 at $10\unit{rad/s}$. The formula gives $\lambda = 7.7\unit{s^{-1}}$, so an error is multiplied by $e\approx2.7$ every $0.13\unit{s}$. If $\omega_1$ starts at $0.1\unit{rad/s}$, one per cent of the spin, the linear estimate stops being valid after about half a second. To go on, the full equations must be integrated numerically, as in the figure. After $0.78\unit{s}$ the component $\omega_2$ passes through zero and changes sign: seen from the phone, the rotation has reversed, because the phone itself has turned over. The flips then repeat every $1.56\unit{s}$. About axis 3 the same error stays the same size.

![Components of the angular velocity along the body axes of a phone-shaped box, from Euler's equations without torque, both with an initial error of 0.1 rad/s in $\omega_1$. Left: spin about axis 3, the largest moment; the error never grows. Right: spin about axis 2, the intermediate moment; the error grows and $\omega_2$ reverses again and again.](../../../figures/mechanics/rigid-body/phone-spin-components.svg)

## Common mistakes and limits

- **Reading the $\omega_a$ as components along fixed axes.** They refer to axes that turn with the body. To know how the body is oriented in space, a further step is needed, for example with [Euler angles](euler-angles.md).
- **Integrating $\omega_a$ to get an angle.** The three components are not the rates of change of three angles.
- **Thinking that no torque means constant $\vec\omega$.** It means constant $\vec L$.
- **Using axes that are not principal.** The products of inertia would then add further terms.
- **Forgetting that the torque must be resolved along the body axes.** A torque of fixed direction in space, like that of gravity on a [gyroscope](gyroscope.md), has components that vary as the body turns.
- **Applying them to flexible bodies.** A body that bends or contains liquid has moments that change and can lose energy, and rotation about axis 1 is then no longer stable.
