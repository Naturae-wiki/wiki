---
id: mechanics/newtonian-dynamics/rolling-resistance
title: "Rolling resistance"
summary: "The resistance to rolling caused by deformation at the contact, with the rolling-resistance coefficient."
prerequisites: [mechanics/newtonian-dynamics/kinetic-friction]
tags: [dynamics, friction]
references:
  - title: "Rolling resistance"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Rolling_resistance"
    license: "CC-BY-SA-4.0"
    note: "Table of coefficients, conversion between the coefficient and the length b, hysteresis as main cause, effect of diameter and pressure."
aliases: [attrito volvente, resistenza al rotolamento]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Take your foot off the pedals on a level road and the bicycle slows down, even at walking pace, when the air hardly matters. Its wheels are not sliding, so this is not [kinetic friction](kinetic-friction.md). The cause is that nothing is perfectly rigid. Where the tire meets the road it is flattened, and it is flattened again and again as the wheel turns, at a small cost in energy each time. The picture to keep in mind is a wheel that is **always climbing out of a tiny dent it has just made**. The resulting **rolling resistance** is weak, and that is why wheels are so useful, but it never quite vanishes.

## Where it comes from

Follow a piece of the tire through the contact patch. In the front half it is being compressed, in the rear half it is released. Rubber is not a perfect spring: at the same compression it pushes back less while it is released than while it is compressed. Part of the work done on it stays in the material as heat, an effect called **hysteresis**. This is the main cause of rolling resistance in pneumatic tires. With other pairs the losses may be in the ground instead, as for a wheel on sand, or in both.

The same asymmetry shows up in the forces. The pressure is higher in the front half of the patch than in the rear, so the total normal force $N$ does not act directly below the axle but a small distance $b$ ahead of it. For a rolling wheel this shifted force has a [torque](../angular-momentum/torque.md) about the axle that opposes the rotation.

## The coefficient of rolling resistance

Let a wheel of radius $R$, in meters, roll at constant velocity on level ground, pulled at the axle by a horizontal force $F$. The other forces are the weight $mg$ at the axle, the normal force $N$ at the distance $b$ ahead, and a horizontal force $f$ from the ground, which is [static friction](static-friction.md). The velocity is constant, so forces and torques balance:

- vertically, $N = mg$;
- horizontally, $F = f$, with $f$ directed backwards;
- about the axle, $fR = Nb$: friction tends to turn the wheel forwards, the shifted normal force backwards.

The last two lines give the force needed to keep the wheel rolling:

$$
F = \frac{b}{R}\,N = C_\text{rr}\,N, \qquad C_\text{rr} = \frac{b}{R} .
$$

The **coefficient of rolling resistance** $C_\text{rr}$ is a ratio of two lengths, hence a pure number. The law looks like the one for sliding friction, and it is just as empirical: $C_\text{rr}$ is measured and is roughly constant for a given wheel and surface. For a rigid wheel on rigid ground $b = 0$, and there is no resistance.

![Left: forces on a wheel pulled at constant velocity to the right, with the offset $b$ exaggerated. The normal force $N$ acts ahead of the axle, and its backward torque is balanced by the static friction $f$ at the ground, which in turn is balanced by the pull $F$. Right: rolling resistance and air drag on a 1200 kg car. Rolling resistance (solid) is constant at 118 N; drag (dashed) grows as the square of the speed and overtakes it at 17.4 m/s.](../../../figures/mechanics/newtonian-dynamics/rolling-resistance-forces.svg)

**Is energy conserved?** The friction $f$ acts on a point that is momentarily at rest, so in this model it does no work. The normal torque $Nb$, acting on a wheel that turns at $\omega = v/R$, takes away energy at the rate $Nb\,v/R = C_\text{rr}Nv = Fv$. This is exactly the power supplied by the pull, and it ends up as heat in the tire and the road.

## Typical values

| Situation | $C_\text{rr}$ |
|---|---|
| steel railway wheel on steel rail | $0.001$–$0.002$ |
| bicycle tire, on test rollers | $0.002$–$0.005$ |
| truck tire | $0.005$–$0.008$ |
| car tire on a hard road | $0.006$–$0.015$ |
| car tire on sand | about $0.3$ |

On a hard surface these are tens to hundreds of times smaller than typical coefficients of sliding friction, which lie between $0.1$ and $1$. On sand the advantage is gone, because the wheel digs a real rut and has to climb out of it. The small value for steel on steel is a main reason why trains are so economical.

Several things change the coefficient. *Lower tire pressure* means more flexing and more loss. *Larger wheels* generally roll more easily, though by how much is debated. If $b$ stayed the same, $C_\text{rr}$ would fall as $1/R$, but $b$ itself grows with the wheel. Measurements on wooden carriage wheels in the 1830s suggested $1/\sqrt R$, and for pneumatic tires on a hard road the effect is small. *Speed* also matters: the coefficient of a tire rises slowly at first and faster at high speed.

## Worked example: a car on the road

A car of mass $1200\unit{kg}$ has $C_\text{rr} = 0.010$ and wheels of radius $0.31\unit{m}$.

- **Force.** $F = 0.010\times1200\times9.81 = 118\unit{N}$, about the weight of a $12\unit{kg}$ suitcase. The offset is $b = 0.010\times0.31 = 3.1\unit{mm}$.
- **Power.** At $20\unit{m/s}$, $P = Fv = 118\times20 = 2.4\unit{kW}$.
- **Comparison with [drag](drag-forces.md).** Let the air have density $1.2\unit{kg/m^3}$ and let the drag coefficient times the frontal area be $0.65\unit{m^2}$. The drag at $20\unit{m/s}$ is $\frac12\times1.2\times0.65\times20^2 = 156\unit{N}$, somewhat more than the rolling resistance. The two are equal at $17.4\unit{m/s}$, or $63\unit{km/h}$. In town, rolling resistance is the larger of the two; on a motorway, drag dominates.
- **Coasting.** With rolling resistance alone and the rotation of the wheels neglected, the car slows at $C_\text{rr}g = 0.098\unit{m/s^2}$. From $20\unit{m/s}$ it would roll for $v^2/(2C_\text{rr}g) = 2.0\unit{km}$. With locked wheels sliding at $\mu_k = 0.7$ it would stop in $29\unit{m}$.

**How to measure it.** On a gentle slope of angle $\theta$, a vehicle rolls slowly at constant speed when $mg\sin\theta = C_\text{rr}mg\cos\theta$, that is, when $\tan\theta = C_\text{rr}$. For this car the slope is $0.57^\circ$, a drop of one meter in a hundred.

## Common mistakes and limits

- **"Friction at the contact slows the wheel."** Static friction alone cannot do it: pointing backwards, it would slow the car but spin the wheel *faster*. The shifted normal force is the essential part.
- **Confusing it with traction.** A driven wheel is pushed *forwards* by static friction, and a braked wheel backwards. These forces can be as large as $\mu_sN$, and they come in addition to rolling resistance.
- **Forgetting other losses.** Friction in bearings, slight slipping within the contact patch and air drag also slow a real wheel. Measured values of $C_\text{rr}$ may include some of them.
- **Using $C_\text{rr}N$ at rest.** Like static friction, the resistance of a wheel at rest only matches the applied force, up to about this limit.
- **Trusting one number everywhere.** Temperature, pressure, load, speed and surface all change it.

## Connections

This page completes the picture of dry friction begun with [static](static-friction.md) and [kinetic friction](kinetic-friction.md). The ideal case, with rigid bodies and no losses, is [rolling motion](../rigid-body/rolling-motion.md). The [power](../work-and-energy/power.md) spent on rolling and on drag together sets the energy that a vehicle needs at a steady speed.
