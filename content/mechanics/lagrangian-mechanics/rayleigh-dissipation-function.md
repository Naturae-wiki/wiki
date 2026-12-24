---
id: mechanics/lagrangian-mechanics/rayleigh-dissipation-function
title: "Rayleigh dissipation function"
summary: "Including linear friction forces in Lagrange's equations."
prerequisites: [mechanics/lagrangian-mechanics/lagranges-equations]
tags: [analytical-mechanics, damping]
aliases: [funzione di dissipazione di Rayleigh]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
The usual Lagrangian, kinetic minus potential energy, has no place for friction. Real systems do have it: dampers warm up, wires have resistance, pendulums die away. Friction has no potential energy, so it seems to fall outside the scheme. For friction proportional to velocity there is a neat way back in. One adds a second scalar, the **Rayleigh dissipation function** $\mathcal F$, which does for the friction forces what the potential energy does for conservative ones: a derivative of it gives the force along any coordinate. The picture to keep in mind is a pair of functions, one telling how the system stores energy and the other how fast it loses it. This page defines $\mathcal F$, shows why it works in any coordinates, relates it to the heat produced, and applies it to two carts joined by a damper.

## Definition

Suppose particle $i$, moving with velocity $\vec v_i$, feels the friction force $\vec F_i^\text{fr} = -b_i\vec v_i$, where $b_i \ge 0$ is a damping coefficient in $\mathrm{kg/s}$. This is viscous drag at low speed, or an oil-filled damper. Define

$$
\mathcal F = \tfrac12\sum_ib_i\,|\vec v_i|^2 .
$$

Its unit is $\mathrm{(kg/s)(m/s)^2} = \mathrm{W}$: a power, not an energy. Differentiating with respect to a velocity component gives back the force, $F_{ix}^\text{fr} = -\partial\mathcal F/\partial v_{ix}$. If the friction differs along the three axes, use $\tfrac12(b_{ix}v_{ix}^2 + b_{iy}v_{iy}^2 + b_{iz}v_{iz}^2)$ for each particle; nothing else changes.

## Generalized friction forces

The reason for introducing $\mathcal F$ is that the same rule holds for any generalized coordinates $q_j$. The generalized force of friction is defined from its work, $Q_j^\text{fr} = \sum_i\vec F_i^\text{fr}\cdot\partial\vec r_i/\partial q_j$. Since $\dot{\vec r}_i = \sum_k(\partial\vec r_i/\partial q_k)\dot q_k + \partial\vec r_i/\partial t$, differentiating with respect to $\dot q_j$ gives $\partial\vec v_i/\partial\dot q_j = \partial\vec r_i/\partial q_j$. Therefore

$$
Q_j^\text{fr} = -\sum_ib_i\,\vec v_i\cdot\frac{\partial\vec v_i}{\partial\dot q_j} = -\frac{\partial}{\partial\dot q_j}\sum_i\tfrac12b_i\,\vec v_i\cdot\vec v_i = -\frac{\partial\mathcal F}{\partial\dot q_j} .
$$

Put this force on the right of [Lagrange's equations](lagranges-equations.md), with the conservative forces inside $L = T - U$, and bring it to the left:

$$
\frac{\dd}{\dd t}\frac{\partial L}{\partial\dot q_j} - \frac{\partial L}{\partial q_j} + \frac{\partial\mathcal F}{\partial\dot q_j} = 0 .
$$

Two scalar functions, $L$ and $\mathcal F$, now determine the motion.

**Two quick uses.** For a mass $m$ on a spring of stiffness $k$ with $\mathcal F = \tfrac12b\dot x^2$, this gives $m\ddot x + b\dot x + kx = 0$, the [damped oscillator](../oscillations/damped-oscillator.md). For a pendulum of length $\ell$ whose bob has drag coefficient $b$, the speed is $\ell\dot\theta$, so $\mathcal F = \tfrac12b\ell^2\dot\theta^2$ and

$$
m\ell^2\ddot\theta + b\ell^2\dot\theta + mg\ell\sin\theta = 0 .
$$

The friction torque $-b\ell^2\dot\theta$ has its factor $\ell^2$ without any thought about lever arms. With $m = 0.10\unit{kg}$ and $b = 0.020\unit{kg/s}$, small swings shrink as $e^{-bt/(2m)}$, by a factor $e$ every $10\unit{s}$.

## The rate of energy loss

Multiply each equation by $\dot q_j$ and add. If $L$ does not contain the time explicitly, the first two terms combine into the time derivative of the [energy function](energy-function.md) $h$, as shown there, and

$$
\frac{\dd h}{\dd t} = -\sum_j\dot q_j\frac{\partial\mathcal F}{\partial\dot q_j} .
$$

If the coordinates do not refer to moving supports, $h$ is the energy $E$ and $\mathcal F$ is purely quadratic in the $\dot q_j$. For a quadratic function the sum on the right is $2\mathcal F$, just as $\dot q\,\partial(\dot q^2)/\partial\dot q = 2\dot q^2$. So

$$
\frac{\dd E}{\dd t} = -2\mathcal F \le 0 .
$$

The heat produced per second is **twice** the dissipation function. The factor 2 has the same origin as the one in $U = \tfrac12kx^2$: the force grows in proportion to the variable, so its integral is half of force times variable.

## Worked example: two carts and a damper

Two carts of masses $m_1 = 1.0\unit{kg}$ and $m_2 = 3.0\unit{kg}$ run without friction on a track, joined by a damper with $b = 1.5\unit{kg/s}$. The damper resists only the *relative* motion of its two ends. At $t = 0$ the first cart moves at $u = 2.0\unit{m/s}$ and the second is at rest. With velocities $v_1 = \dot x_1$ and $v_2 = \dot x_2$,

$$
L = \tfrac12m_1v_1^2 + \tfrac12m_2v_2^2, \qquad \mathcal F = \tfrac12b\,(v_1 - v_2)^2 .
$$

The two equations are

$$
m_1\dot v_1 = -b\,(v_1 - v_2), \qquad m_2\dot v_2 = +b\,(v_1 - v_2) .
$$

The single function $\mathcal F$ has produced equal and opposite forces. Adding the equations, the total momentum is constant and the centre of mass keeps the velocity $V = m_1u/(m_1 + m_2) = 0.50\unit{m/s}$. Dividing each by its mass and subtracting, the relative velocity $w = v_1 - v_2$ obeys

$$
\dot w = -\frac{b}{\mu}\,w, \qquad \mu = \frac{m_1m_2}{m_1 + m_2} = 0.75\unit{kg}, \qquad w = u\,e^{-bt/\mu} .
$$

![Left: two carts joined by a damper, with the equal and opposite forces that come from a single dissipation function. Right, above: the velocities approach the common value 0.5 m/s. Right, below: the kinetic energy falls from 2.0 J to 0.5 J at the rate 2F; the shaded height is the energy still to be turned into heat.](../../../figures/mechanics/lagrangian-mechanics/carts-joined-by-damper.svg)

**Numbers.** The rate is $b/\mu = 2.0\unit{s^{-1}}$. After $0.50\unit{s}$, $w = 2.0\,e^{-1} = 0.736\unit{m/s}$, with $v_1 = V + \tfrac34w = 1.05\unit{m/s}$ and $v_2 = V - \tfrac14w = 0.32\unit{m/s}$. The heating power $2\mathcal F = bw^2$ is $6.0\unit{W}$ at the start and $0.81\unit{W}$ at $0.50\unit{s}$.

**Check.** The total heat is

$$
\int_0^\infty bu^2e^{-2bt/\mu}\,\dd t = \tfrac12\mu u^2 = 1.5\unit{J} .
$$

The kinetic energy starts at $\tfrac12m_1u^2 = 2.0\unit{J}$ and ends at $\tfrac12(m_1 + m_2)V^2 = 0.50\unit{J}$. The difference is $1.5\unit{J}$, as it must be. The damping $b$ sets how fast the energy goes, not how much: this is a [perfectly inelastic collision](../newtonian-dynamics/inelastic-collisions.md) in slow motion.

## Several coordinates, and electric circuits

With several degrees of freedom and fixed supports,

$$
\mathcal F = \tfrac12\sum_{j,k}b_{jk}\,\dot q_j\dot q_k, \qquad b_{jk} = b_{kj} ,
$$

where the $b_{jk}$ may depend on the $q$. Near an equilibrium they are constants. Together with the quadratic forms of $T$ and $U$ they give the linear equations of damped [coupled oscillators](../oscillations/coupled-oscillators.md). For the carts, the matrix has entries $b$ on the diagonal and $-b$ off it.

Electric circuits have the same structure. Take the charge $q$ that has flowed as the coordinate, $L = \tfrac12\mathcal L\dot q^2 - q^2/(2C)$ for an inductance $\mathcal L$ and a capacitance $C$, and $\mathcal F = \tfrac12R\,\dot q^2$ for a resistance $R$. The result is $\mathcal L\ddot q + R\dot q + q/C = 0$, and $2\mathcal F = R\,\dot q^2$ is the power that heats the resistor.

## Limits and common mistakes

- **Writing $\dd E/\dd t = -\mathcal F$.** The factor is 2 for linear friction.
- **Subtracting $\mathcal F$ from $L$.** It enters through its own term, with a derivative with respect to $\dot q_j$ and no $\dd/\dd t$. Its units differ from those of $L$.
- **Using absolute velocities for an internal damper.** Only the relative velocity of its ends matters. The form $\tfrac12b(v_1^2 + v_2^2)$ would wrongly bring the centre of mass to rest.
- **Other friction laws.** For a drag of size $cv^n$ opposite to the velocity, $\mathcal F = cv^{n+1}/(n+1)$ gives the right force, but the power lost is $(n+1)\mathcal F$: $3\mathcal F$ for quadratic [drag](../newtonian-dynamics/drag-forces.md), and $\mathcal F$ itself for [sliding friction](../newtonian-dynamics/kinetic-friction.md) of constant size.
- **A moving medium.** In wind of velocity $\vec u$, use $\tfrac12b|\vec v - \vec u|^2$. The force is right, but $2\mathcal F$ is no longer the rate at which the body loses energy, since the wind also does work.
- **Losing the conservation laws.** A coordinate missing from $L$ has a conserved momentum only if its velocity is missing from $\mathcal F$ too, or if, for the total momentum of the carts, adding the same velocity to both leaves $\mathcal F$ unchanged.

## Connections

The page extends [Lagrange's equations](lagranges-equations.md) to a class of [non-conservative forces](../work-and-energy/work-of-non-conservative-forces.md). Magnetic forces also depend on velocity but do no work, and need a [velocity-dependent potential](velocity-dependent-potentials.md) instead. The energy lost per cycle, compared with the energy stored, is measured by the [quality factor](../oscillations/quality-factor.md).
