---
id: mechanics/rigid-body/rolling-motion
title: "Rolling motion"
summary: "Rolling without slipping, the rolling constraint and bodies rolling down an incline."
prerequisites: [mechanics/rigid-body/rotational-kinetic-energy, mechanics/angular-momentum/koenigs-theorems, mechanics/newtonian-dynamics/static-friction]
tags: [rigid-body, rolling, friction]
aliases: [moto di rotolamento, rotolamento]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Drag a heavy crate and friction eats your effort; put it on wheels and it glides. A wheel, ball or cylinder **rolls without slipping** when the point touching the ground is momentarily at rest relative to it. Nothing rubs, so nothing is lost to sliding. The price is that translation and rotation are locked together: the body cannot move forward without turning, and part of any energy given to it must go into spin. The picture to keep in mind is a tape being laid down. As the wheel advances, its rim is laid on the ground, one meter of rim for each meter of road.

## The rolling constraint

Let a round body of radius $R$, in meters, move along a straight track that is itself at rest. When it turns by an angle $\theta$, an arc $R\theta$ of its rim is laid on the track, so its center advances by $x = R\theta$. Differentiating once and twice,

$$
v = \omega R, \qquad a = \alpha R ,
$$

where $v$ and $a$ are the velocity and acceleration of the center, and $\omega$ and $\alpha$ the angular velocity (in $\mathrm{rad/s}$) and angular acceleration, taken positive in the sense that goes with forward motion.

The [velocity field of a rigid body](rigid-body-kinematics.md) says the same thing. The contact point has the velocity $v$ of the center minus $\omega R$ due to the rotation, and rolling means $v - \omega R = 0$. The top of the wheel has $v + \omega R = 2v$. At each instant the wheel turns about its contact point.

## Kinetic energy

By [Koenig's theorem](../angular-momentum/koenigs-theorems.md) the energy is that of the center of mass plus that of the rotation about it. For a body of mass $M$ whose center of mass is at its center, write its [moment of inertia](moment-of-inertia.md) as $I_\text{cm} = \beta MR^2$. The pure number $\beta$ describes how far out the mass lies: $\beta = 0$ if it is all on the axis, $1$ if it is all at the rim. With $\omega = v/R$,

$$
K = \tfrac12 Mv^2 + \tfrac12 I_\text{cm}\omega^2 = \tfrac12 Mv^2\,(1 + \beta) .
$$

A fraction $\beta/(1+\beta)$ of the energy is in the rotation: one half for a hoop, two sevenths for a solid sphere. Taking the contact point $P$ as center of rotation gives the same result, $K = \frac12 I_P\omega^2$, because $I_P = I_\text{cm} + MR^2$ by the [parallel axis theorem](parallel-axis-theorem.md).

## Rolling down an incline

A body rolls straight down a slope of angle $\theta$. Three forces act on it: the weight $Mg$, the normal force $N$, and [static friction](../newtonian-dynamics/static-friction.md) $f$ at the contact, which points up the slope. Only friction has a torque about the center, so only friction can make the body spin faster.

- Along the slope: $Mg\sin\theta - f = Ma$.
- Rotation about the center of mass: $fR = I_\text{cm}\alpha = \beta MR^2\,(a/R)$, so $f = \beta Ma$.

Substituting the second in the first, $Mg\sin\theta = (1 + \beta)Ma$, and therefore

$$
a = \frac{g\sin\theta}{1 + \beta}, \qquad f = \frac{\beta}{1 + \beta}\,Mg\sin\theta .
$$

Energy gives the same answer. Static friction does no work, because the point where it acts has zero velocity. So $Mgh = \frac12Mv^2(1 + \beta)$ after a drop $h$ from rest, and

$$
v = \sqrt{\frac{2gh}{1 + \beta}} .
$$

With $h = s\sin\theta$ for a distance $s$ along the slope, this is $v^2 = 2as$.

The result depends on the **shape**, through $\beta$, and not on mass or size:

| Body | $\beta = I_\text{cm}/(MR^2)$ | $a/(g\sin\theta)$ |
|---|---|---|
| sliding block (no friction) | – | $1$ |
| solid sphere | $2/5$ | $5/7 \approx 0.71$ |
| solid cylinder | $1/2$ | $2/3 \approx 0.67$ |
| spherical shell | $2/3$ | $3/5 = 0.60$ |
| hoop | $1$ | $1/2$ |

In a race down a slope a solid sphere always beats a hoop, whatever their masses and radii.

![Rolling bodies on an incline: the larger the fraction of energy that goes into rotation, the smaller the acceleration.](../../../figures/mechanics/rigid-body/rolling-race.svg)

**Example.** On a $20^\circ$ slope $2.0\unit{m}$ long, with $g = 9.81\unit{m/s^2}$, a solid cylinder has $a = \frac23(9.81)\sin20^\circ = 2.24\unit{m/s^2}$. It arrives after $t = \sqrt{2s/a} = 1.34\unit{s}$ at $v = 2.99\unit{m/s}$. A solid sphere takes $1.29\unit{s}$ and a hoop $1.54\unit{s}$.

## How much friction is needed

Static friction cannot exceed $\mu_sN = \mu_sMg\cos\theta$, where $\mu_s$ is the coefficient of static friction. Rolling without slipping is therefore possible only if

$$
\mu_s \ge \frac{\beta}{1 + \beta}\tan\theta .
$$

For a solid cylinder this reads $\tan\theta \le 3\mu_s$; in the example it needs only $\mu_s \approx 0.12$ or more. A hoop needs more grip than a sphere on the same slope, as the figure shows, because more torque is needed to spin it up. On steeper or icier slopes the body slides as it turns, friction becomes kinetic, and mechanical energy is lost.

![Left: forces on a body rolling down an incline (not to scale). Friction $f$ points up the slope and supplies the torque that spins the body up. Right: smallest coefficient of static friction for rolling without slipping against the slope angle, for a hoop, a solid cylinder and a solid sphere.](../../../figures/mechanics/rigid-body/rolling-incline-forces.svg)

## From sliding to rolling

A bowling ball is launched along a level lane at speed $v_0$ without spin. At first $v > \omega R$, the contact point slides forward, and kinetic friction $\mu_kMg$ acts backwards. It slows the center and spins the ball up at the same time:

$$
v = v_0 - \mu_kg\,t, \qquad \omega R = \frac{\mu_kMgR}{\frac25MR^2}\,R\,t = \tfrac52\,\mu_kg\,t .
$$

Sliding ends when the two are equal, at

$$
t = \frac{2v_0}{7\mu_kg}, \qquad v = \tfrac57v_0 .
$$

The final speed does not depend on the friction; the time and the distance do. For $v_0 = 8.0\unit{m/s}$ and $\mu_k = 0.10$, rolling begins after $2.33\unit{s}$ and $16.0\unit{m}$, at $5.71\unit{m/s}$. The kinetic energy has dropped from $\frac12Mv_0^2$ to $\frac12M\left(\frac57v_0\right)^2\frac75 = \frac57\cdot\frac12Mv_0^2$, so two sevenths of it became heat.

![A bowling ball launched at 8.0 m/s without spin, with kinetic friction 0.10. The speed $v$ of the center falls while $\omega R$ grows; when they meet, at 5/7 of the launch speed, sliding ends and the ball rolls at constant speed.](../../../figures/mechanics/rigid-body/sliding-to-rolling.svg)

**Check.** Friction acts along the lane, so it has no torque about a point on the lane, and the angular momentum about such a point is conserved. Initially it is $Mv_0R$; when rolling, it is $MvR + \frac25MR^2(v/R) = \frac75MvR$. Equating them gives $v = \frac57v_0$ again.

## Common mistakes and limits

- **Setting $f = \mu_sN$.** That is the maximum. The actual static friction is whatever the equations of motion require, and it is zero for a ball rolling at constant speed on a level floor.
- **Thinking friction always opposes the motion.** On a driven wheel that speeds up, the ground pushes the wheel *forward*.
- **Concluding that friction is irrelevant because it does no work.** Without it the body would slide down without turning.
- **Using $v = \omega R$ while the body slips.** The constraint holds only for rolling without slipping.
- **Expecting ideal rolling to last for ever.** Real wheels and tracks deform, which causes [rolling resistance](../newtonian-dynamics/rolling-resistance.md), usually much smaller than sliding friction.

## Connections

This page brings together [rigid-body kinematics](rigid-body-kinematics.md), [rotational kinetic energy](rotational-kinetic-energy.md) and static friction, and extends the sliding block of the [inclined plane](../newtonian-dynamics/inclined-plane.md). In Lagrangian mechanics rolling is a standard example of a [constraint](../lagrangian-mechanics/constraints.md).
