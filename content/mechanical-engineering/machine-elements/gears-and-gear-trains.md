---
id: mechanical-engineering/machine-elements/gears-and-gear-trains
title: "Gears and gear trains"
summary: "The law of gearing, involute teeth, module, speed and torque ratios, and planetary gear sets."
prerequisites: [mechanics/work-and-energy/simple-machines, mechanics/rigid-body/rigid-body-kinematics]
tags: [gears, transmission, machine-elements, kinematics]
aliases: [ruote dentate, ingranaggi, rotismi]
references:
  - title: "Gear train"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Gear_train
    license: CC-BY-SA-4.0
    note: "Checked: speed ratio from pitch radii and tooth counts, idler gears, compound reduction as a product, lossless torque ratio. Planetary sets are derived here."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Press two smooth discs together and turn one: the other turns too, and the small one spins faster because the rims move at the same speed. Load the output shaft enough and the discs slip. Gears are discs that cannot slip in this way: teeth push on teeth, so the average speed ratio is fixed by counting them. Teeth create a new problem, however. While one tooth pushes another the contact point travels along the flank, and with a careless shape the output would speed up and slow down once per tooth. Most of gear geometry answers one question: **which tooth shape makes two toothed wheels turn exactly like two smooth rolling discs?**

## The law of gearing

Two wheels turn about fixed parallel axes $O_1$ and $O_2$ with angular speeds $\omega_1$ and $\omega_2$ (in $\mathrm{rad/s}$), and two flanks touch at a point $K$. Draw the line perpendicular to both flanks at $K$, the **common normal**. The flanks may slide along each other, but they must neither separate nor penetrate, so the two material points at $K$ have the same velocity component along the normal.

From [rigid-body kinematics](../../mechanics/rigid-body/rigid-body-kinematics.md), the points of a rotating body that lie on a given line all have the same velocity component along that line, equal to $\omega$ times the distance of the line from the axis. Let $N_1$ and $N_2$ be the feet of the perpendiculars from $O_1$ and $O_2$ to the common normal. The condition is

$$
\omega_1\,\overline{O_1N_1} = \omega_2\,\overline{O_2N_2} .
$$

Let the normal cross the line of centres $O_1O_2$ at $P$. The right triangles $O_1N_1P$ and $O_2N_2P$ have equal angles at $P$, so they are similar, and

$$
\frac{\omega_1}{\omega_2} = \frac{\overline{O_2N_2}}{\overline{O_1N_1}} = \frac{\overline{O_2P}}{\overline{O_1P}} .
$$

This is the **law of gearing**: the speed ratio is constant if and only if the common normal at the contact always passes through the same point $P$ of the line of centres, the **pitch point**. The circles through $P$ centred on the axes are the **pitch circles**, with radii $r_1$ and $r_2$. They are the smooth discs of the opening picture: they roll on each other without slipping.

![Two gears in mesh, drawn to scale: module 4 mm, 18 and 36 teeth, pressure angle 20 degrees. The flanks touch at the pitch point $P$. The solid line $N_1N_2$ is perpendicular to the flanks there and tangent to both base circles (dotted). The pitch circles (dash-dotted) touch at $P$.](../../../figures/mechanical-engineering/machine-elements/involute-mesh.svg)

## Involute teeth and the module

Wind a string round a circle of radius $r_b$, the **base circle**, and unwind it while keeping it taut. Its end traces an **involute**. At each instant the end moves perpendicular to the string, and the string is tangent to the base circle. So every normal to an involute is tangent to its base circle.

Give both wheels involute flanks. The common normal must be tangent to both base circles at once. With fixed centres this is one fixed line, which cuts the line of centres at one fixed point, so the law of gearing holds. The contact point moves along this **line of action**. Its angle to the common tangent of the pitch circles is the **pressure angle** $\alpha$, commonly $20^\circ$, and the triangle $O_1N_1P$ gives $r_b = r\cos\alpha$ for each wheel.

Involutes also forgive a mounting error. If the centres are slightly too far apart, the base circles are unchanged and so is $\omega_1/\omega_2 = r_{b2}/r_{b1}$. The pitch circles, the pressure angle and the clearance between teeth (backlash) grow.

Teeth that mesh must have the same spacing. Tooth size is given by the **module** $m = d/z$, usually in $\mathrm{mm}$, where $d = 2r$ is the pitch diameter and $z$ the number of teeth. The spacing along the pitch circle is $p = \pi d/z = \pi m$, so an ordinary pair of spur gears shares the same $m$ and the same $\alpha$. The centre distance of an external pair is $a = r_1 + r_2 = m(z_1 + z_2)/2$.

## Speed and torque ratios

Since $r = mz/2$, the ratio of radii is the ratio of tooth counts. Counting anticlockwise rotation as positive, an external pair turns in opposite directions:

$$
\frac{\omega_1}{\omega_2} = -\frac{z_2}{z_1} .
$$

A wheel with teeth on its inside, a **ring gear**, turns the same way as its pinion, and the sign is plus. Three rules follow for wheels on fixed axes:

- in a train with several stages the ratios multiply;
- an **idler**, a single wheel between two others, cancels out, $(-z_i/z_1)(-z_2/z_i) = z_2/z_1$, and changes only the direction;
- two wheels on the same shaft (a compound train) do not cancel, which is how large ratios are built from moderate wheels.

Without losses the power $T\omega$ in equals the power out, so in magnitude $T_2/T_1 = \omega_1/\omega_2 = z_2/z_1$. A gear pair is a rotating lever, a [simple machine](../../mechanics/work-and-energy/simple-machines.md): torque is gained in proportion as speed is lost. With efficiency $\eta$ the speed ratio is unchanged and the output torque is multiplied by $\eta$.

## Planetary sets

In a **planetary** set the planet wheels, which mesh with a central **sun** ($z_s$) and an outer **ring** ($z_r$), sit on a **carrier** that can itself rotate. The planet axes move, so the fixed-axis rules do not apply directly. The remedy is to watch from the carrier. In that rotating frame every axis is at rest and every angular speed is reduced by $\omega_c$. Going from sun to planet ($z_p$, external) and from planet to ring (internal),

$$
\frac{\omega_r - \omega_c}{\omega_s - \omega_c} = \left(-\frac{z_s}{z_p}\right)\left(+\frac{z_p}{z_r}\right) = -\frac{z_s}{z_r} .
$$

This is the **Willis equation**. It is one relation among three speeds, so two of them must be imposed. Hold the ring, $\omega_r = 0$, and drive the sun: $z_r\omega_c = z_s(\omega_s - \omega_c)$, hence

$$
\frac{\omega_s}{\omega_c} = 1 + \frac{z_r}{z_s} .
$$

The figure gives the same result from velocities. The planet touches the held ring at a point with zero velocity and the sun at a point with velocity $v$, so its centre moves at $v/2$.

![Left: pitch circles of a planetary set with 24, 18 and 60 teeth, to scale, with the ring held. Right: velocities along the upper radius, at matching heights. The sun's rim moves at $v$, the planet touches the ring at zero velocity, and the planet centre, carried by the carrier, moves at $v/2$.](../../../figures/mechanical-engineering/machine-elements/planetary-set.svg)

The wheels must also fit. Along a radius $r_r = r_s + 2r_p$, so for standard gears $z_r = z_s + 2z_p$. For $N$ equally spaced planets to be assembled, $(z_s + z_r)/N$ must be a whole number.

## Worked example

A motor delivers $20\unit{N\,m}$ at $1450\unit{rpm}$, that is $151.8\unit{rad/s}$ and $3.04\unit{kW}$. It drives the pair in the first figure ($m = 4\unit{mm}$, $z_1 = 18$, $z_2 = 36$), followed by the planetary set in the second, with its ring held and its sun on the shaft of the wheel.

**First stage.** The pitch diameters are $72\unit{mm}$ and $144\unit{mm}$ and the centre distance is $108\unit{mm}$. The wheel turns at $725\unit{rpm}$, opposite to the motor, with $40\unit{N\,m}$. The tangential force at the pitch circle is $F_t = T_1/r_1 = 20/0.036 = 556\unit{N}$. The teeth push along the line of action, so the full force is $F_t/\cos 20^\circ = 591\unit{N}$, and the part $F_t\tan 20^\circ = 202\unit{N}$ pushes the shafts apart.

**Second stage.** The ratio is $1 + 60/24 = 3.5$, so the carrier turns at $725/3.5 = 207\unit{rpm}$ with $140\unit{N\,m}$. The counts fit: $24 + 2\cdot18 = 60$, and $(24 + 60)/3 = 28$. The total reduction is $2\cdot3.5 = 7$.

**Check by power.** $140\unit{N\,m}\times21.69\unit{rad/s} = 3.04\unit{kW}$, as at the input. With an assumed efficiency of $0.98$ per stage, the output torque would be $140\cdot0.98^2 = 134\unit{N\,m}$ at the same speed.

**Check by torque balance.** In steady rotation the external torques on the planetary set add to zero. The sun receives $40\unit{N\,m}$ and the load takes $140\unit{N\,m}$, so the housing must hold the ring with $100\unit{N\,m}$.

## Mistakes and limits

- **Using $z_r/z_s$ for a planetary set with a held ring.** That is the ratio with the *carrier* held, here $-2.5$. Holding the ring gives $+3.5$, because the carrier's own turn is added.
- **"Gears roll without sliding."** The pitch circles do. The flanks roll and slide, except at the instant when contact is at $P$, which is one reason why gears need [lubrication](hydrodynamic-lubrication.md).
- **Too few teeth.** When a standard rack-shaped tool cuts a small pinion, it removes part of the useful flank near the root (undercutting) if $z < 2/\sin^2\alpha$, which is $17.1$ for $20^\circ$. Shifting the cutter or using helical teeth allows fewer.
- **Contact that is not continuous.** A new pair of teeth must meet before the old pair separates. The mean number of pairs in contact, the contact ratio, must exceed $1$. For the example, with teeth projecting one module beyond the pitch circle, it is $1.61$.

The model assumes rigid, perfectly spaced teeth. Real teeth bend under load, so the ratio fluctuates slightly and gears whine. Tooth roots loaded once per turn can crack by [fatigue](../../materials-engineering/mechanical-behaviour/fatigue-of-materials.md). The tooth forces computed above are the starting point for [shaft design](shaft-design.md).
