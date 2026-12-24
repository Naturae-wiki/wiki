---
id: fluid-dynamics/viscous-fluids/lift-and-drag
title: Lift and drag
summary: "The force components perpendicular and parallel to the flow acting on a body moving through a fluid."
prerequisites: [fluid-dynamics/viscous-fluids/boundary-layer, fluid-dynamics/ideal-fluids/bernoullis-principle]
tags: [fluid-dynamics, aerodynamics, drag, lift, circulation]
aliases: [portanza e resistenza, resistenza aerodinamica, portanza]
references:
  - title: "Lift (force)"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Lift_(force)"
    license: "CC-BY-SA-4.0"
    note: "Lift and drag as components across and along the flow, equal-transit-time error, stall by separation, pressure and momentum accounts, Kutta condition."
  - title: "Kutta–Joukowski theorem"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Kutta%E2%80%93Joukowski_theorem"
    license: "CC-BY-SA-4.0"
    note: "Lift per unit span as density times speed times circulation, assumptions of the theorem, zero drag in two-dimensional inviscid flow."
  - title: "Lift-induced drag"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Lift-induced_drag"
    license: "CC-BY-SA-4.0"
    note: "Induced drag as lift squared over speed squared and span squared, elliptical optimum, effect of aspect ratio, minimum drag where induced equals parasitic drag."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Hold your hand flat out of the window of a moving car. It is pushed backwards. Tilt the front edge up a little and it is also pushed upwards, much more strongly than you might expect. The air exerts one single force on the hand. We split it into two parts because they have different origins and different uses: the part along the stream, **drag**, has to be paid for with fuel or muscle; the part across the stream, **lift**, holds up aircraft and drives sailing boats and wind turbines.

## The idea in words

A body changes the motion of the fluid that passes it, and the fluid reacts. If the body leaves behind it a wake of slowed fluid, it has taken forward momentum from the stream, and the stream pushes it along: that is drag. If the body turns the stream downwards, the fluid has received downward momentum, and the body is pushed up: that is lift.

The force itself can only reach the body through its surface, as pressure and friction. The two descriptions, at the surface and in the momentum of the fluid, must agree. We shall use whichever is easier.

## Definitions

Consider a body in a uniform stream of speed $U$, in $\mathrm{m/s}$, or equally a body moving at $U$ through fluid at rest. Let $\vers n$ be the outward normal of its surface, $p$ the pressure and $\vec\tau$ the viscous force per unit area. The force on the body, apart from buoyancy, is

$$
\vec F = \oint\left(-p\,\vers n + \vec\tau\right)\dd A .
$$

Its component along the stream is the drag $D$, and the component perpendicular to it is the lift $L$, both in newtons. Lift need not be vertical: on a rudder it is horizontal. The first term gives **pressure drag** and the second **friction drag**.

Dividing by the dynamic pressure $\tfrac12\rho U^2$ of [Bernoulli's principle](../ideal-fluids/bernoullis-principle.md) and by an area $S$ gives two pure numbers,

$$
C_D = \frac{D}{\tfrac12\rho U^2S},\qquad C_L = \frac{L}{\tfrac12\rho U^2S} .
$$

By convention $S$ is the area seen from the front for blunt bodies, and the area seen from above for wings. The choice has to be declared. For steady or mean flow at speeds well below that of sound, far from walls and free surfaces, the coefficients of a body of given shape, roughness and orientation depend only on the [Reynolds number](reynolds-number.md).

## Where drag comes from

An ideal fluid that flows steadily round a body without separating, and without circulation or a wake, exerts no drag at all. The pressure on the rear is as high as on the front, and the two pushes cancel. This is **d'Alembert's paradox**. Real drag comes from the [boundary layer](boundary-layer.md), in two ways.

**Friction.** The layer sticks to the surface and pulls it along. This is almost all the drag of a thin plate parallel to the stream.

**Separation.** Where the pressure rises along the surface, the slow fluid in the layer may stop and leave it. Behind a blunt body a wide wake forms in which the pressure stays low, so the push from the rear no longer balances the push on the front. The pressure drag is of the order of the dynamic pressure times the frontal area, $C_D \sim 1$.

The sizes are very different. Take a thin plate, $0.50\unit{m}$ long in the direction of the stream and $1.0\unit{m}$ wide, parallel to an air stream of $10\unit{m/s}$. The laminar layers on its two sides give about $0.14\unit{N}$. Turned to face the stream, with a typical measured value $C_D \approx 1.1$, the same plate feels about $33\unit{N}$. For a smooth sphere $C_D$ is about $0.4$ to $0.5$ for Reynolds numbers from a few thousand to about $2\times10^5$; it then falls sharply, because the layer becomes turbulent and separates later. A **streamlined** body has a long tapering tail, along which the pressure rises so gently that the layer stays attached. Its $C_D$, on frontal area, can be ten times smaller than that of a sphere.

## Lift and circulation

Lift can be found without knowing the details near the body. Take a long wing of constant section, so that the flow is the same in every plane across it. Assume that the flow is steady, that density is uniform, and that outside the boundary layer and a wake thin enough to neglect the flow is ideal and irrotational.

Far away the disturbance made by the wing decreases with distance. Its largest part can only be that of a vortex, since the wing is not a source of fluid. With $\Gamma$ the circulation round the wing, in $\mathrm{m^2/s}$, taken positive clockwise when the stream goes from left to right, the velocity at the point $(r, \theta)$ is

$$
v_x = U + \frac{\Gamma\sin\theta}{2\pi r},\qquad v_y = -\frac{\Gamma\cos\theta}{2\pi r},
$$

apart from terms of order $1/r^2$. The fluid goes faster above ($\theta = 90^\circ$) and slower below.

Draw a circle of large radius $r$ round the section. The fluid between circle and wing has constant momentum. So the force on the wing, per unit length of span, is the pressure force on the circle minus the momentum that flows out through it:

$$
\vec F' = -\oint p\,\vers n\,\dd\ell - \rho\oint\vec v\,(\vec v\cdot\vers n)\,\dd\ell,\qquad \vers n = (\cos\theta, \sin\theta),\quad \dd\ell = r\,\dd\theta .
$$

Bernoulli's equation, without the hydrostatic part, gives $p = p_\infty - \rho U\Gamma\sin\theta/(2\pi r)$ plus terms of order $1/r^2$. The first integral has the vertical component

$$
\frac{\rho U\Gamma}{2\pi}\int_0^{2\pi}\sin^2\theta\,\dd\theta = \tfrac12\rho U\Gamma .
$$

In the second, the vortex has no radial velocity, so $\vec v\cdot\vers n = U\cos\theta$, and the vertical component is

$$
\rho\int_0^{2\pi}\frac{\Gamma\cos\theta}{2\pi r}\,U\cos\theta\,r\,\dd\theta = \tfrac12\rho U\Gamma .
$$

The terms of order $1/r^2$, multiplied by the length $2\pi r$, vanish as $r \to \infty$. The sum is the **Kutta-Joukowski theorem**:

$$
L' = \rho U\Gamma .
$$

Here $L'$ is the lift per unit span, in $\mathrm{N/m}$. The horizontal components contain $\sin\theta\cos\theta$ and $\cos\theta$, whose integrals are zero, so in this model $D' = 0$. Notice that half of the lift on the circle appears as pressure and half as momentum turned downwards. On a contour of another shape the shares would differ; the sum would not.

**What fixes the circulation?** Ideal flow is possible with any $\Gamma$. Viscosity chooses. With the wrong value the fluid would have to whip round the sharp rear edge at enormous speed, and the boundary layer cannot follow it. A vortex is shed, and $\Gamma$ settles at the value for which the stream leaves the edge smoothly. This is the **Kutta condition**. For a thin flat section of length $c$ (the *chord*), inclined to the stream at a small angle of attack $\alpha$, the potential-flow solution with this condition, which we quote, gives $\Gamma = \pi cU\sin\alpha$. Hence, with $S$ equal to chord times span,

$$
C_L = 2\pi\sin\alpha \approx 2\pi\alpha,
$$

with $\alpha$ in radians. Real sections follow this closely while the flow stays attached. Beyond some angle, often around $15^\circ$, the flow separates from the upper surface, lift drops and drag soars: the wing **stalls**.

![Left: computed ideal flow round a wing section, with the circulation that lets the stream leave the sharp rear edge smoothly. The streamlines crowd together above, where the air is faster, and the air leaves deflected downwards. The arrows show the directions of lift and drag on a real wing, not their true ratio. Right: drag of the aircraft in the example. Parasitic drag grows as the square of the speed, induced drag falls as its inverse square, and the total has a minimum where they are equal](../../../figures/fluid-dynamics/viscous-fluids/airfoil-lift-and-drag-curve.svg)

## The price of lift on a finite wing

At the tips of a real wing, air escapes from the high pressure below to the low pressure above, and two vortices trail behind. The kinetic energy left in this motion must be supplied by work against an extra force, the **induced drag** $D_\text{i}$.

A momentum estimate gives its form. Suppose that a wing of span $b$ gives a uniform downward velocity $w \ll U$ to the air passing through a circle of diameter $b$, whose mass per unit time is $\rho U\pi b^2/4$. Lift is the momentum given per unit time, and $D_\text{i}U$ is the energy given per unit time:

$$
L = \rho U\frac{\pi b^2}{4}\,w,\qquad D_\text{i}U = \frac12\rho U\frac{\pi b^2}{4}\,w^2
\quad\Rightarrow\quad
D_\text{i} = \frac{L^2}{\tfrac12\rho U^2\,\pi b^2} .
$$

The choice of the circle was a guess, but the result coincides with that of the full theory for the best distribution of lift along a flat wing (the elliptical one). Other distributions give more. With the **aspect ratio** $A = b^2/S$ the result reads $C_{D\text{i}} = C_L^2/(\pi A)$. Long, slender wings are better, as gliders and albatrosses show.

## Worked examples

**A light aircraft.** Mass $1100\unit{kg}$, wing area $16\unit{m^2}$, span $11\unit{m}$, speed $60\unit{m/s}$, $\rho = 1.2\unit{kg/m^3}$. In level flight $L = mg = 1.08\times10^4\unit{N}$. The dynamic pressure is $2160\unit{Pa}$, so $C_L = 0.31$. A thin flat section would need $\alpha = 2.8^\circ$. The mean circulation is $L/(\rho Ub) = 14\unit{m^2/s}$.

The induced drag is at least $D_\text{i} = 142\unit{N}$. All other drag, called *parasitic*, we describe by an assumed constant coefficient $0.030$: $0.030\times2160\times16 = 1037\unit{N}$. The total is $1.18\unit{kN}$, nine times less than the lift, and the power is $DU = 71\unit{kW}$.

At fixed weight the parasitic part grows as $U^2$ and the induced part as $1/U^2$. Their product is constant, so their sum is least when they are equal. Here that happens at $36\unit{m/s}$, with $D = 767\unit{N}$. Flying slower than this costs *more* thrust.

**A cyclist.** With $C_DS = 0.30\unit{m^2}$, a typical value, the drag in still air at $10\unit{m/s}$ is $18\unit{N}$ and the power $180\unit{W}$. At $12\unit{m/s}$ it is $26\unit{N}$ and $311\unit{W}$. For constant $C_D$ power grows as the *cube* of the speed.

## Checks

- **Dimensions.** $\rho U\Gamma$ is in $\mathrm{(kg/m^3)(m/s)(m^2/s) = N/m}$.
- **No circulation, no lift.** A symmetric section at $\alpha = 0$ has $\Gamma = 0$.
- **Very long wing.** At fixed lift per unit span, $D_\text{i}/L = L/(\tfrac12\rho U^2\pi b^2) \to 0$ as $b \to \infty$, and the plane result $D' = 0$ returns.

## Common mistakes and limits

- **Explaining lift by equal travel times.** Air parted at the front does not meet again at the rear; the upper air gets there first.
- **Opposing "Bernoulli" to "Newton".** The pressure on the surface and the momentum of the deflected air are two accounts of the same force. They must not be added.
- **Treating $C_D$ as a constant of the shape.** It is roughly constant only over limited ranges of Reynolds number. At very small Reynolds number the drag is proportional to $U$.
- **Forgetting the relative speed.** With a head wind, drag depends on the speed relative to the air, and the cyclist's power is drag times the speed relative to the *road*.
- **Going too fast.** Near and above the speed of sound compressibility changes both coefficients, and shock waves add *wave drag*.

## Connections

The page unites the ideal fluid, which gives lift, with the [boundary layer](boundary-layer.md), which sets the circulation and causes drag. The circulation of the starting vortex is discussed in *Kelvin's and Helmholtz's theorems*, and the drag of small slow spheres in *Stokes flow*. The sudden fall in the drag of a sphere is a case of the *transition to turbulence*.
