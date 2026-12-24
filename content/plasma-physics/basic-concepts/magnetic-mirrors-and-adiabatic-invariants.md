---
id: plasma-physics/basic-concepts/magnetic-mirrors-and-adiabatic-invariants
title: Magnetic mirrors and adiabatic invariants
summary: "Conserved quantities such as the magnetic moment that explain particle trapping in magnetic mirrors."
prerequisites: [plasma-physics/basic-concepts/guiding-center-drifts]
tags: [plasma-physics, plasma, magnetic-mirror, magnetic-moment, adiabatic-invariant, loss-cone, magnetic-confinement]
aliases: [specchi magnetici, invarianti adiabatici del moto di una carica, bottiglia magnetica]
references:
  - title: "Experimental verification of the conservation of the magnetic moment and the longitudinal invariant"
    author: "Juan Carlos Agurto, Felipe Darmazo, Amanda Guerra, Erick Burgos-Parra"
    url: "https://arxiv.org/abs/2601.09189"
    license: "CC-BY-4.0"
    note: "Section I: magnetic bottle, reflection at the mirror point, definitions of mu and J and when each is conserved."
  - title: "Kinetic simulations of collision-less plasmas in open magnetic geometries"
    author: "Atul Kumar, Juan F. Caneses Marin"
    url: "https://arxiv.org/abs/2106.01201"
    license: "CC0-1.0"
    note: "Section 6.4: loss-cone angle from the mirror ratio, and its change of shape with an electric potential."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A charged particle spirals along a magnetic field line towards a region where the lines crowd together. Its circles become smaller and flatter, its advance slows, stops, and reverses. The particle has been reflected by nothing but a stronger magnetic field. Two such **magnetic mirrors** facing each other make a *magnetic bottle*. Protons and electrons trapped in the Earth's field bounce in this way between the northern and southern hemispheres.

The explanation is a conserved quantity, or rather an almost conserved one. As the field seen by the particle changes, its **magnetic moment** stays the same, provided that the field changes little during one turn. Such a quantity is called an **adiabatic invariant**. A particle in a slowly varying field has up to three of them, one for each periodic part of its motion, and together they describe the motion over long times without following any single turn.

## The force along the field

Use the symbols of [single-particle motion](single-particle-motion-in-fields.md): charge $q$, mass $m$, velocity components $v_\parallel$ and $v_\perp$ along and across $\vec B$, Larmor radius $r_L=mv_\perp/(|q|B)$, and magnetic moment

$$
\mu=\frac{mv_\perp^2}{2B},
$$

in $\mathrm{J/T}$. The page on [guiding-centre drifts](guiding-center-drifts.md) found the average force $-\mu\nabla_\perp B$ of a gradient *across* the field. Now let the strength vary *along* it.

Take a field symmetric about the $z$ axis, with the guiding centre on the axis. If $B_z$ grows with $z$, the lines converge, so there must be a radial component. From $\nabla\cdot\vec B=0$,

$$
\frac1r\frac{\partial(rB_r)}{\partial r}=-\frac{\partial B_z}{\partial z}
\quad\Rightarrow\quad
B_r=-\frac r2\frac{\partial B_z}{\partial z},
$$

where $\partial B_z/\partial z$ is treated as constant across the small orbit. A positive charge circles clockwise when seen with $\vec B$ towards the viewer, so its azimuthal velocity is $v_\varphi=-v_\perp$, and the axial force is

$$
F_z=-qv_\varphi B_r=qv_\perp B_r=-\frac{qv_\perp r_L}{2}\frac{\partial B_z}{\partial z}=-\mu\frac{\partial B_z}{\partial z} .
$$

A negative charge circles the other way, and both signs change, with the same result. In general, with $s$ the distance along the field line,

$$
m\frac{\dd v_\parallel}{\dd t}=-\mu\frac{\partial B}{\partial s} .
$$

The force always points to weaker field, whichever way the particle is moving and whatever its charge.

## Why the magnetic moment is constant

**A field constant in time, non-uniform in space.** Multiply the last equation by $v_\parallel=\dd s/\dd t$:

$$
\frac{\dd}{\dd t}\left(\tfrac12mv_\parallel^2\right)=-\mu\frac{\dd B}{\dd t},
$$

where $\dd B/\dd t$ is the change seen by the moving particle. A magnetic force does no work, so the kinetic energy $K=\frac12mv_\parallel^2+\mu B$ is constant (with no electric field):

$$
0=\frac{\dd}{\dd t}\left(\tfrac12mv_\parallel^2\right)+\frac{\dd(\mu B)}{\dd t}=-\mu\frac{\dd B}{\dd t}+\mu\frac{\dd B}{\dd t}+B\frac{\dd\mu}{\dd t}
\quad\Rightarrow\quad\frac{\dd\mu}{\dd t}=0 .
$$

**A field uniform in space, changing in time.** Now there is an induced electric field, which does work. By Faraday's law its line integral round the orbit has the size $\pi r_L^2\,\dd B/\dd t$, and it accelerates the particle if $B$ is growing. In one turn, of duration $2\pi m/(|q|B)$, the energy gained is

$$
\Delta K_\perp=|q|\pi r_L^2\frac{\dd B}{\dd t}=\frac{K_\perp}{B}\,\frac{2\pi m}{|q|B}\frac{\dd B}{\dd t}=\mu\,\Delta B,
$$

using $r_L^2=2mK_\perp/(q^2B^2)$. Since $K_\perp=\mu B$ changes by $\mu\,\Delta B+B\,\Delta\mu$, again $\Delta\mu=0$.

Both arguments average over a turn. They hold when $r_L$ is much smaller than the length over which $B$ varies, and the cyclotron period much shorter than the time over which it varies. This is a case of the general theorem on [adiabatic invariants](../../mechanics/hamiltonian-mechanics/adiabatic-invariants.md): $\mu$ is, up to the constant factor $m/|q|$, the action variable of the gyration.

The flux through the orbit, $\pi r_L^2B=2\pi m\mu/q^2$, is then constant too. The particle keeps circling round the same bundle of field lines.

## Reflection and the loss cone

With $K$ and $\mu$ constant, $v_\parallel^2=\frac2m(K-\mu B)$. The product $\mu B$ acts as a potential energy, and the particle turns back where $\mu B=K$. Let $B_0$ be the weakest field, at the centre of the bottle, and $\alpha$ the **pitch angle** there, the angle between $\vec v$ and $\vec B$. Then $\mu=K\sin^2\alpha/B_0$, and the turning point is where

$$
B=\frac{B_0}{\sin^2\alpha} .
$$

If the strongest field available is $B_m$, only particles with a large enough pitch angle are reflected. Those with

$$
\sin^2\alpha<\sin^2\alpha_c=\frac{B_0}{B_m}=\frac1{\mathcal R}
$$

escape. $\mathcal R$ is the **mirror ratio**, and the escaping velocities fill a double cone of half-angle $\alpha_c$, the **loss cone**. It does not depend on mass, charge or energy.

For an isotropic distribution the lost fraction is the fraction of the sphere of directions inside the two cones, each of solid angle $2\pi(1-\cos\alpha_c)$:

$$
f_\text{lost}=1-\cos\alpha_c=1-\sqrt{1-\frac1{\mathcal R}} .
$$

![Left: computed orbit of an ion in a magnetic bottle, seen from the side, from one turning point to the other. Its pitch angle at the centre is 45 degrees, and it follows a field line. As the lines converge the turns become narrower and closer together, and the ion turns back where the field is twice that at the centre. The squares are the coils, sketched. Right: velocities at the centre of a bottle with mirror ratio 4. Velocities within 30 degrees of the field lie in the loss cone and escape](../../../figures/plasma-physics/basic-concepts/magnetic-bottle-and-loss-cone.svg)

## Worked example: a laboratory bottle

Near the centre of a bottle let $B=B_0(1+s^2/L^2)$ with $B_0=1.0\unit{T}$, $L=1.0\unit{m}$ and $B_m=4.0\unit{T}$ at the coils.

- **Loss cone.** $\mathcal R=4$, so $\alpha_c=30^\circ$, and $f_\text{lost}=1-\sqrt{3/4}=13\,\%$ of an isotropic plasma escapes in the first passage.
- **Turning point.** For $\alpha=45^\circ$, $B=2B_0$ and so $s=L=1.0\unit{m}$.
- **Bounce period.** The force $-\mu\,\partial B/\partial s=-(2\mu B_0/L^2)s$ is that of a harmonic oscillator with angular frequency $\sqrt{2\mu B_0/m}/L=v_{\perp0}/L$, where $v_{\perp0}$ is the perpendicular speed at the centre. A deuteron of $10\unit{keV}$ has $v=9.8\times10^5\unit{m/s}$ and $v_{\perp0}=6.9\times10^5\unit{m/s}$. The period is $2\pi L/v_{\perp0}=9.1\unit{\mu s}$, about $70$ gyration periods of $0.13\unit{\mu s}$.

**Check by direct integration.** The orbit in the figure solves the full equation of motion, with $r_L$ at the centre equal to $3.5\,\%$ of $L$. The computed turning points are at $1.02L$. The value of $mv_\perp^2/2B$ stays within $6\,\%$ along the path, mostly a ripple within each turn.

## Worked example: a proton in the Earth's field

In a dipole field, a line that crosses the equator at $\mathcal L$ Earth radii reaches the surface where the field is $\mathcal L^3\sqrt{4-3/\mathcal L}$ times stronger. For $\mathcal L=5$ the ratio is $230$ and the loss cone only $3.8^\circ$ wide: $0.2\,\%$ of an isotropic population. (The true cone is slightly wider, since the atmosphere absorbs particles above the surface.)

A proton of $100\unit{keV}$ with $\alpha=45^\circ$ at the equator turns back at a magnetic latitude of $23^\circ$. Integrating $\dd s/v_\parallel$ numerically along the line gives a bounce period of $26\unit{s}$. Its gyration period at the equator is $0.26\unit{s}$, and the drift round the Earth takes over an hour. The three motions are neatly separated in time.

## Three invariants for three motions

Each nearly periodic motion has its own invariant, valid when the field changes slowly compared with *that* period.

| Motion | Invariant | Proton above |
|---|---|---|
| Gyration | $\mu=mv_\perp^2/2B$ | $0.26\unit{s}$ |
| Bounce | $J=\oint mv_\parallel\,\dd s$ | $26\unit{s}$ |
| Drift round the Earth | $\Phi$, flux enclosed by the drift path | over $1\unit{h}$ |

The slower the motion, the easier it is to break its invariant. A magnetic storm that alters the field within minutes changes $\Phi$ but leaves $\mu$ intact.

The second invariant explains a way of accelerating particles. Between two steep mirrors a distance $d$ apart, $J\approx2mv_\parallel d$. If the mirrors slowly approach until $d$ is halved, $v_\parallel$ doubles: the particle gains speed at each reflection, like a ball between two approaching rackets.

## Checks

- **Dimensions.** $\mu\,\partial B/\partial s$ is $\mathrm{(J/T)(T/m)=N}$.
- **Uniform field.** For $\mathcal R\to1$, $\alpha_c\to90^\circ$: nothing is confined.
- **Strong mirror.** For $\mathcal R\gg1$, $f_\text{lost}\approx1/(2\mathcal R)$. The losses fall slowly, and never reach zero for finite $\mathcal R$.

## Common mistakes and limits

- **Saying that the field slows the particle down.** The speed is constant. Motion along the field is converted into gyration, and back.
- **Thinking that trapping is permanent.** Collisions change the pitch angle at random and keep refilling the loss cone. Electrons scatter faster than ions, so a mirror plasma tends to lose them first and to charge positively.
- **Believing that faster particles escape more easily.** Only the pitch angle counts, as long as $r_L$ is small. A very energetic particle, however, has a large $r_L$, and its $\mu$ is no longer conserved.
- **Using $\mu$ near a point of zero field,** where the Larmor radius diverges.
- **Using these formulas with an electric field along $\vec B$.** The conserved energy is then $\frac12mv_\parallel^2+\mu B+q\phi$, with $\phi$ the potential, and the loss cone changes shape.

## Connections

This page completes the study of single particles begun with [single-particle motion](single-particle-motion-in-fields.md) and [guiding-centre drifts](guiding-center-drifts.md): the gradient across the field gives a drift, the gradient along it a mirror. In a tokamak the field is stronger on the inner side, so some particles are trapped between local mirrors, a complication treated in *magnetic confinement and tokamaks*. *Planetary magnetospheres* contain the largest natural bottles, the radiation belts. How collisions scatter the pitch angle is the subject of the *Fokker-Planck collision operator*.
