---
id: fluid-dynamics/geophysical-and-astrophysical-fluid-dynamics/coriolis-effect
title: Coriolis effect
summary: "The deflection of moving fluid in a rotating frame, central to atmospheric and ocean dynamics."
prerequisites: [fluid-dynamics/ideal-fluids/euler-equation]
tags: [fluid-dynamics, coriolis-effect, rotating-frame, geophysical-flows, inertial-oscillations]
aliases: [effetto Coriolis, forza di Coriolis nei fluidi]
references:
  - title: "Coriolis force"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Coriolis_force"
    license: "CC-BY-SA-4.0"
    note: "Checked: Earth's 7.292e-5 rad/s from the sidereal day, deflection right (north) and left (south), inertial circles (17 h, 100 km at 10 m/s), Rossby number, draining sinks."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Air is pushed from high pressure towards low pressure. On a weather map, however, the wind does not blow from the high to the low: over most of the globe it blows almost *along* the lines of equal pressure. Nothing is wrong with the pressure force. We are watching the air from the ground, and the ground turns. For an observer who turns with the Earth, moving fluid behaves as if it were pushed sideways. This is the Coriolis effect, and it shapes winds and ocean currents on every scale from tens of kilometres to the whole planet.

## The idea in words

Imagine a large turntable that rotates anticlockwise, and a puck sliding across it without friction. Seen from the room, the puck goes straight. Seen from the table, which turns to the left under it, the puck bends to the *right*. No one pushes it. The bend belongs to the description, but an observer on the table must include it in Newton's second law, as a force.

A parcel of air or water differs from the puck in one respect: the fluid around it also pushes on it. When the parcel is deflected, fluid piles up somewhere, the pressure changes, and the new pressure pushes back. The Coriolis effect in a fluid is always a conversation between these two forces.

## The Euler equation in a rotating frame

Let the frame turn with constant angular velocity $\vec\Omega$, in $\mathrm{rad/s}$, a vector along the axis. On this page $\vec v$ and $\vec r$ are the velocity and the position of a parcel measured *in the rotating frame*, with the origin on the axis.

**Rates of change in the two frames.** A vector $\vec A$ that is fixed in the rotating frame is seen by an inertial observer to change at the rate $\vec\Omega\times\vec A$. If it also changes in the rotating frame, the two rates add:

$$
\left(\frac{\dd\vec A}{\dd t}\right)_\text{in} = \left(\frac{\dd\vec A}{\dd t}\right)_\text{rot} + \vec\Omega\times\vec A .
$$

Apply the rule to the position. The inertial velocity is $\vec v_\text{in} = \vec v + \vec\Omega\times\vec r$. Apply it again, to $\vec v_\text{in}$:

$$
\vec a_\text{in} = \left(\frac{\dd\vec v}{\dd t}\right)_\text{rot} + \vec\Omega\times\vec v + \vec\Omega\times\left(\vec v + \vec\Omega\times\vec r\right)
= \left(\frac{\dd\vec v}{\dd t}\right)_\text{rot} + 2\,\vec\Omega\times\vec v + \vec\Omega\times(\vec\Omega\times\vec r).
$$

The factor of 2 has two equal sources: the direction of $\vec v$ is carried round by the frame, and the parcel moves to places where the frame itself has a different velocity.

**The equation of motion.** For a parcel, the derivative of $\vec v$ in the rotating frame is the material derivative $\mathrm{D}\vec v/\mathrm{D}t$ taken with rotating coordinates. Pressure and true gravity $\vec g_0$ do not depend on the observer. Inserting $\vec a_\text{in}$ in the [Euler equation](../ideal-fluids/euler-equation.md) and moving the extra terms to the right,

$$
\frac{\mathrm{D}\vec v}{\mathrm{D}t} = -\frac1\rho\nabla p + \vec g_0 - \vec\Omega\times(\vec\Omega\times\vec r) - 2\,\vec\Omega\times\vec v .
$$

The third term on the right is the centrifugal force per unit mass. It points away from the axis, does not depend on the velocity, and equals $\nabla(\tfrac12\Omega^2R^2)$, where $R$ is the distance from the axis. It can therefore be joined to gravity once and for all, $\vec g = \vec g_0 + \nabla(\tfrac12\Omega^2R^2)$. This $\vec g$ is what a plumb line shows, and "horizontal" means perpendicular to it. What is left is

$$
\frac{\mathrm{D}\vec v}{\mathrm{D}t} = -\frac1\rho\nabla p + \vec g - 2\,\vec\Omega\times\vec v .
$$

The last term is the **Coriolis force per unit mass**, in $\mathrm{m/s^2}$. It vanishes for fluid at rest in the rotating frame, and it is always perpendicular to $\vec v$, so it changes the direction of motion but does no work.

## On the Earth: the parameter f

The Earth turns once in a sidereal day of $86164\unit{s}$, so $\Omega = 7.292\times10^{-5}\unit{rad/s}$. At latitude $\lambda$, choose local axes with $x$ to the east, $y$ to the north and $z$ up. Then $\vec\Omega = \Omega(0, \cos\lambda, \sin\lambda)$, and working out the cross product gives

$$
-2\,\vec\Omega\times\vec v = \left(2\Omega\sin\lambda\,v_y - 2\Omega\cos\lambda\,v_z,\; -2\Omega\sin\lambda\,v_x,\; 2\Omega\cos\lambda\,v_x\right).
$$

Two simplifications are usual for large-scale flow. In a shallow atmosphere or ocean the vertical velocity $v_z$ is much smaller than the horizontal one, so its term is dropped, except close to the equator, where $\sin\lambda$ is small too. The vertical component is tiny next to gravity: for a wind of $10\unit{m/s}$ it is at most $1.5\times10^{-3}\unit{m/s^2}$, against $9.8$. With the **Coriolis parameter**

$$
f = 2\Omega\sin\lambda,
$$

in $\mathrm{s^{-1}}$, the horizontal equations become

$$
\frac{\mathrm{D}v_x}{\mathrm{D}t} = f v_y - \frac1\rho\frac{\partial p}{\partial x},\qquad
\frac{\mathrm{D}v_y}{\mathrm{D}t} = -f v_x - \frac1\rho\frac{\partial p}{\partial y}.
$$

A parcel moving north ($v_y > 0$) is pushed east, and one moving east is pushed south. In the northern hemisphere, where $f > 0$, the push is always to the **right** of the motion, whatever its direction. In the southern hemisphere $f < 0$ and it is to the **left**. At $45^\circ$, $f = 1.03\times10^{-4}\unit{s^{-1}}$. On the equator it is zero.

## Motion without a pressure gradient: inertial circles

Suppose that a gust has set a patch of the sea in motion and then stopped, and that no horizontal pressure difference acts on it. If the patch stays within a small range of latitudes, $f$ is constant, and

$$
\dot v_x = f v_y,\qquad \dot v_y = -f v_x .
$$

Differentiating the first and using the second gives $\ddot v_x = -f^2v_x$, the equation of a harmonic oscillator of angular frequency $|f|$. If the parcel starts to the east with speed $V$,

$$
v_x = V\cos ft,\qquad v_y = -V\sin ft .
$$

The speed is constant and the direction turns steadily, clockwise if $f > 0$. The path is a circle, whose radius follows from $V^2/r = |f|V$. Radius and period are

$$
r = \frac{V}{|f|},\qquad T_\text{i} = \frac{2\pi}{|f|} = \frac{\pi}{\Omega\,|\sin\lambda|} .
$$

The period does not depend on the speed. It is $11.97\unit{h}$ at the poles, $16.9\unit{h}$ at $45^\circ$, and it grows without limit towards the equator. For water moving at $0.20\unit{m/s}$ at $45^\circ$ the radius is only $1.9\unit{km}$. Such **inertial oscillations** are commonly seen in current records from the open sea, often added to a slower drift, so that the patch traces loops.

![Left: with no pressure gradient, water moving at 0.20 m/s at latitude 45 degrees goes round a circle, clockwise in the northern hemisphere and anticlockwise in the southern one. Right: air released from rest in the northern hemisphere under a constant pressure force to the north, with dots every three hours. Without rotation it would go straight north, faster and faster; with rotation it turns to the right until the Coriolis force overcomes the pressure force, and on average it drifts to the east](../../../figures/fluid-dynamics/geophysical-and-astrophysical-fluid-dynamics/coriolis-parcel-paths.svg)

## Motion under a steady pressure force

Now add a constant pressure force per unit mass $G = -(1/\rho)\,\partial p/\partial y$ directed to the north, with $f > 0$, and release air from rest. We need $\dot v_x = fv_y$ and $\dot v_y = G - fv_x$. The solution is

$$
v_x = \frac Gf(1 - \cos ft),\qquad v_y = \frac Gf\sin ft .
$$

To check, $\dot v_x = G\sin ft = fv_y$ and $\dot v_y = G\cos ft = G - fv_x$, and both velocities vanish at $t = 0$. At first the parcel goes north, as one would expect. As it gains speed it is turned to the right, then comes back and stops, and the cycle begins again: the path is a cycloid. Averaged over a cycle, $v_y$ is zero and

$$
\langle v_x\rangle = \frac Gf .
$$

**The mean motion is perpendicular to the force**, with low pressure on the left in the northern hemisphere. In the real atmosphere friction and waves damp the oscillation, and what remains is the steady drift. This is *geostrophic balance*.

**Numbers.** On a weather map the pressure falls by $1\unit{hPa}$ in $100\unit{km}$. With $\rho = 1.2\unit{kg/m^3}$, $G = 10^{-3}/1.2 = 8.3\times10^{-4}\unit{m/s^2}$. At $45^\circ$ the drift is $G/f = 8.1\unit{m/s}$, an ordinary breeze. The parcel never gets farther north than $2G/f^2 = 157\unit{km}$. Without rotation, after one inertial period it would have travelled $1500\unit{km}$ and reached $51\unit{m/s}$.

**A river.** A straight river $1\unit{km}$ wide flows at $1\unit{m/s}$ at latitude $45^\circ$ north. It does not turn, because its banks hold it. The water leans on the right bank until its surface is tilted enough for the pressure to balance the Coriolis force: $g$ times the slope equals $fv$. The difference in level is $1.03\times10^{-4}\times1\times1000/9.81\unit{m} = 1.1\unit{cm}$.

## When does it matter?

A flow with speed $U$ and size $L$ has a convective acceleration of order $U^2/L$ and a Coriolis acceleration of order $fU$. Their ratio is

$$
\frac{U^2/L}{fU} = \frac{U}{fL} .
$$

If it is small, rotation dominates. For a weather system with $U = 10\unit{m/s}$ and $L = 1000\unit{km}$ at $45^\circ$ it is $0.1$. For water draining from a sink, with $U = 0.1\unit{m/s}$ and $L = 0.3\unit{m}$, it is about $3000$: the shape of the basin and leftover currents decide which way it swirls.

## Checks

- **Dimensions.** $\Omega v$ is in $\mathrm{s^{-1}\,m\,s^{-1}} = \mathrm{m/s^2}$; $V/f$ is in $\mathrm{m}$.
- **No rotation.** For $ft \ll 1$, $v_y \approx Gt$ and $v_x \approx \tfrac12Gft^2$: the parcel accelerates along the force, and the deflection comes later.
- **Fluid at rest in the inertial frame.** In the rotating frame it has $\vec v = -\vec\Omega\times\vec r$ and goes round in circles, with $\mathrm{D}\vec v/\mathrm{D}t = \vec\Omega\times(\vec\Omega\times\vec r)$. The Coriolis term is $+2\,\vec\Omega\times(\vec\Omega\times\vec r)$ and the centrifugal term $-\vec\Omega\times(\vec\Omega\times\vec r)$. They add up to exactly that acceleration, so $\nabla p = \rho\,\vec g_0$, as it must be.

## Common mistakes and limits

- **Thinking that only north-south motion is deflected.** Eastward and westward winds are deflected just as much.
- **Expecting the force to speed up the wind.** It is perpendicular to the velocity. The energy comes from pressure and gravity.
- **Getting the sense of a cyclone wrong.** Air that converges on a low is turned to the right in the northern hemisphere, and for this reason it circulates around the low *anticlockwise*, with the low on its left.
- **Using constant $f$ everywhere.** It is good over a limited range of latitudes. Over thousands of kilometres the change of $f$ with latitude has effects of its own.
- **Neglecting friction near the ground.** There the wind is slowed, the Coriolis force weakens with it, and the air crosses the isobars towards low pressure.

## Connections

The page adds rotation to the [Euler equation](../ideal-fluids/euler-equation.md). The same force acting on single bodies, with other effects on the Earth, is treated in [Coriolis force](../../mechanics/kinematics/coriolis-force.md) and [rotating reference frames](../../mechanics/kinematics/rotating-reference-frames.md). The ratio $U/fL$ is the *Rossby number*, with which the study of *rotating flows* begins. The steady drift across the pressure force becomes a tool for reading weather maps and ocean surveys in *geostrophic balance*.
