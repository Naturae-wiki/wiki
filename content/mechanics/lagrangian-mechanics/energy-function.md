---
id: mechanics/lagrangian-mechanics/energy-function
title: "Energy function"
summary: "The Jacobi integral h = sum q' dL/dq' - L and when it equals the total energy."
prerequisites: [mechanics/lagrangian-mechanics/lagranges-equations]
tags: [analytical-mechanics, energy, conservation-laws]
aliases: [funzione energia, integrale di Jacobi]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Momentum is conserved when position does not matter. What is conserved when the *time* does not matter, when an experiment done tomorrow would go exactly as it does today? The expected answer is the energy, and it is nearly right. What Lagrangian mechanics delivers is a particular combination of velocities and momenta, called the **energy function** $h$, or **Jacobi integral**. In most problems it is the total energy. In some, typically when a motor drives part of the system, it is something else, and then $h$ stays constant while the energy does not. The two questions "is $h$ conserved?" and "is $h$ the energy?" are separate, and this page answers them one at a time.

## Definition

For a system with generalized coordinates $q_1,\dots,q_n$, Lagrangian $L(q,\dot q,t)$ in joules, and generalized momenta $p_j = \partial L/\partial\dot q_j$, the energy function is

$$
h(q,\dot q,t) = \sum_jp_j\,\dot q_j - L = \sum_j\dot q_j\,\frac{\partial L}{\partial\dot q_j} - L .
$$

Each product $p_j\dot q_j$ is an energy whatever the units of $q_j$, so $h$ is in joules.

**First check.** For a particle on a line, $L = \tfrac12m\dot x^2 - U(x)$ and $p = m\dot x$. Then $h = m\dot x^2 - \tfrac12m\dot x^2 + U = \tfrac12m\dot x^2 + U$, the usual energy.

## When is it conserved?

Differentiate $h$ along a motion. The product rule on $p_j\dot q_j$ and the chain rule on $L$ give

$$
\frac{\dd h}{\dd t} = \sum_j\left(\dot p_j\dot q_j + p_j\ddot q_j\right) - \sum_j\left(\frac{\partial L}{\partial q_j}\,\dot q_j + \frac{\partial L}{\partial\dot q_j}\,\ddot q_j\right) - \frac{\partial L}{\partial t} .
$$

The terms with $\ddot q_j$ cancel, because $\partial L/\partial\dot q_j = p_j$. What remains is

$$
\frac{\dd h}{\dd t} = \sum_j\left(\dot p_j - \frac{\partial L}{\partial q_j}\right)\dot q_j - \frac{\partial L}{\partial t} .
$$

By [Lagrange's equations](lagranges-equations.md) each bracket is zero, so

$$
\frac{\dd h}{\dd t} = -\frac{\partial L}{\partial t} .
$$

**If the time does not appear explicitly in $L$, the energy function is constant.** "Explicitly" matters. $L$ changes during the motion anyway, because $q$ and $\dot q$ change, but that does not count.

If other forces act that are not included in $L$, with generalized components $Q_j$, the bracket equals $Q_j$ and the result gains the term $\sum_jQ_j\dot q_j$, which is their power when the relation between positions and coordinates does not contain the time. Friction against fixed surfaces makes this term negative.

## When is it the energy?

Compare $h$ with $E = T + U$, where $T$ is the kinetic energy in an inertial frame and $U$ the potential energy, assumed independent of the velocities. In general the position of each particle depends on the coordinates and perhaps on time, $\vec r_i(q,t)$, so its velocity is

$$
\dot{\vec r}_i = \sum_j\frac{\partial\vec r_i}{\partial q_j}\,\dot q_j + \frac{\partial\vec r_i}{\partial t} .
$$

Squaring and adding over the particles splits $T$ into three parts, $T = T_2 + T_1 + T_0$: quadratic in the velocities $\dot q_j$, linear in them, and free of them. The operation $\sum_j\dot q_j\,\partial/\partial\dot q_j$ multiplies each part by its degree. For a quadratic term, for example, $\dot q\,\partial(\dot q^2)/\partial\dot q = 2\dot q^2$. Therefore

$$
h = (2T_2 + T_1) - (T_2 + T_1 + T_0 - U) = T_2 - T_0 + U ,
$$

and the difference from the energy is

$$
E - h = T_1 + 2T_0 .
$$

If the relation $\vec r_i(q)$ does not contain the time, the last term of the velocity vanishes, $T_1 = T_0 = 0$, and $h = E$. **The energy function is the energy when the constraints are fixed and the coordinates do not refer to a moving frame.** A pendulum with a fixed support passes this test. A bead on a rotating hoop does not.

## Worked example: a bead on a rotating hoop

A bead of mass $m = 0.10\unit{kg}$ slides without friction on a vertical hoop of radius $R = 0.50\unit{m}$. A motor turns the hoop about its vertical diameter at the constant rate $\Omega = 6.0\unit{rad/s}$. Let $\theta$ be the angle from the bottom. The bead moves along the hoop at $R\dot\theta$ and, at right angles to that, around the axis at $\Omega R\sin\theta$. With $U = 0$ at the height of the centre,

$$
L = \tfrac12mR^2\dot\theta^2 + \tfrac12mR^2\Omega^2\sin^2\theta + mgR\cos\theta .
$$

The first term is $T_2$, the second is $T_0$, and there is no $T_1$. Time does not appear, so

$$
h = \tfrac12mR^2\dot\theta^2 - \tfrac12mR^2\Omega^2\sin^2\theta - mgR\cos\theta
$$

is constant. The energy has the opposite sign in the middle term. It differs from $h$ by $E - h = mR^2\Omega^2\sin^2\theta$, which changes as the bead moves.

![Left: a bead on a hoop that a motor turns at a constant rate. Right: the angle of the bead against time, after release from rest on the hoop at 20 degrees, and below it the two quantities. The energy function h stays at −0.51 J, while the energy E swings between −0.41 J and +0.37 J.](../../../figures/mechanics/lagrangian-mechanics/bead-on-hoop-h-and-energy.svg)

**Numbers.** Release the bead at $\theta_0 = 20^\circ$, at rest relative to the hoop. Then $h = -0.0526 - 0.4609 = -0.514\unit{J}$ and $E = +0.0526 - 0.4609 = -0.408\unit{J}$. How far does it climb? At the highest point $\dot\theta = 0$ again. Equating the two values of $h$ and dividing by $\cos\theta_0 - \cos\theta$,

$$
\cos\theta_\text{max} = \frac{2g}{R\Omega^2} - \cos\theta_0 = 1.090 - 0.940 = 0.150 ,
$$

so $\theta_\text{max} = 81.4^\circ$. There $E = +0.366\unit{J}$. The energy has grown by $0.774\unit{J}$, and all of it came from the motor.

**Check.** To keep $\Omega$ constant the motor must supply the torque that changes the bead's angular momentum $mR^2\Omega\sin^2\theta$ about the axis. Torque times $\Omega$ is the [power](../work-and-energy/power.md), which gives $\frac{\dd}{\dd t}\left(mR^2\Omega^2\sin^2\theta\right)$. This is exactly $\dd(E - h)/\dd t$, and so $\dd E/\dd t$, because $h$ is constant.

**What $h$ is here.** For an observer turning with the hoop, the bead has only the kinetic energy $\tfrac12mR^2\dot\theta^2$, and the [centrifugal force](../kinematics/centrifugal-force.md) has the potential energy $-\tfrac12m\Omega^2(R\sin\theta)^2$. So $h$ is the energy as reckoned in the rotating frame. In the limit $\Omega \to 0$ the middle term disappears and $h = E$.

## The opposite case: energy conserved, h not

A free particle of mass $m$ moves at constant velocity $v_0$. Describe it with the coordinate $x' = x - \tfrac12at^2$, measured from an accelerating car. Then

$$
L = \tfrac12m(\dot x' + at)^2
$$

contains the time explicitly. The momentum is $p = m(\dot x' + at) = mv_0$, and

$$
h = p\dot x' - L = mv_0(v_0 - at) - \tfrac12mv_0^2 = \tfrac12mv_0^2 - mv_0at .
$$

The energy in the road frame, $\tfrac12mv_0^2$, is constant, while $h$ decreases steadily. The general law agrees: $-\partial L/\partial t = -m(\dot x' + at)\,a = -mv_0a$. With $m = 2\unit{kg}$, $v_0 = 3\unit{m/s}$ and $a = 1\unit{m/s^2}$, $E = 9\unit{J}$, while $h = 9\unit{J}$ at the start and $3\unit{J}$ after one second.

The lesson is that $h$ depends on the coordinates chosen, while the value of $E$, once the inertial frame is fixed, does not.

## Common mistakes and limits

- **Merging the two questions.** Conservation of $h$ depends on $\partial L/\partial t$. Equality with $E$ depends on how the coordinates are defined. All four combinations occur.
- **Looking for $t$ in the wrong place.** The hoop is a moving constraint, yet its $L$ has no $t$, because the motion of the hoop is steady and symmetric about the axis. If $\Omega$ varied with time, $h$ would not be conserved.
- **Writing $h = T + U$ from memory.** If $T_0$ is present, its sign in $h$ is negative.
- **Concluding that energy is destroyed.** When $E$ is not constant, something outside the system, here the motor, supplies or absorbs the difference.

## Connections

This page rests on [Lagrange's equations](lagranges-equations.md) and is the counterpart in time of [cyclic coordinates](cyclic-coordinates.md). [Noether's theorem](noethers-theorem.md) derives the same $h$ from the symmetry under time shifts. Written with momenta in place of velocities, through a [Legendre transform](../hamiltonian-mechanics/legendre-transform.md), $h$ becomes the Hamiltonian, which generates the motion in [Hamilton's equations](../hamiltonian-mechanics/hamiltons-equations.md). In the [three-body problem](../gravitation-and-central-forces/three-body-problem.md), described in a frame rotating with two heavy bodies, this function is the Jacobi constant of the third.
