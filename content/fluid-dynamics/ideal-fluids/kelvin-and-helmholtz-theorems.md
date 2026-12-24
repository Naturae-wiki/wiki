---
id: fluid-dynamics/ideal-fluids/kelvin-and-helmholtz-theorems
title: Kelvin's and Helmholtz's theorems
summary: "In an ideal fluid, circulation around a material loop is conserved and vortex lines move with the fluid."
prerequisites: [fluid-dynamics/ideal-fluids/vorticity]
tags: [fluid-dynamics, vorticity, circulation, ideal-fluid, conservation-laws]
aliases: [teorema di Kelvin, teoremi di Helmholtz, teorema della circolazione di Kelvin]
references:
  - title: "Kelvin's circulation theorem"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Kelvin%27s_circulation_theorem"
    license: "CC-BY-SA-4.0"
    note: "Statement, the conditions (inviscid, barotropic, conservative forces), outline of the proof, publication in 1869, rotating frames."
  - title: "Helmholtz's theorems"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Helmholtz%27s_theorems"
    license: "CC-BY-SA-4.0"
    note: "Constant strength along a vortex line, lines cannot end in the fluid, inviscid condition, decay by viscosity, publication in 1858."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A smoke ring crosses a room without falling apart. The smoke is not what holds it together: the ring is a closed tube of spinning air, and the smoke only makes it visible. Two results of the nineteenth century, by Hermann von Helmholtz and by William Thomson, later Lord Kelvin, explain why such structures last. In a fluid without friction, spin cannot be created or destroyed by pressure or gravity, provided density depends on pressure alone. The fluid carries it along, stretches it and folds it, but it never lets go of it.

## The idea in words

Mark a closed chain of fluid parcels with dye and follow it as it drifts and deforms. Such a loop, always made of the same parcels, is called a **material loop**. Go once round it, adding up the component of the velocity along the loop times the length of each step. The sum is the *circulation*. Kelvin's theorem says that it stays the same for ever, however contorted the loop becomes.

The reason is simple. The circulation can change only if the forces, added up round the loop, push the fluid round it. Gravity cannot: it is conservative, and its work around any closed path is zero. The pressure force $-\nabla p/\rho$ cannot either, if density depends on pressure alone, because it is then a gradient too.

## Kelvin's circulation theorem

Let $C(t)$ be a closed material loop in a fluid with velocity $\vec v$. Its circulation, in $\mathrm{m^2/s}$, is

$$
\Gamma(t) = \oint_{C(t)}\vec v\cdot\dd\vec\ell .
$$

**Theorem.** Suppose that

1. the fluid has no viscosity, at least along the loop;
2. the body forces are conservative, $\vec g = -\nabla\Phi$;
3. the fluid is **barotropic**: density is constant, or is a function of the pressure alone;
4. velocity and pressure are smooth along the loop, and are measured in an inertial frame.

Then

$$
\frac{\dd\Gamma}{\dd t} = 0 .
$$

**Proof.** Give each parcel of the loop a fixed label $a$, so that at time $t$ the loop is the curve $\vec r(a, t)$ and $\partial\vec r/\partial t = \vec v$ at fixed $a$. Then

$$
\Gamma = \oint\vec v\cdot\frac{\partial\vec r}{\partial a}\,\dd a .
$$

The range of $a$ does not change in time, so we can differentiate under the integral at fixed $a$. The time derivative of $\vec v$ following a parcel is $\mathrm{D}\vec v/\mathrm{D}t$, and that of $\partial\vec r/\partial a$ is $\partial\vec v/\partial a$. Hence

$$
\frac{\dd\Gamma}{\dd t} = \oint\frac{\mathrm{D}\vec v}{\mathrm{D}t}\cdot\dd\vec\ell + \oint\vec v\cdot\frac{\partial\vec v}{\partial a}\,\dd a .
$$

The second integrand is $\partial(\tfrac12v^2)/\partial a$. Integrated round a closed loop it gives zero, because $v^2$ returns to its starting value. In the first integral we insert the [Euler equation](euler-equation.md):

$$
\frac{\dd\Gamma}{\dd t} = -\oint\frac{\nabla p}{\rho}\cdot\dd\vec\ell - \oint\nabla\Phi\cdot\dd\vec\ell = -\oint\frac{\dd p}{\rho} .
$$

The integral of $\nabla\Phi$ vanishes for the same reason as before. If $\rho$ is a function of $p$, define $h(p) = \int\dd p/\rho(p)$. Then $\dd p/\rho = \dd h$, which also integrates to zero round a closed loop, and the theorem is proved.

Notice what was *not* used. The flow may be unsteady and compressible, and the loop need not be the edge of a surface lying in the fluid: it can encircle a wing or a cylinder.

![Left: a loop of marked fluid (thick line) is carried by a vortex that turns like a solid inside the shaded core and more slowly outside. The loop is drawn out into a spiral, yet its circulation, computed along the curve at each instant, keeps its first value. Right: a piece of vortex tube stretched to four times its length has a quarter of its section and four times the vorticity](../../../figures/fluid-dynamics/ideal-fluids/material-loop-and-vortex-tube.svg)

## Helmholtz's theorems

Recall from the page on [vorticity](vorticity.md) that a *vortex line* is tangent everywhere to $\vec\omega = \nabla\times\vec v$, that a *vortex tube* is made of the vortex lines through a closed curve, and that the circulation round a tube is the flux of $\vec\omega$ through it. This flux is called the **strength** of the tube. The order of the theorems varies from book to book.

**1. The strength of a vortex tube is the same all along it.** This follows from $\nabla\cdot\vec\omega = 0$ alone and holds at each instant in any fluid, even a viscous one. A tube therefore cannot simply end in the fluid. It may close on itself, like a smoke ring, or reach a boundary; it may also wind through the fluid without ever closing.

**2. Vortex lines move with the fluid.** Under the assumptions of Kelvin's theorem, parcels that lie on a vortex line at one time lie on a vortex line at all times.

*Proof.* Call a surface made of vortex lines a *vortex surface*. On it $\vec\omega\cdot\vers n = 0$. Take such a surface at time zero and follow its parcels. Draw any small loop on it that encloses a patch of the surface. By Stokes' theorem, the circulation round the loop is the flux of $\vec\omega$ through the patch, which is zero. By Kelvin's theorem it remains zero when the loop is carried along. So at any later time the flux through *every* small patch of the moved surface is zero, that is $\vec\omega\cdot\vers n = 0$: it is still a vortex surface. A vortex line is the intersection of two vortex surfaces. Both move with the fluid and remain vortex surfaces. On their intersection $\vec\omega$ is tangent to both, hence tangent to the intersection, which is again a vortex line.

**3. The strength of a vortex tube does not change in time.** By the second theorem the tube is made of the same parcels. A loop round it is a material loop, and its circulation is constant by Kelvin's theorem.

**Stretching.** Take a short piece of a thin tube, with length $\ell$, cross-section $A$ and vorticity $\omega$. Its strength $\omega A$ and its mass $\rho A\ell$ are both constant. Dividing one by the other,

$$
\frac{\omega}{\rho\,\ell} = \text{constant}.
$$

At uniform density, vorticity grows in proportion to the length of the tube. In a plane flow tubes cannot be stretched, and each parcel keeps its vorticity.

## Worked examples

**Water drawn to a drain.** In a wide basin a ring of water of radius $20\unit{cm}$ creeps round at $1.0\unit{cm/s}$. Its circulation is $2\pi\times0.20\times0.010 = 1.26\times10^{-2}\unit{m^2/s}$. When the ring has been drawn in to a radius of $1.0\unit{cm}$, $2\pi rv$ must be the same, and so $v = 0.20\unit{m/s}$, twenty times faster. This holds as long as the ring stays clear of the thin layer slowed by the bottom.

**A cyclone from air at rest.** The theorem needs an inertial frame. A horizontal ring of air of radius $r_0 = 100\unit{km}$ at latitude $45^\circ$, at rest relative to the ground, already has a circulation $f\pi r_0^2$, with $f = 1.03\times10^{-4}\unit{s^{-1}}$ the vertical component of the vorticity of the rotating Earth. Suppose that it contracts to $r = 50\unit{km}$ at the same latitude. If $v$ is its speed relative to the ground,

$$
2\pi rv + f\pi r^2 = f\pi r_0^2 \quad\Rightarrow\quad v = \frac{f\,(r_0^2 - r^2)}{2r} = 7.7\unit{m/s},
$$

in the same sense as the Earth's rotation: anticlockwise in the northern hemisphere.

**The vortex an aircraft leaves behind.** A wing at rest in still air starts to move. Draw a material loop so large that it encloses both the starting place and the wing for the whole time of interest. Its circulation was zero, and it stays zero because the loop lies wholly in undisturbed air. But a wing that lifts has a circulation around it: in potential flow the lift per unit span is $\rho U\Gamma$. An equal and opposite circulation must be found elsewhere inside the loop. It is in the **starting vortex**, shed from the rear edge when the motion begins. For a weight of $10\unit{kN}$ carried by a span of $10\unit{m}$ at $50\unit{m/s}$, with $\rho = 1.2\unit{kg/m^3}$ and taking the circulation as uniform along the span,

$$
\Gamma = \frac{10^4}{1.2\times50\times10}\unit{m^2/s} = 17\unit{m^2/s} .
$$

Friction near the wing's surface is what *makes* the circulation. Kelvin's theorem does not apply to a loop that passes through that layer, but it does apply to the large loop, and so it fixes the total.

## When circulation does change

**Density not a function of pressure.** Then $\dd\Gamma/\dd t = -\oint\dd p/\rho$ is not zero. On a summer day the air over the land is $6\unit{K}$ warmer than over the sea, up to a height $H = 500\unit{m}$. Take a loop that rises over the land and comes down over the sea, with horizontal sides along which the pressure is nearly constant. For an ideal gas $1/\rho = RT/(Mp)$, so a vertical side at temperature $T$ between the pressures $p_0$ below and $p_1$ above contributes $(R/M)\,T\ln(p_0/p_1)$ going up, and the opposite going down. If both sides run between the same two pressures, the sum is $(R/M)\,\Delta T\ln(p_0/p_1)$. Hydrostatic balance gives $(R/M)\,T\ln(p_0/p_1) \approx gH$, so

$$
\frac{\dd\Gamma}{\dd t} \approx gH\,\frac{\Delta T}{T} = 9.81\times500\times\frac{6}{288}\unit{m^2/s^2} = 102\unit{m^2/s^2}.
$$

If the horizontal sides are $30\unit{km}$ long, the loop measures $61\unit{km}$ and the mean speed along it grows by $1.7\times10^{-3}\unit{m/s^2}$. In an hour it would reach $6\unit{m/s}$, if friction did not oppose it. This is the **sea breeze**, blowing from sea to land near the ground.

**Viscosity.** For a fluid of uniform density and kinematic viscosity $\nu$ the friction force adds $\nu\oint\nabla^2\vec v\cdot\dd\vec\ell$. Vorticity then diffuses, over a distance of about $\sqrt{\nu t}$ in a time $t$. In water a vortex core of $1\unit{cm}$ is blurred in a time of order $L^2/\nu = 100\unit{s}$. For shorter times the theorems are a good guide.

## Checks

- **Dimensions.** $\oint\dd p/\rho$ is in $\mathrm{m^2/s^2}$, the units of $\Gamma$ divided by time.
- **Free vortex.** Every circle about the axis has the same $\Gamma$, and parcels go round on circles: a circular loop maps onto itself, and nothing changes.
- **Fluid started from rest.** $\Gamma = 0$ for every loop at the beginning, hence always. By Stokes' theorem the flow is irrotational. This is the foundation of *potential flow*.

## Common mistakes and limits

- **Using a loop fixed in space.** The theorem concerns loops that move with the fluid. Circulation round a fixed loop changes as vortices drift through it.
- **Thinking that vorticity is conserved.** Circulation is. In three dimensions the vorticity of a parcel changes whenever its tube is stretched.
- **Concluding that an ideal fluid can never swirl.** Vorticity present from the beginning remains.
- **Forgetting the barotropic condition.** Heated air and layered water create circulation without any friction.

## Connections

Helmholtz published his theorems on vortex motion in 1858, and Kelvin his in 1869. They restate the vorticity equation of the page on [vorticity](vorticity.md) in a form that needs no coordinates. They are the starting point for *lift*, for the dynamics of *rotating flows*, and for turbulence, where stretching of vortex tubes drives motion to smaller scales. The same mathematics returns in *magnetohydrodynamics*: in a perfect conductor magnetic field lines move with the fluid just as vortex lines do here.
