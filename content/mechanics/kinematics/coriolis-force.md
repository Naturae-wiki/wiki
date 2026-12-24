---
id: mechanics/kinematics/coriolis-force
title: "Coriolis force"
summary: "The velocity-dependent fictitious force in a rotating frame, with effects on projectiles, winds and rivers."
prerequisites: [mechanics/kinematics/fictitious-forces, mechanics/kinematics/rotating-reference-frames]
tags: [dynamics, reference-frames, rotation]
references:
  - title: "Coriolis force"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Coriolis_force"
    license: "CC-BY-SA-4.0"
    note: "Inertial circles at 10 m/s (about 100 km, 17 h), Rossby number, bathtub drains, geostrophic balance, eastward deflection of falling bodies."
aliases: [forza di Coriolis]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Two people sit on opposite sides of a turning platform and one throws a ball straight at the other. It misses. Seen from above, the ball flew in a straight line while the target moved away. Seen by the people on the platform, the ball curved, as if pushed sideways all along its flight. That sideways push is the **Coriolis force**. The picture to keep is a straight path drawn on a turning sheet of paper: the line comes out bent. On the Earth, which turns only once a day, the bending is far too small to notice in a room, but it governs whatever lasts for hours or crosses hundreds of kilometres, above all winds and ocean currents.

## Expression

Let a frame turn with angular velocity $\vec\omega$, in $\mathrm{rad/s}$, relative to an inertial one, and let a body of mass $m$ have velocity $\vec v_\text{rot}$, in $\mathrm{m/s}$, *measured in the turning frame*. The acceleration formula of [rotating reference frames](rotating-reference-frames.md) contains $2\,\vec\omega\times\vec v_\text{rot}$. Moved to the side of the forces, it becomes

$$
\vec F_\text{C} = -2m\,\vec\omega\times\vec v_\text{rot} .
$$

The same page explains the factor 2: half of it comes from the turning of the velocity and half from the change of the frame's own speed as the body moves to a different radius. From the [cross product](../../geometry/vector-algebra/cross-product.md) follow the main properties:

- it vanishes for a body at rest in the frame, and for motion parallel to the axis;
- it is perpendicular to $\vec v_\text{rot}$, so it does no work: it changes the direction of motion but not the speed;
- if the frame turns anticlockwise, seen with $\vec\omega$ pointing at you, bodies moving in the plane are deflected **to the right**.

![Seen from a platform turning anticlockwise, a puck launched in a straight line in the inertial frame follows a path curving to the right: the Coriolis deflection.](../../../figures/mechanics/kinematics/coriolis-deflection.svg)

The path in this figure is not bent by the Coriolis force alone. On a platform the [centrifugal force](centrifugal-force.md) acts too, and only the two together reproduce the straight inertial line. On the Earth the centrifugal part is already included in the measured $g$, so the Coriolis force can be treated by itself.

## Components on the Earth

At latitude $\lambda$ take axes with $x$ to the east, $y$ to the north and $z$ up. The Earth's angular velocity points from south pole to north pole, so $\vec\omega = \omega\,(0, \cos\lambda, \sin\lambda)$ with $\omega = 7.292\times10^{-5}\unit{rad/s}$. For a velocity $(v_x, v_y, v_z)$ the cross product gives the acceleration

$$
\vec a_\text{C} = 2\omega\left(v_y\sin\lambda - v_z\cos\lambda,\; -v_x\sin\lambda,\; v_x\cos\lambda\right) .
$$

For **horizontal motion**, $v_z = 0$, the horizontal part is $f\,(v_y, -v_x)$, where

$$
f = 2\omega\sin\lambda
$$

is the **Coriolis parameter**, in $\mathrm{s^{-1}}$. The vector $(v_y, -v_x)$ is $(v_x, v_y)$ turned by $90^\circ$ to the right. The deflection is thus to the right in the northern hemisphere, to the left in the southern one, where $f < 0$, and it has the same size $|f|v$ **whatever the compass direction**. The remaining part, $2\omega v_x\cos\lambda$ along the vertical, slightly changes the apparent weight of things moving east or west.

## Worked example: tracks at 45 degrees

At $\lambda = 45^\circ$, $f = 1.03\times10^{-4}\unit{s^{-1}}$. A body moving at $v = 10\unit{m/s}$ has a Coriolis acceleration $fv = 1.03\times10^{-3}\unit{m/s^2}$, about $10^{-4}\,g$. If nothing else acts horizontally, this constant sideways acceleration makes the body go round a circle of radius $\rho$. From $v^2/\rho = fv$,

$$
\rho = \frac vf = 97\unit{km}, \qquad T = \frac{2\pi\rho}{v} = \frac{2\pi}{f} = 16.9\unit{h} .
$$

These *inertial circles* are seen in the tracks of drifting ocean buoys. The left side of the figure shows six launches followed for four hours, during which the direction of motion turns by $85^\circ$. After only $10\unit{s}$ the sideways shift is $\tfrac12\times1.03\times10^{-3}\times10^2 = 5\unit{cm}$, in a run of $100\unit{m}$.

![Left: six bodies launched at 10 m/s at latitude 45 degrees north and followed for 4 hours. Every track bends to the right, whatever its direction, along a circle of radius 97 km. Right: air around a low in the northern hemisphere. Pressure pushes inwards, the Coriolis force acts to the right of the wind, and the air circulates anticlockwise along the isobars.](../../../figures/mechanics/kinematics/coriolis-on-the-earth.svg)

## Winds around a low

Air starts to move from high pressure to low pressure. As it gains speed it is turned to the right, until it blows *along* the isobars with the pressure force on its left and the Coriolis force on its right. On the right side of the figure this gives an anticlockwise circulation around a low; in the southern hemisphere it is clockwise. When the two forces balance exactly the wind is called *geostrophic*. For a pressure gradient $\dd p/\dd n$ in air of density $\rho_\text{a}$,

$$
f v = \frac{1}{\rho_\text{a}}\frac{\dd p}{\dd n} .
$$

A change of $1\unit{hPa}$ in $100\unit{km}$, with $\rho_\text{a} = 1.2\unit{kg/m^3}$, gives $v = 1.0\times10^{-3}/(1.2\times1.03\times10^{-4}) = 8.1\unit{m/s}$, a fresh breeze. Around a real low the pressure force is somewhat larger than the Coriolis force, because the air also needs a net inward force to turn. Near the ground friction slows the air, and it spirals slowly inwards.

## Falling bodies

A body dropped from height $h$ has $v_z = -gt$ to a very good approximation. The first component of $\vec a_\text{C}$ is then $\ddot x = 2\omega gt\cos\lambda$. Integrating twice from rest,

$$
x = \tfrac13\omega g t^3\cos\lambda, \qquad t = \sqrt{2h/g} .
$$

The body lands to the **east**. For $h = 100\unit{m}$ at the equator, $t = 4.52\unit{s}$ and $x = 2.2\unit{cm}$.

The inertial frame confirms it. The top of the tower moves east faster than its foot, so the body arrives ahead. In detail, take a tower on the equator. About the Earth's axis the angular momentum $mr^2\dot\theta$ is conserved, so when the body has dropped by $s = \tfrac12gt^2$ from radius $r$ its angular velocity has grown by the factor $1 + 2s/r$. Relative to the ground it moves east at $2\omega s = \omega gt^2$, whose integral is $\tfrac13\omega gt^3$, as before with $\cos\lambda = 1$.

## When does it matter?

Compare the Coriolis acceleration $fv$ with the acceleration $v^2/\ell$ typical of a flow of speed $v$ and size $\ell$. Their ratio is the *Rossby number*, $\mathrm{Ro} = v/(f\ell)$, a pure number. Rotation rules when $\mathrm{Ro}$ is small.

- A weather system, $v = 10\unit{m/s}$ and $\ell = 1000\unit{km}$: $\mathrm{Ro} \approx 0.1$.
- A draining sink, $v = 0.1\unit{m/s}$ and $\ell = 0.3\unit{m}$: $\mathrm{Ro} \approx 3000$.

The way a sink drains is therefore decided by the shape of the basin and by leftover motion in the water, not by the hemisphere. A river lies between: across a stream flowing at $1\unit{m/s}$ the water surface tilts by $fv/g \approx 10^{-5}$, a centimetre per kilometre of width, with the higher side on the right in the north.

## Common mistakes

- **Using the inertial velocity.** The formula contains the velocity relative to the turning frame.
- **"Only north-south motion is deflected."** The horizontal deflection is the same for every heading.
- **"There is no Coriolis force on the equator."** Only its horizontal effect on horizontal motion vanishes there; falling bodies are deflected most.
- **"It speeds the wind up."** It does no work. The pressure force does.

## Connections

The Coriolis force is one of the [fictitious forces](fictitious-forces.md) and comes from the kinematics of [rotating reference frames](rotating-reference-frames.md). Its slow, steady action on a swinging bob is the [Foucault pendulum](foucault-pendulum.md). A force $q\vec v\times\vec B$ on a charge has the same mathematical form, and both can be put into a Lagrangian through [velocity-dependent potentials](../lagrangian-mechanics/velocity-dependent-potentials.md).
