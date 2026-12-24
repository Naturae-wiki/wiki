---
id: mechanics/lagrangian-mechanics/noethers-theorem
title: "Noether's theorem"
summary: Every continuous symmetry of the action corresponds to a conserved quantity.
prerequisites: [mechanics/lagrangian-mechanics/principle-of-least-action, mechanics/lagrangian-mechanics/cyclic-coordinates]
tags: [noether, symmetry, conservation-laws]
aliases: [teorema di Noether]
references:
  - title: "Noether's theorem"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Noether%27s_theorem"
    license: "CC-BY-SA-4.0"
    note: "Year of publication, Lagrangian changing by a divergence, energy from time translation, no guarantee for dissipative systems."
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---
Turn a perfectly round bowl about its axis and nothing about it changes. A marble rolling in it without friction keeps its angular momentum about that axis. These two facts are the same fact. Noether's theorem, published by Emmy Noether in 1918, says that whenever the action of a system is unchanged by a continuous transformation, such as a shift, a rotation or a delay, there is a quantity that stays constant during every motion, and it gives the formula for that quantity. The picture to keep in mind is a landscape with a direction in which it is level: nothing pushes along that direction, so the momentum in that direction is conserved. This page states and proves the theorem for mechanical systems and shows what happens when the symmetry is broken.

## What counts as a symmetry

Let $L(q,\dot q,t)$ be the Lagrangian, in joules, of a system with coordinates $q_1,\dots,q_n$, and let $p_i=\partial L/\partial\dot q_i$ be the generalized momenta. Consider a family of small changes of a path,

$$
q_i(t)\;\to\;q_i(t)+\varepsilon K_i ,
$$

where $\varepsilon$ is a small constant and the functions $K_i(q,\dot q,t)$ say in which direction each coordinate is moved. The velocities then change by $\varepsilon\dot K_i$. Translating along $x$ means $K_x=1$; rotating in the plane by a small angle $\varepsilon$ means $K_x=-y$, $K_y=x$.

The transformation is a **symmetry** if, to first order in $\varepsilon$, the Lagrangian changes at most by a total time derivative,

$$
\delta L=\varepsilon\,\frac{\dd F}{\dd t},
$$

for some function $F(q,\dot q,t)$, and this holds for **every** path, not only for solutions. Often $L$ does not change at all and $F=0$. Allowing $\dd F/\dd t$ costs nothing, because it changes the [action](principle-of-least-action.md) only by terms at the end points.

## The theorem and its proof

**Noether's theorem.** For every such symmetry the quantity

$$
G=\sum_ip_iK_i-F
$$

is constant along every solution of the equations of motion.

**Proof.** Compute $\delta L$ in two ways. By the chain rule, for any path,

$$
\delta L=\varepsilon\sum_i\left(\frac{\partial L}{\partial q_i}K_i+\frac{\partial L}{\partial\dot q_i}\dot K_i\right).
$$

On a solution, [Lagrange's equations](lagranges-equations.md) say $\partial L/\partial q_i=\dot p_i$. Therefore

$$
\delta L=\varepsilon\sum_i\big(\dot p_iK_i+p_i\dot K_i\big)=\varepsilon\,\frac{\dd}{\dd t}\sum_ip_iK_i .
$$

The symmetry says that $\delta L$ is also $\varepsilon\,\dd F/\dd t$. Subtracting, $\dd G/\dd t=0$. $\blacksquare$

For a whole family of independent symmetries, such as shifts along $x$, $y$ and $z$, the argument applies to each one separately and gives one conserved quantity for each.

The two steps have different roles. The symmetry is a property of $L$, checked without solving anything. The equations of motion enter only once, and they turn that property into a conservation law.

**Dimensions.** $\varepsilon\,p_iK_i$ has the units of $p_iq_i$, those of an action, $\mathrm{J\,s}$. If $\varepsilon$ is a length, $G$ is a momentum in $\mathrm{kg\,m/s}$; if it is an angle, an angular momentum; if it is a time, an energy.

## Worked example: rotation

A particle of mass $m$ moves in a plane with $L=\tfrac12m(\dot x^2+\dot y^2)-V(x,y)$. For the rotation $K=(-y,x)$ the change of the kinetic part is

$$
m\dot x(-\dot y)+m\dot y\,\dot x=0 ,
$$

so only the potential can spoil the symmetry. If $V$ depends only on the distance from the origin, it is unchanged too, $F=0$, and

$$
G=p_xK_x+p_yK_y=m(x\dot y-y\dot x),
$$

the [angular momentum](../angular-momentum/angular-momentum.md) about the origin. In polar coordinates the same symmetry is the shift $\varphi\to\varphi+\varepsilon$, and $G=p_\varphi=mr^2\dot\varphi$: a [cyclic coordinate](cyclic-coordinates.md) is a symmetry seen in well-chosen variables.

**Numbers.** Take $m=2\unit{kg}$ and $V=\tfrac12k(x^2+y^2)$ with $k=8\unit{N/m}$, and start at $(1\unit{m},0)$ with velocity $(0,\,1.2\unit{m/s})$. The angular momentum is $2\cdot1\cdot1.2=2.4\unit{kg\,m^2/s}$. The motion is $x=\cos2t$, $y=0.6\sin2t$ in SI units, and indeed $2(x\dot y-y\dot x)=2.4(\cos^22t+\sin^22t)=2.4$ at all times.

![Left: a particle in a potential with circular contours moves on an ellipse. Centre: the same start in a potential with elliptical contours gives a crossing orbit. Right: the angular momentum about the origin against time, constant in the first case (solid) and strongly varying in the second (dashed).](../../../figures/mechanics/lagrangian-mechanics/symmetry-and-angular-momentum.svg)

## When the symmetry is broken

The proof also measures the failure. For any $K_i$, symmetry or not, a solution obeys

$$
\frac{\dd}{\dd t}\sum_ip_iK_i=\frac{\delta L}{\varepsilon} .
$$

In the centre panel of the figure $V=\tfrac12(k_xx^2+k_yy^2)$ with $k_x=8$ and $k_y=18\unit{N/m}$. A rotation changes $L$ by $\varepsilon(k_x-k_y)xy$, so the angular momentum changes at the rate $(k_x-k_y)xy$, which is the torque. At $t=0.2\unit{s}$, with $x=\cos2t=0.921\unit{m}$ and $y=0.4\sin3t=0.226\unit{m}$, the rate is $-2.08\unit{N\,m}$, matching the falling curve on the right. When $k_y\to k_x$ the rate goes to zero and the conservation law returns. A small asymmetry thus gives a slowly changing quantity, almost conserved over short times, although the change can add up over many orbits.

## Two symmetries with $F\ne0$

**Time shift.** Moving a whole motion earlier by $\varepsilon$ replaces $q_i(t)$ by $q_i(t+\varepsilon)\approx q_i+\varepsilon\dot q_i$, so $K_i=\dot q_i$. Then

$$
\delta L=\varepsilon\sum_i\left(\frac{\partial L}{\partial q_i}\dot q_i+\frac{\partial L}{\partial\dot q_i}\ddot q_i\right)=\varepsilon\left(\frac{\dd L}{\dd t}-\frac{\partial L}{\partial t}\right).
$$

If $L$ does not contain $t$ explicitly, this is a symmetry with $F=L$, and

$$
G=\sum_ip_i\dot q_i-L ,
$$

the [energy function](energy-function.md), usually equal to $T+V$. Both potentials of the figure are independent of time, so both orbits keep $E=\tfrac12\cdot2\cdot1.2^2+\tfrac12\cdot8\cdot1^2=5.44\unit{J}$, although only one keeps its angular momentum.

**Free fall.** With $L=\tfrac12m\dot y^2-mgy$, the shift $y\to y+\varepsilon$ changes $L$ by $-mg\varepsilon=\varepsilon\,\dd(-mgt)/\dd t$. This is a symmetry with $F=-mgt$, and $G=m\dot y+mgt$ is conserved. Since $\dot y=\dot y_0-gt$, it equals the initial momentum $m\dot y_0$. For $m=2\unit{kg}$ thrown up at $5\unit{m/s}$, $G=10\unit{kg\,m/s}$; after $0.3\unit{s}$, $m\dot y=4.114$ and $mgt=5.886\unit{kg\,m/s}$, with the same sum.

## Common mistakes and limits

- **Checking the symmetry only on solutions.** There $\delta L$ is a total derivative for *any* $K_i$, by the proof above, and one would "conserve" the trivial quantity $0$.
- **Confusing symmetric laws with symmetric motions.** The ellipse in the figure is not round. The *potential* is, and that is what counts.
- **Using a symmetry of the equations alone.** The harmonic oscillator equation is unchanged by $x\to(1+\varepsilon)x$, but its Lagrangian is multiplied by $1+2\varepsilon$. That is not a symmetry in the sense used here, and it gives no conserved quantity by this route.
- **Discrete symmetries.** A mirror reflection cannot be made small, so the theorem says nothing about it.
- **Friction.** A damped system need not have the conservation laws its symmetries suggest: a block sliding on a uniform floor loses momentum. The theorem needs motion that follows from a Lagrangian alone.

## Connections

The theorem rests on the [principle of least action](principle-of-least-action.md) and generalises [cyclic coordinates](cyclic-coordinates.md). The standard cases, translations, rotations and time shifts for many particles, are collected in [symmetries and conservation laws](symmetries-and-conservation-laws.md). In Hamiltonian mechanics the conserved $G$ itself generates the symmetry through [Poisson brackets](../hamiltonian-mechanics/poisson-brackets.md). For continuous systems each symmetry gives a conserved current: see [Noether's theorem for fields](../classical-field-theory/noethers-theorem-for-fields.md).
