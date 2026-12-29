---
id: mechanical-engineering/mechanisms-and-vibrations/balancing-of-machines
title: "Balancing of rotating and reciprocating machines"
summary: "Static and dynamic unbalance of rotors, balancing in two planes, and the shaking forces of piston engines."
prerequisites: [mechanical-engineering/mechanisms-and-vibrations/slider-crank-mechanism, mechanics/rigid-body/inertia-tensor]
tags: [balancing, rotors, vibration, engines]
aliases: [equilibratura dei rotori, equilibramento delle macchine alternative, equilibratura statica e dinamica]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Engine balance"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Engine_balance
    license: CC-BY-SA-4.0
    note: "Compared: first- and second-order forces, inline four, three and six, larger force at top dead centre, balance shafts at twice engine speed, two-plane balancing."
  - title: "Balancing of rotating masses"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Balancing_of_rotating_masses
    license: CC-BY-SA-4.0
    note: "Compared: static balance as centre of mass on the axis, dynamic balance as no net force or couple, one plane for discs and two for long rotors. It has no formulas."
---

A washing machine with all the clothes on one side of the drum shakes the floor. Every piece of wet cloth must be pulled inwards to go round in a circle, and the drum pulls on it through its bearings. If the clothes are spread evenly, the pulls cancel inside the drum and the bearings carry little more than the weight. **Balancing** is the art of arranging masses so that the forces needed to accelerate them cancel inside the machine, and do not reach the supports. For a rotor this can be done almost perfectly, by adding or removing a little material. For a piston, which moves back and forth, it is harder: a rotating counterweight cannot cancel its force, so engines balance one piston against another.

## Two conditions for a rigid rotor

A rigid rotor turns at constant angular speed $\omega$ (in $\mathrm{rad/s}$) about the $z$ axis. Let a small excess mass $m_i$ (in $\mathrm{kg}$) sit at the vector distance $\vec r_i$ from the axis (in $\mathrm m$), in the plane at height $z_i$. It moves in a circle, so its acceleration is $-\omega^2\vec r_i$, and seen from the rotor it pulls outwards with the [centrifugal force](../../mechanics/kinematics/centrifugal-force.md) $\omega^2m_i\vec r_i$. The product

$$
\vec U_i = m_i\,\vec r_i
$$

is the **unbalance**, in $\mathrm{kg\,m}$ (in practice often in $\mathrm{g\,mm}$, with $1\unit{g\,mm} = 10^{-6}\unit{kg\,m}$). The bearings must hold the rotor against the total force and the total moment about the origin,

$$
\vec F = \omega^2\sum_i\vec U_i, \qquad \vec M = \omega^2\,\vers{k}\times\sum_i z_i\vec U_i ,
$$

where $\vers k$ is the unit vector along the axis. Both vectors turn with the rotor, so each bearing feels a force that rotates once per turn. Two conditions remove it:

- **Static balance**, $\sum\vec U_i = 0$: the centre of mass lies on the axis. A rotor that fails this test rolls to its heavy side when laid on horizontal rails, without spinning. Hence the name.
- **Moment balance**, $\sum z_i\vec U_i = 0$. Its components are $\sum m_ix_iz_i = 0$ and $\sum m_iy_iz_i = 0$: the products of inertia $I_{xz}$ and $I_{yz}$ of the [inertia tensor](../../mechanics/rigid-body/inertia-tensor.md) vanish, so the axis of rotation is a [principal axis](../../mechanics/rigid-body/principal-axes-of-inertia.md).

A rotor that satisfies both is **dynamically balanced**. Two equal masses on opposite sides but at different $z$ give a *couple unbalance*: the rotor passes the static test and still shakes as soon as it spins.

![Left: a rotor with one excess mass, which gives a rotating net force, and a rotor with two opposite masses at different positions, which gives only a rotating moment. Right: inertia force on the frame along the cylinder axis for one piston and for an inline four, with the data of the worked example. The force of the four repeats twice per turn.](../../../figures/mechanical-engineering/mechanisms-and-vibrations/unbalance-and-shaking-force.svg)

## Two planes are enough

Any unbalance of a rigid rotor can be corrected with one mass in each of two planes, chosen where material can be added or drilled away. Put plane $A$ at $z = 0$ and plane $B$ at $z = L$. The corrections $\vec U_A$ and $\vec U_B$ must satisfy

$$
\sum_i z_i\vec U_i + L\,\vec U_B = 0, \qquad \sum_i\vec U_i + \vec U_A + \vec U_B = 0 .
$$

The first equation contains only $\vec U_B$, because plane $A$ has $z = 0$. Then the second gives $\vec U_A$:

$$
\vec U_B = -\frac1L\sum_i z_i\vec U_i, \qquad \vec U_A = -\sum_i\vec U_i - \vec U_B .
$$

A solution exists for every $L \ne 0$, whatever the number of masses. The factor $\omega^2$ has dropped out: a rigid rotor balanced at one speed is balanced at all speeds. In a balancing machine the $\vec U_i$ are unknown. The machine spins the rotor, measures the vibration at both bearings, and computes the two corrections directly.

**Example.** A rotor of $40\unit{kg}$ runs at $3000\unit{rpm}$ ($\omega = 314.2\unit{rad/s}$). It has $200\unit{g\,mm}$ at $0^\circ$ in the plane $z = 0.10\unit m$ and $300\unit{g\,mm}$ at $90^\circ$ in the plane $z = 0.25\unit m$. The correction planes are $L = 0.40\unit m$ apart. In components $(x, y)$,

$$
\vec U_B = -\frac{(0.10\cdot200,\ 0.25\cdot300)}{0.40} = (-50,\ -187.5)\unit{g\,mm}, \qquad
\vec U_A = (-150,\ -112.5)\unit{g\,mm} .
$$

Their sizes are $194.1\unit{g\,mm}$ at $255.1^\circ$ and $187.5\unit{g\,mm}$ at $216.9^\circ$. At a radius of $120\unit{mm}$ this means $1.62\unit g$ in plane $B$ and $1.56\unit g$ in plane $A$. The original net unbalance was $\sqrt{200^2 + 300^2} = 361\unit{g\,mm}$. That is a centre of mass only $9.0\unit{\mu m}$ off the axis, but a rotating force of $36\unit N$. Since it grows as $\omega^2$, it would be four times larger at double speed.

## The shaking force of a piston

In the [slider-crank mechanism](slider-crank-mechanism.md) let $r$ be the crank radius, $l$ the length of the connecting rod, $\lambda = r/l$, and $\theta = \omega t$ the crank angle from top dead centre. The piston pin is at the distance $x = r\cos\theta + l\cos\varphi$ from the crank axis, where the rod angle $\varphi$ obeys $l\sin\varphi = r\sin\theta$. For small $\lambda^2$,

$$
\cos\varphi = \sqrt{1 - \lambda^2\sin^2\theta} \approx 1 - \tfrac12\lambda^2\sin^2\theta = 1 - \tfrac14\lambda^2(1 - \cos2\theta) .
$$

Substitute, with $l\lambda^2 = r\lambda$, and differentiate twice at constant $\omega$:

$$
x \approx l - \tfrac14r\lambda + r\left(\cos\theta + \tfrac14\lambda\cos2\theta\right), \qquad
\ddot x \approx -r\omega^2(\cos\theta + \lambda\cos2\theta) .
$$

The factor $4$ from the second derivative of $\cos2\theta$ cancels the $\tfrac14$. Let $m$ be the reciprocating mass: the piston, its pin and the part of the rod assigned to the pin. The inertia force on the frame is $-m\ddot x$, positive towards the cylinder head:

$$
F = \underbrace{mr\omega^2\cos\theta}_{\text{primary}} + \underbrace{\lambda\,mr\omega^2\cos2\theta}_{\text{secondary}} .
$$

The primary force repeats once per turn, the secondary one twice. The rest of the rod goes with the crank pin and is balanced like any rotating mass.

**One cylinder.** A counterweight on the crankshaft with $m_cr_c = c\,mr$ leaves $(1 - c)\,mr\omega^2\cos\theta$ along the cylinder but creates $c\,mr\omega^2\sin\theta$ across it. It moves the force to another direction. With $c = \tfrac12$ the primary force becomes a rotating one of half the size.

**Several cylinders in line.** If the cranks have phases $\alpha_n$, the primary forces add as $\sum\cos(\theta + \alpha_n)$ and the secondary ones as $\sum\cos(2\theta + 2\alpha_n)$. In the usual four-cylinder crankshaft the phases are $0, 180^\circ, 180^\circ, 0$. The primary forces cancel. But the *doubled* phases are $0$ or $360^\circ$, so all four secondary forces add up to $4\lambda\,mr\omega^2\cos2\theta$. Two pistons rise while two fall, yet at a given moment the two motions are not mirror images: the piston accelerates harder near the top than near the bottom.

| Crank phases | primary force | secondary force | moments |
|---|---|---|---|
| $0, 180^\circ, 180^\circ, 0$ (four) | cancels | adds, $\times4$ | cancel |
| $0, 240^\circ, 120^\circ$ (three) | cancels | cancels | remain |
| $0, 120^\circ, 240^\circ, 240^\circ, 120^\circ, 0$ (six) | cancels | cancels | cancel |

**Example.** Take $m = 0.50\unit{kg}$, $r = 43\unit{mm}$, $l = 140\unit{mm}$ and $6000\unit{rpm}$ ($628.3\unit{rad/s}$). Then $\lambda = 0.307$. The primary force of each piston is $mr\omega^2 = 8.49\unit{kN}$ and the secondary one $2.61\unit{kN}$. For one cylinder they add to $11.1\unit{kN}$ at top dead centre, but give $-5.9\unit{kN}$ at the bottom. In the inline four, $4\times2.61 = 10.4\unit{kN}$ remain, at $200\unit{Hz}$. A pair of **balance shafts** turning in opposite directions at $2\omega$ can cancel this force: their sideways components cancel each other and their components along the cylinders add.

## Checks, mistakes and limits

- **Dimensions.** $U\omega^2$ is in $\mathrm{kg\,m\,s^{-2}} = \mathrm N$, and $zU\omega^2$ in $\mathrm{N\,m}$.
- **Long rod.** For $l \to \infty$, $\lambda \to 0$ and the piston moves harmonically: the secondary force disappears.
- **"Statically balanced means balanced."** In the example, cancel the net unbalance with a single mass at $z = 0.20\unit m$. A moment of $25\unit{g\,mm\cdot m}$ remains, which at $3000\unit{rpm}$ is $2.5\unit{N\,m}$. For a thin disc the distances $z_i$ are small and one plane is often enough; for a long rotor it is not.
- **Adding sizes instead of vectors.** The $200$ and $300\unit{g\,mm}$ above make $361$, not $500$.
- **Confusing the shaking force with the torque.** A balanced engine still delivers an uneven torque, because gas pressure and inertia vary with the angle. That is the task of the [flywheel](flywheels.md).

The two-plane theorem assumes a *rigid* rotor. Near a critical speed the shaft bends, the bending moves the masses off the axis, and corrections in more planes may be needed. The piston formula drops terms of order $\lambda^3$: with $\lambda = 0.307$ the error in $\ddot x$ is at most $1.6\%$ of $r\omega^2$.

Balancing reduces vibration at its source. What remains can be kept from the floor by [vibration isolation](vibration-isolation.md) or absorbed by a [tuned mass damper](tuned-mass-damper.md).
