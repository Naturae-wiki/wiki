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
A wheel, ball or cylinder **rolls without slipping** when the point in contact with the ground is momentarily at rest. Rolling combines translation and rotation in a fixed ratio.

## The rolling constraint

For a round body of radius $R$ whose center moves with speed $v$ while it rotates with angular velocity $\omega$, the contact point has velocity $v - \omega R$ (from the [rigid-body velocity field](rigid-body-kinematics.md)). Rolling without slipping means

$$
v = \omega R, \qquad a = \alpha R
$$

At each instant the body rotates about the contact point: the top moves at $2v$, the center at $v$, the bottom at zero.

## Kinetic energy

With [Koenig's theorem](../angular-momentum/koenigs-theorems.md):

$$
K = \tfrac12 Mv^2 + \tfrac12 I_\text{cm}\omega^2 = \tfrac12 Mv^2\left(1 + \frac{I_\text{cm}}{MR^2}\right)
$$

Equivalently, $K = \frac12 I_P\omega^2$ with $I_P = I_\text{cm} + MR^2$ the moment of inertia about the contact point.

## Rolling down an incline

A body rolls from rest down a slope of angle $\theta$ through a height $h$. Static friction acts at the contact point but does no work, because that point does not move. Energy conservation gives

$$
v = \sqrt{\frac{2gh}{1 + I_\text{cm}/(MR^2)}}, \qquad a = \frac{g\sin\theta}{1 + I_\text{cm}/(MR^2)}
$$

The result depends on the **shape**, not on mass or size:

| Body | $I_\text{cm}/(MR^2)$ | $a/(g\sin\theta)$ |
|---|---|---|
| sliding block (no friction) | – | $1$ |
| solid sphere | $2/5$ | $5/7 \approx 0.71$ |
| solid cylinder | $1/2$ | $2/3 \approx 0.67$ |
| spherical shell | $2/3$ | $3/5 = 0.60$ |
| hoop | $1$ | $1/2$ |

In a race down a slope a solid sphere always beats a hoop, whatever their masses and radii.

![Rolling bodies on an incline: the larger the fraction of energy that goes into rotation, the smaller the acceleration.](../../../figures/mechanics/rigid-body/rolling-race.svg)

## The friction force

From $Ma = Mg\sin\theta - f$ and $fR = I_\text{cm}\alpha$, the required static friction is

$$
f = \frac{I_\text{cm}/(MR^2)}{1 + I_\text{cm}/(MR^2)}\,Mg\sin\theta
$$

Rolling without slipping is possible only if $f \le \mu_s Mg\cos\theta$; for a solid cylinder this requires $\tan\theta \le 3\mu_s$. On steeper or icier slopes the body slides as it rolls.

## Starting to roll

A bowling ball thrown sliding without spin is slowed by kinetic friction, which at the same time spins it up. It begins to roll without slipping when $v = \omega R$; for a solid sphere this happens when its speed has dropped to $5/7$ of the initial value. Losses to [rolling resistance](../newtonian-dynamics/rolling-resistance.md) are then much smaller.
