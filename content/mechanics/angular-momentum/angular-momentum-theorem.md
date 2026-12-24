---
id: mechanics/angular-momentum/angular-momentum-theorem
title: "Angular momentum theorem"
summary: "The rate of change of angular momentum equals the applied torque about the same point."
prerequisites: [mechanics/angular-momentum/angular-momentum, mechanics/angular-momentum/torque]
tags: [dynamics, rotation, angular-momentum, torque]
references:
  - title: "Simple Nature"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/sn/"
    license: "CC-BY-SA-3.0"
    note: "Ch. 4, sections \"Two Theorems About Angular Momentum\" and \"Relationship between force and torque\"."
aliases: [teorema del momento angolare, seconda equazione cardinale]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
A force changes the momentum of a particle. In the same way, a torque changes its angular momentum. The **angular momentum theorem** makes this exact, and it is the form of Newton's second law to use whenever a problem has a natural center: a pivot, an axis, a star. Its practical advantage is that forces directed at the chosen point disappear from the equation, so an unknown tension or reaction often never has to be found.

## Statement

Let a particle have momentum $\vec p$ (in $\mathrm{kg\,m/s}$) and position $\vec r$ (in meters) relative to a point $O$ fixed in an inertial frame. Its [angular momentum](angular-momentum.md) is $\vec L_O = \vec r\times\vec p$, in $\mathrm{kg\,m^2/s}$. If $\vec F$ is the net force on it, in newtons, the [torque](torque.md) of that force is $\vec\tau_O = \vec r\times\vec F$, in $\mathrm{N\,m}$. Then

$$
\frac{\dd\vec L_O}{\dd t} = \vec\tau_O .
$$

Both sides refer to the same point $O$. The equation is a vector equation, so it holds component by component: the rate of change of $L_z$ is the torque about the $z$ axis, whatever the other components do.

The dimensions agree: $[M][L]^2[T]^{-1}$ divided by a time is $[M][L]^2[T]^{-2}$, a force times a length.

## Proof

Differentiate $\vec L_O = \vec r\times\vec p$ with the [product rule for the cross product](../../geometry/vector-algebra/vector-functions-of-a-scalar.md), keeping the order of the factors:

$$
\frac{\dd\vec L_O}{\dd t} = \frac{\dd\vec r}{\dd t}\times\vec p + \vec r\times\frac{\dd\vec p}{\dd t}.
$$

Because $O$ is at rest, $\dd\vec r/\dd t$ is the velocity $\vec v$ of the particle, and the first term is $\vec v\times m\vec v = \vec 0$, the cross product of parallel vectors. In the second term [Newton's second law](../newtonian-dynamics/newtons-laws.md) gives $\dd\vec p/\dd t = \vec F$. What is left is $\vec r\times\vec F = \vec\tau_O$, as claimed.

The first step shows what the condition on $O$ is for. If the reference point $A$ moves with velocity $\vec v_A$, then $\vec r$ must be replaced by $\vec r - \vec r_A$, whose derivative is $\vec v - \vec v_A$. The first term no longer vanishes, and

$$
\frac{\dd\vec L_A}{\dd t} = \vec\tau_A - \vec v_A\times\vec p ,
$$

where $\vec p$ is still the momentum in the inertial frame. The simple form returns only if $\vec v_A$ is zero or parallel to $\vec p$. For a system of particles this second case is what makes the center of mass a permitted reference point even when it moves, since the total momentum is parallel to the velocity of the center of mass ([angular momentum of a system](angular-momentum-of-a-system.md)).

## Worked example: a thrown ball

A ball of mass $m = 0.50\unit{kg}$ is thrown from $O$ at $12\unit{m/s}$, $60^\circ$ above the horizontal, without air resistance. Its velocity components at launch are $v_{0x} = 6.0\unit{m/s}$ and $v_{0y} = 10.4\unit{m/s}$. At time $t$ it is a horizontal distance $x = v_{0x}t$ from $O$. This is the lever arm of its weight, so with $g = 9.81\unit{m/s^2}$

$$
\tau_z = -mgx = -mg\,v_{0x}\,t .
$$

The minus sign means clockwise. The ball starts at $O$ with $L_z = 0$, and integrating the theorem gives

$$
L_z(t) = \int_0^t\tau_z\,\dd t' = -\tfrac12 m g\,v_{0x}\,t^2 .
$$

Compare with the definition. From $y = v_{0y}t - \frac12gt^2$ and $v_y = v_{0y} - gt$,

$$
L_z = m(xv_y - yv_x) = m v_{0x}\left[t\,(v_{0y} - gt) - v_{0y}t + \tfrac12 gt^2\right] = -\tfrac12 mg\,v_{0x}\,t^2 ,
$$

the same result. At $t = 1.5\unit{s}$ the lever arm is $9.0\unit{m}$, the torque $-44.1\unit{N\,m}$ and the angular momentum $-33.1\unit{kg\,m^2/s}$. In the figure the torque is the slope of the angular momentum curve, just as a force is the slope of a graph of momentum against time.

![Left: a ball of mass 0.50 kg thrown from $O$; at $t = 1.5$ s its weight has lever arm $x = 9.0$ m about $O$. Right: its angular momentum about $O$ against time. The slope of the curve at any instant, shown by the dashed tangent, equals the torque of the weight, $-mgx$.](../../../figures/mechanics/angular-momentum/projectile-angular-momentum.svg)

**Check.** The ball lands after $2v_{0y}/g = 2.12\unit{s}$, at $x = 12.7\unit{m}$, with vertical velocity $-10.4\unit{m/s}$. There $y = 0$, so $L_z = mxv_y = -66\unit{kg\,m^2/s}$, and the formula with $t = 2.12\unit{s}$ gives the same. The angular momentum about $O$ keeps growing in size during the whole flight, on the way up as well as on the way down, because the weight always pulls on the same side of $O$.

## A pivot removes the unknown force

A bob of mass $m$ hangs from a fixed point $O$ on a light string of length $\ell$, at angle $\theta$ to the vertical. The tension points along the string, straight at $O$, and has no torque about it. The weight has lever arm $\ell\sin\theta$ and always turns the bob back towards the vertical, so $\tau_z = -mg\ell\sin\theta$. The bob moves on a circle, with $L_z = m\ell^2\dot\theta$. The theorem gives

$$
m\ell^2\ddot\theta = -mg\ell\sin\theta \quad\Rightarrow\quad \ddot\theta = -\frac{g}{\ell}\sin\theta ,
$$

the equation of the [simple pendulum](../oscillations/simple-pendulum.md), in one line and without finding the tension. With $\vec F = m\vec a$ the tension appears in the equations and has to be eliminated.

The choice of point decides how much work is saved. About the bob's lowest position, say, the theorem is just as true, but the tension now has a torque and must be found first. A good point is one through which the forces you do not know, and do not want, always pass. The price is that the theorem then says nothing about those forces: to find the tension, go back to the second law along the string.

## Integrated form

Integrating the theorem over a time interval,

$$
\Delta\vec L_O = \int_{t_1}^{t_2}\vec\tau_O\,\dd t .
$$

The integral on the right is the **angular impulse**, the rotational partner of [impulse](../newtonian-dynamics/impulse.md). For a short blow the particle hardly moves while the force acts, and only the product of average torque and duration matters. If a $0.50\unit{kg}$ bob hanging at rest on a $0.30\unit{m}$ string is hit sideways with an average force of $200\unit{N}$ for $5\unit{ms}$, then $\Delta L = 0.30\times200\times0.005 = 0.30\unit{kg\,m^2/s}$, and its speed is $v = L/(m\ell) = 2.0\unit{m/s}$. Blows on extended bodies are treated in [angular impulse](../rigid-body/angular-impulse.md).

## Common mistakes

- **Different points on the two sides.** An angular momentum about the pivot must be paired with torques about the pivot.
- **Expecting $\vec L$ to point along the torque.** It is the *change* of $\vec L$ that does. A torque perpendicular to $\vec L$ turns its direction without changing its size, which is why a [gyroscope](../rigid-body/gyroscope.md) precesses instead of falling.
- **Using a moving or accelerating reference point without the extra term.** A frame that rotates or accelerates also needs the torques of [fictitious forces](../kinematics/fictitious-forces.md).
- **Taking zero torque to mean no motion.** It means constant angular momentum, not zero angular momentum.

## Connections

For a single particle the theorem contains no new physics: it was derived from the second law and is another way to use it. It gains real power for systems, where the torques of internal forces cancel in pairs and only external ones count. For rigid bodies it becomes $\tau = I\alpha$ about a [fixed axis](../rigid-body/fixed-axis-rotation.md), and in full generality [Euler's equations](../rigid-body/eulers-equations.md). When the torque vanishes, it gives the [conservation of angular momentum](conservation-of-angular-momentum.md).
