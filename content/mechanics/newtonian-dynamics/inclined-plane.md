---
id: mechanics/newtonian-dynamics/inclined-plane
title: "Inclined plane"
summary: "Motion of a block on a slope with and without friction, and the decomposition of weight."
prerequisites: [mechanics/newtonian-dynamics/weight, mechanics/newtonian-dynamics/normal-force, mechanics/newtonian-dynamics/static-friction, mechanics/newtonian-dynamics/kinetic-friction]
tags: [dynamics, friction]
references:
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 5.4 \"Inclined Planes\": components of weight, normal force and friction on a slope."
aliases: [piano inclinato]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
A crate that nobody could lift onto a truck can be pushed up a ramp. A ball rolls gently down a tilted board although it would drop fast if let go in the air. In both cases the slope divides the weight into two parts: one pressing the body against the surface, which the surface cancels, and one pulling it along the surface, which remains. The picture to keep in mind is a dial. Tilting the plane from flat to vertical turns the pull along it from nothing up to the full weight. Friction then decides whether that pull is enough to move the body. This page works out all the cases: rest, sliding down and sliding up.

## Splitting the weight

A block of mass $m$ lies on a plane inclined at an angle $\theta$ to the horizontal. Three forces can act on it: the weight $m\vec g$, the [normal force](normal-force.md) $\vec N$ perpendicular to the plane, and friction $\vec f$ along it.

The block can only move along the plane, so the convenient axes are tilted: $x$ along the slope, pointing down it, and $y$ perpendicular to it, pointing out of the surface. The perpendicular to the plane makes the same angle $\theta$ with the vertical as the plane makes with the horizontal, because both lines have been turned by $\theta$. The components of the weight are therefore

$$
W_x = mg\sin\theta, \qquad W_y = -mg\cos\theta .
$$

A quick test of which one gets the sine: for $\theta = 0$ the plane is flat, and nothing should pull along it, so the component along the plane must be the one with $\sin\theta$.

There is no acceleration perpendicular to the plane, hence $N - mg\cos\theta = 0$ and

$$
N = mg\cos\theta .
$$

![Forces on a block on an inclined plane: the weight splits into $mg\sin\theta$ along the slope and $mg\cos\theta$ into it (dashed). The normal force balances the second; friction, drawn for a block at rest or sliding down, opposes the first.](../../../figures/mechanics/newtonian-dynamics/inclined-plane.svg)

## Without friction

Along the slope only $mg\sin\theta$ acts, so $ma = mg\sin\theta$ and

$$
a = g\sin\theta .
$$

The mass cancels, as in [free fall](../kinematics/free-fall.md). Released from rest, after a length $L$ the block has a speed given by $v^2 = 2aL = 2gL\sin\theta$. Since $L\sin\theta = h$ is the height descended,

$$
v = \sqrt{2gh},
$$

the same as in a vertical fall from the same height. The slope changes how long the descent takes, but not the final speed. This is a first sight of the [conservation of mechanical energy](../work-and-energy/conservation-of-mechanical-energy.md).

A gentle slope dilutes gravity. At $\theta = 3^\circ$ the acceleration is only $0.51\unit{m/s^2}$, and a frictionless block needs $2.8\unit{s}$ for $2\unit{m}$, against $0.64\unit{s}$ in free fall. Galileo used this to time accelerated motion with a water clock. His bodies were rolling balls, whose acceleration is smaller by a constant factor, because part of the energy goes into [rolling](../rigid-body/rolling-motion.md), but the motion is still uniformly accelerated.

## With friction: rest or sliding

**At rest.** Equilibrium along the slope requires a [static friction](static-friction.md) $f_s = mg\sin\theta$ pointing up the slope. It is available as long as $f_s \le \mu_s N = \mu_s mg\cos\theta$, that is

$$
\tan\theta \le \mu_s .
$$

**Sliding down.** Beyond that angle the block slips, and [kinetic friction](kinetic-friction.md) $\mu_k N = \mu_k mg\cos\theta$ points up the slope, against the motion:

$$
ma = mg\sin\theta - \mu_k mg\cos\theta \quad\Rightarrow\quad a = g(\sin\theta - \mu_k\cos\theta).
$$

A block already sliding down keeps a constant speed if $\tan\theta = \mu_k$, and slows down on a gentler slope.

The figure follows the friction force and the acceleration of a block set down at rest on steeper and steeper slopes. Up to $21.8^\circ$ friction grows exactly as fast as the pull. Then the block breaks loose, friction drops, and the acceleration jumps from zero to $g(0.371 - 0.279) = 0.91\unit{m/s^2}$. On steeper slopes sliding friction *decreases*, because the block presses less on the plane.

![A block set down at rest on slopes of different angle, with static coefficient 0.40 and kinetic coefficient 0.30. Left: the friction force matches the pull $mg\sin\theta$ (dashed) up to 21.8°, then drops to the kinetic value. Right: the acceleration is zero up to that angle, then jumps and stays below the frictionless value $g\sin\theta$ (dashed).](../../../figures/mechanics/newtonian-dynamics/inclined-plane-angle.svg)

## Worked example: up the slope and back

A block is pushed and released, so that it starts up a slope of $\theta = 30^\circ$ at $v_0 = 4.0\unit{m/s}$, with $\mu_k = \mu_s = 0.20$.

**Going up.** Friction opposes the motion, so it points *down* the slope, on the same side as gravity. The deceleration has magnitude

$$
a_\text{up} = g(\sin\theta + \mu_k\cos\theta) = 9.81\,(0.500 + 0.173) = 6.60\unit{m/s^2}.
$$

The block stops after $t = v_0/a_\text{up} = 0.61\unit{s}$, having covered $L = v_0^2/(2a_\text{up}) = 16/13.21 = 1.21\unit{m}$.

**At the top.** Does it stay? $\tan30^\circ = 0.577 > \mu_s$, so it does not.

**Coming down.** Friction has reversed:

$$
a_\text{down} = 9.81\,(0.500 - 0.173) = 3.21\unit{m/s^2}.
$$

It returns to the start with $v = \sqrt{2a_\text{down}L} = \sqrt{2\cdot3.206\cdot1.211} = 2.79\unit{m/s}$, after another $0.87\unit{s}$. The descent takes longer than the climb and ends slower. Without friction the two halves would be mirror images.

**Energy check.** For $m = 10\unit{kg}$ the kinetic energy has dropped by $\tfrac12\cdot10\,(4.0^2 - 2.787^2) = 41.2\unit{J}$. Friction, $\mu_k mg\cos\theta = 17.0\unit{N}$, acted along $2L = 2.42\unit{m}$ and took away $17.0\cdot2.42 = 41.2\unit{J}$, the same amount.

## The slope as a machine

To push a load up at constant speed with a force $F$ parallel to the slope, balance the forces along it:

$$
F = mg(\sin\theta + \mu_k\cos\theta).
$$

Without friction $F = mg\sin\theta$, smaller than the weight, but acting along the longer distance $L = h/\sin\theta$. The [work](../work-and-energy/work.md) $FL = mgh$ is that of lifting the load straight up: the ramp, like other [simple machines](../work-and-energy/simple-machines.md), trades distance for force. With friction the bargain is worse. A $10\unit{kg}$ load weighs $98\unit{N}$, and on the slope of the example it takes $66\unit{N}$, of which $17\unit{N}$ only heat the surfaces.

## Checks and common mistakes

- **Limits.** For $\theta \to 0$, $a \to 0$ without friction and $N \to mg$. For $\theta \to 90^\circ$, $a \to g$ and $N \to 0$: free fall beside a wall, with no friction since nothing presses.
- **Negative acceleration for a block at rest.** If $\sin\theta - \mu_k\cos\theta < 0$, the formula does not mean that the block climbs. A block at rest stays at rest.
- **Friction always up the slope.** It opposes the sliding, so on the way up it points down.
- **Using $N = mg$.** On a slope the normal force is $mg\cos\theta$, and it changes again if someone pushes with a component into or away from the surface.
- **Counting the weight twice.** After splitting it into components, the vertical arrow is no longer used.

The model treats the block as a point that slides. A tall block may [tip over](../angular-momentum/static-equilibrium.md) before it slides, and a ball or a wheel rolls.

## Connections

This page combines [weight](weight.md), [normal force](normal-force.md) and both kinds of friction by means of a [free-body diagram](free-body-diagrams.md) with tilted axes. The same decomposition returns in [connected bodies](connected-bodies.md) and in the [simple pendulum](../oscillations/simple-pendulum.md), where the slope changes from point to point.
