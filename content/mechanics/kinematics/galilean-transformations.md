---
id: mechanics/kinematics/galilean-transformations
title: "Galilean transformations"
summary: "The transformation of positions, velocities and accelerations between frames in uniform relative motion."
prerequisites: [mechanics/kinematics/relative-motion]
tags: [kinematics, reference-frames, relativity]
references:
  - title: "Simple Nature"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/sn/"
    license: "CC-BY-SA-3.0"
    note: "Ch. 1, section \"Galilean Relativity\": inertial frames and the principle of Galilean relativity."
aliases: [trasformazioni di Galileo, trasformazioni galileiane]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
On a smooth train at constant speed you can pour coffee, toss a coin or play table tennis exactly as at home. The coin falls back into your hand, although someone on the platform sees it travel many metres along the track in the meantime. The **Galilean transformations** are the dictionary between the two accounts. They convert the coordinates that one observer gives to an event into those of another observer who moves at constant velocity. The picture to keep is a deck of cards pushed sideways: each card is one instant, and going to the moving frame slides each card by an amount proportional to its time, without changing anything within a card. This page states the transformation and finds what it changes and what it leaves alone.

## The transformation

Let the frame $S'$ move relative to the frame $S$ with constant velocity $\vec V$, in $\mathrm{m/s}$. The axes are parallel, and the origins coincide at $t = 0$. An **event** is something that happens at one place and one instant, such as a flash. If it has position $\vec r$ and time $t$ in $S$, then in $S'$

$$
\vec r' = \vec r - \vec V t, \qquad t' = t .
$$

The first equation is the rule of [relative motion](relative-motion.md) with the origin of $S'$ at $\vec R = \vec V t$. The second is an assumption, not a triviality: clocks in the two frames agree, however the frames move. Newton called this *absolute time*. For motion along $x$ the transformation is $x' = x - Vt$, $y' = y$, $z' = z$, $t' = t$. The inverse, which leads back from $S'$ to $S$, has the same form with $-\vec V$ in place of $\vec V$.

## What changes and what does not

Differentiate the position of a moving particle. Since $t' = t$, the derivatives with respect to $t'$ and $t$ are the same, and $\vec V$ is constant:

$$
\vec v' = \frac{\dd\vec r'}{\dd t'} = \vec v - \vec V, \qquad \vec a' = \frac{\dd\vec v'}{\dd t'} = \vec a .
$$

Velocities change by the same amount for all particles; accelerations do not change. For two events $1$ and $2$,

$$
t_2' - t_1' = t_2 - t_1, \qquad \vec r_2' - \vec r_1' = \vec r_2 - \vec r_1 - \vec V(t_2 - t_1) .
$$

Time intervals are therefore *invariant*, the same in all the frames. Distances are invariant only between **simultaneous** events, for which $t_2 = t_1$. A passenger who takes two sips of coffee in the same seat, $10\unit{s}$ apart, in a train at $20\unit{m/s}$ says that both happened in the same place; from the platform they are $200\unit{m}$ apart.

The figure shows three motions along a line, a pole at rest, the train at $20\unit{m/s}$, and a car that starts beside the train at $30\unit{m/s}$ and brakes at $5\unit{m/s^2}$. From the platform the car follows $x = 30t - 2.5t^2$. In the train's frame

$$
x' = x - 20t = 10t - 2.5t^2 ,
$$

in metres with $t$ in seconds: the car pulls ahead by up to $10\unit{m}$, at $t = 2\unit{s}$, and is level again at $t = 4\unit{s}$. Its velocity is $30 - 5t$ in one frame and $10 - 5t$ in the other; its acceleration is $-5\unit{m/s^2}$ in both.

![Three motions along a line, with time running upwards. Going from the station frame to the train frame slides each horizontal line of constant time by $20t$ metres to the left. Slopes change, but the distances at a given instant, 40 m and 10 m at $t = 2\unit{s}$, and the acceleration of the car are the same.](../../../figures/mechanics/kinematics/galilean-worldlines.svg)

## Newton's laws keep their form

Consider two interacting particles. In Newtonian mechanics the force between them depends on their separation, and sometimes on their relative velocity. Both are unchanged:

$$
\vec r_1' - \vec r_2' = \vec r_1 - \vec r_2, \qquad \vec v_1' - \vec v_2' = \vec v_1 - \vec v_2 .
$$

So $\vec F' = \vec F$. Taking the mass to be the same for all observers, and using $\vec a' = \vec a$, if $\vec F = m\vec a$ holds in $S$ then $\vec F' = m\vec a'$ holds in $S'$. If $S$ is inertial, so is every frame that moves at constant velocity relative to it. This is the **principle of Galilean relativity**: no mechanical experiment done entirely inside a frame can reveal its uniform motion. There is no preferred state of rest, and the question "is the train really moving?" has no answer beyond "relative to what".

The word *entirely* matters. A hand held out of the window feels the wind, because the air belongs to the surroundings. To compare fairly, everything that takes part must share the velocity $\vec V$ of the frame, the air included.

## Worked example: kinetic energy in two frames

Invariant laws do not mean invariant quantities. A block of mass $2\unit{kg}$ starts from rest on a frictionless track and is pushed by a force of $4\unit{N}$ for $3\unit{s}$. A second observer moves along the track at $V = 4\unit{m/s}$, the way the block goes. In both frames $a = 2\unit{m/s^2}$.

| | track frame | moving observer |
|---|---|---|
| initial velocity | $0$ | $-4\unit{m/s}$ |
| final velocity | $6\unit{m/s}$ | $2\unit{m/s}$ |
| displacement | $9\unit{m}$ | $9 - 4\times3 = -3\unit{m}$ |
| work of the force | $4\times9 = 36\unit{J}$ | $4\times(-3) = -12\unit{J}$ |
| change of $\tfrac12mv^2$ | $36 - 0 = 36\unit{J}$ | $4 - 16 = -12\unit{J}$ |

The observers disagree about the velocity, the work and the kinetic energy, even about whether the block gained or lost energy. Yet the [work–energy theorem](../work-and-energy/work-energy-theorem.md) holds in each frame. The change of momentum, $12\unit{kg\,m/s}$, is the same for both.

## The Galilean group

Follow one transformation, of velocity $\vec V_1$, by another, of velocity $\vec V_2$ relative to the first moving frame:

$$
\vec r'' = \vec r' - \vec V_2t = \vec r - (\vec V_1 + \vec V_2)t .
$$

The result is again a Galilean transformation, with velocity $\vec V_1 + \vec V_2$. There is an identity, $\vec V = 0$, and each transformation has an inverse, so they form a [group](../../algebra/group-theory/groups-and-subgroups.md). Adding rotations of the axes (3 parameters), shifts of the origin (3) and shifts of the zero of time (1) to the three components of $\vec V$ gives the full **Galilean group**, with ten parameters. Symmetry under it is tied to conservation laws by [Noether's theorem](../lagrangian-mechanics/noethers-theorem.md). For an isolated system the changes of velocity correspond to the uniform motion of the [centre of mass](../newtonian-dynamics/center-of-mass.md).

## Where they fail

Try the transformation on a one-dimensional wave $\psi$ of speed $c$, which obeys $\partial_t^2\psi - c^2\partial_x^2\psi = 0$. By the chain rule $\partial_x = \partial_{x'}$ and $\partial_t = \partial_{t'} - V\partial_{x'}$, so in $S'$

$$
\partial_{t'}^2\psi - 2V\,\partial_{t'}\partial_{x'}\psi - (c^2 - V^2)\,\partial_{x'}^2\psi = 0 .
$$

The form has changed, and the waves travel at $c - V$ one way and $c + V$ the other. For sound that is right: the air singles out a frame. For light it is wrong, since experiments find the same $c$ in every inertial frame, with no medium. Einstein kept the principle of relativity and gave up $t' = t$, as told in the [postulates of special relativity](../../relativity/special-relativity/postulates-of-special-relativity.md). The Lorentz transformations that result reduce to the Galilean ones when $V \ll c$ and the distances considered are not large compared with $ct$. The leading correction factor is $1 + V^2/2c^2$: for a train at $20\unit{m/s}$ it differs from $1$ by $2\times10^{-15}$, and for the Earth's orbital speed, $30\unit{km/s}$, by $5\times10^{-9}$.

## Common mistakes

- **Using the formulas between accelerating or turning frames.** They need constant $\vec V$ and fixed axes; otherwise see [non-inertial frames](non-inertial-frames.md).
- **Mixing frames in one equation.** Energy and momentum balances hold in any inertial frame, but all the velocities must belong to the same one.
- **Getting the sign wrong.** In $\vec v' = \vec v - \vec V$, check with a particle that rides with $S'$: $\vec v = \vec V$ must give $\vec v' = 0$.
- **Confusing invariant with conserved.** *Invariant* means equal in different frames, *conserved* means constant in time. Momentum can be conserved without being invariant.

## Connections

This page completes [relative motion](relative-motion.md) for the case of constant velocity. It is what allows a [collision](../newtonian-dynamics/collisions.md) to be solved in the [centre-of-mass frame](../newtonian-dynamics/center-of-mass-frame.md) and the answer carried back to the laboratory.
