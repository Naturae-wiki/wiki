---
id: mechanics/newtonian-dynamics/rolling-resistance
title: "Rolling resistance"
summary: "The resistance to rolling caused by deformation at the contact, with the rolling-resistance coefficient."
prerequisites: [mechanics/newtonian-dynamics/kinetic-friction]
tags: [dynamics, friction]
aliases: [attrito volvente, resistenza al rotolamento]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
A wheel rolling without slipping on a surface does not slide, so there is no kinetic friction. It still slows down, because of **rolling resistance**, which is usually much smaller than sliding friction.

## Origin

Neither the wheel nor the ground is perfectly rigid. Near the contact both deform, and the deformation is not perfectly elastic: the material compressed at the front of the contact patch does not give back all its energy when it relaxes at the rear. As a result the normal force is shifted slightly ahead of the point directly below the axle, producing a torque that opposes rolling.

## Coefficient of rolling resistance

Empirically, the resisting force is proportional to the normal force,

$$
F_\text{rr} = C_\text{rr}\,N
$$

with a dimensionless coefficient $C_\text{rr}$. If the normal force acts a distance $b$ ahead of the axle on a wheel of radius $R$, a torque balance gives $C_\text{rr} \approx b/R$: larger wheels roll more easily.

Indicative values:

| Situation | $C_\text{rr}$ |
|---|---|
| steel wheel on steel rail | about $0.001$ |
| car tyre on asphalt | about $0.01$ |
| bicycle tyre on asphalt | $0.002$ – $0.005$ |
| tyre on sand | $0.1$ – $0.3$ |

Rolling resistance is one to three orders of magnitude smaller than sliding friction, which is why the wheel is so useful.

**Example.** A car of mass $1200\unit{kg}$ with $C_\text{rr} = 0.010$ has a rolling resistance of $0.010\cdot1200\cdot9.81 \approx 118\unit{N}$. At $20\unit{m/s}$ this costs $118\cdot20 \approx 2.4\unit{kW}$, much less than air [drag](drag-forces.md) at the same speed.

## Static friction in rolling

A wheel that accelerates or brakes while rolling without slipping needs a [static friction](static-friction.md) force at the contact point; this is a separate effect from rolling resistance. It does no work, because the contact point is momentarily at rest. The dynamics of rolling bodies is treated in [rolling motion](../rigid-body/rolling-motion.md).
