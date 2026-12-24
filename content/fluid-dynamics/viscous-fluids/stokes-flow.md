---
id: fluid-dynamics/viscous-fluids/stokes-flow
title: Stokes flow
summary: "Creeping viscous flow at low Reynolds number, including the drag on a sphere."
prerequisites: [fluid-dynamics/viscous-fluids/reynolds-number]
tags: [fluid-dynamics, viscosity, low-reynolds-number, drag, sedimentation]
aliases: [flusso di Stokes, moto di Stokes, legge di Stokes]
references:
  - title: "Stokes flow"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Stokes_flow"
    license: "CC-BY-SA-4.0"
    note: "Linearity, no memory except through the boundaries, time reversibility, Stokes' paradox for a cylinder."
  - title: "Stokes' law"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Stokes%27_law"
    license: "CC-BY-SA-4.0"
    note: "Assumptions of the drag law, 1851 derivation by Stokes, terminal velocity from weight minus buoyancy growing as radius squared, falling-sphere viscometer. Formulas not checked."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Fine mud stirred into a glass of water takes minutes or hours to settle, although each grain is more than twice as dense as the water. The droplets of a cloud fall so slowly that the gentlest rising air holds them up. For bodies this small, water and air are thick, sticky media. Inertia hardly counts: a grain moves only while something pushes it, and its speed is fixed by the balance between that push and friction. Flow in this regime is called Stokes flow, or *creeping flow*.

## The idea in words

At high Reynolds number a body has to throw fluid aside, and the fluid's inertia resists. At low Reynolds number it has to make layers of fluid slide over one another, and viscosity resists. Forces on each bit of fluid then balance at every instant, as they do on a book pushed slowly across a table. The flow has no memory: it depends on how the boundaries move *now*, not on how they moved before. Since viscosity spreads motion efficiently, a small body also drags along fluid many radii away.

## The equations

Start from the dimensionless form found on the page on the [Reynolds number](reynolds-number.md). When $\mathrm{Re} = \rho UL/\eta \ll 1$, the acceleration of the fluid is negligible compared with the viscous force. This holds if the flow is steady, or changes over times much longer than $\rho L^2/\eta$, the time in which motion diffuses across the body. For an incompressible Newtonian fluid of uniform viscosity $\eta$ (in $\mathrm{Pa\,s}$) the [Navier-Stokes equations](navier-stokes-equations.md) reduce to the **Stokes equations**

$$
\eta\,\nabla^2\vec v = \nabla p,\qquad \nabla\cdot\vec v = 0,
$$

where $\vec v$ is the velocity and $p$ the pressure, with the hydrostatic part removed. At solid surfaces the no-slip condition holds. The density has disappeared. Three properties follow from the form of the equations.

- **Linearity.** Solutions can be added. If the velocity of the walls is doubled, all velocities and all stresses double. So the drag on a body is proportional to its speed.
- **Reversibility.** If $(\vec v, p)$ is a solution, so is $(-\vec v, -p)$. Move the walls back along the same path, and every parcel of fluid returns to where it began, however slowly or quickly this is done, as long as inertia stays negligible. A swimmer whose stroke looks the same when played backwards gets nowhere.
- **Harmonic pressure.** The divergence of the first equation gives $\nabla^2p = \eta\nabla^2(\nabla\cdot\vec v) = 0$.

## Flow past a sphere

A solid sphere of radius $a$ is held at rest in an unbounded fluid that far away moves with uniform velocity $U$. Use spherical coordinates centred on it, with $\theta$ measured from the direction of the stream. By symmetry $\vec v$ has only the components $v_r$ and $v_\theta$.

**The pressure.** It must obey Laplace's equation, and by linearity its departure from the value $p_\infty$ far away must be proportional to $U$ and change sign when the stream is reversed. The simplest solution of this kind that dies away at infinity is

$$
p = p_\infty + A\,\frac{\cos\theta}{r^2},
$$

with $A$ to be found.

**The radial velocity.** For any vector field, $\nabla^2(\vec r\cdot\vec v) = \vec r\cdot\nabla^2\vec v + 2\,\nabla\cdot\vec v$. Here the last term is zero, and $\vec r\cdot\nabla p = r\,\partial p/\partial r$, so

$$
\nabla^2(rv_r) = \frac r\eta\frac{\partial p}{\partial r} = -\frac{2A}{\eta}\frac{\cos\theta}{r^2} .
$$

Put $rv_r = U\cos\theta\,H(r)$. The Laplacian of $H\cos\theta$ is $(H'' + 2H'/r - 2H/r^2)\cos\theta$, hence

$$
H'' + \frac{2H'}{r} - \frac{2H}{r^2} = -\frac{2A}{\eta U}\frac{1}{r^2} .
$$

A constant, $H = A/(\eta U)$, is a particular solution. The homogeneous equation has the solutions $r$ and $r^{-2}$. Far away $v_r \to U\cos\theta$, so $H \to r$. With $F = H/r$,

$$
v_r = U\cos\theta\,F(r),\qquad F = 1 + \frac{A}{\eta U}\frac1r + \frac{B}{r^3} .
$$

**The other component.** Write $v_\theta = -U\sin\theta\,G(r)$. The condition $\nabla\cdot\vec v = 0$ becomes $F' + 2F/r - 2G/r = 0$, that is $G = F + \tfrac12rF'$.

**No slip.** At $r = a$ we need $F = 0$ and $G = 0$, so also $F' = 0$. The second condition gives $A/(\eta U) = -3B/a^2$. The first then gives $1 - 3B/a^3 + B/a^3 = 0$, so $B = \tfrac12a^3$ and $A = -\tfrac32\eta Ua$. The solution is

$$
v_r = U\cos\theta\left(1 - \frac{3a}{2r} + \frac{a^3}{2r^3}\right),\qquad
v_\theta = -U\sin\theta\left(1 - \frac{3a}{4r} - \frac{a^3}{4r^3}\right),\qquad
p = p_\infty - \frac{3\eta Ua}{2}\frac{\cos\theta}{r^2} .
$$

We have used the radial equation and continuity. Substitution shows that the $\theta$ component of $\eta\nabla^2\vec v = \nabla p$ is satisfied as well.

![Left: streamlines of slow flow past a sphere, the same in front and behind. The red arrows are the force per unit area on the surface, equal at every point. Right: speed of the fluid beside the sphere against distance. In Stokes flow it rises from zero and is still a tenth below that of the stream at eight radii; an ideal fluid would be fastest at the surface and undisturbed a few radii away](../../../figures/fluid-dynamics/viscous-fluids/stokes-flow-past-a-sphere.svg)

## The drag: Stokes' law

Two stresses act on the surface. The pressure pushes inwards with $p$, whose component along the stream is $-p\cos\theta = -p_\infty\cos\theta + \frac{3\eta U}{2a}\cos^2\theta$. (The viscous normal stress $2\eta\,\partial v_r/\partial r$ is zero there, since $F'(a) = 0$.) The tangential stress is

$$
\tau_{r\theta} = \eta\,\frac{\partial v_\theta}{\partial r}\bigg|_{r=a} = -\eta U\sin\theta\,G'(a) = -\frac{3\eta U}{2a}\sin\theta,
$$

because $G'(a) = \frac{3}{4a} + \frac{3}{4a}$. Its component along the stream is $-\tau_{r\theta}\sin\theta$. Leaving out $p_\infty$, which gives no net force, the total force per unit area along the stream is

$$
\frac{3\eta U}{2a}\left(\cos^2\theta + \sin^2\theta\right) = \frac{3\eta U}{2a},
$$

the *same at every point* of the sphere. Multiplying by the area $4\pi a^2$,

$$
F = 6\pi\eta aU .
$$

This is **Stokes' law**, found by George Stokes in the middle of the nineteenth century. Since the average of $\cos^2\theta$ over a sphere is $\tfrac13$, one third of the drag comes from pressure and two thirds from friction. The law assumes a rigid sphere, no slip, a fluid without boundaries nearby, and $\mathrm{Re} \ll 1$.

## Settling: worked examples

A sphere of density $\rho_\text{s}$ falling in a fluid of density $\rho$ reaches a steady speed when drag balances weight minus buoyancy:

$$
6\pi\eta av = \tfrac43\pi a^3(\rho_\text{s} - \rho)g \quad\Rightarrow\quad v = \frac{2(\rho_\text{s} - \rho)ga^2}{9\eta} .
$$

**Silt in water.** For a quartz grain with $a = 10\unit{\mu m}$, $\rho_\text{s} = 2650\unit{kg/m^3}$ and $\eta = 1.0\times10^{-3}\unit{Pa\,s}$, we find $v = 0.36\unit{mm/s}$. It sinks $10\unit{cm}$ in $4.6$ minutes. Based on the diameter, $\mathrm{Re} = 0.007$: the law applies. A clay grain ten times smaller falls a hundred times more slowly, and needs almost eight hours.

**A cloud droplet.** With $a = 10\unit{\mu m}$ in air, $\eta = 1.8\times10^{-5}\unit{Pa\,s}$, a water droplet falls at $1.2\unit{cm/s}$, with $\mathrm{Re} = 0.016$. To fall $1\unit{km}$ it would take $23$ hours. How soon does it reach this speed? From $m\,\dd v/\dd t = mg - 6\pi\eta av$ (buoyancy is negligible in air), the speed approaches its limit as $1 - e^{-t/\tau}$ with

$$
\tau = \frac{m}{6\pi\eta a} = \frac{2\rho_\text{s}a^2}{9\eta} = 1.2\unit{ms}.
$$

**Measuring viscosity.** A steel ball, $a = 1.0\unit{mm}$ and $\rho_\text{s} = 7800\unit{kg/m^3}$, falls at $1.02\unit{cm/s}$ through a wide vessel of glycerine of density $1260\unit{kg/m^3}$. Solving for the viscosity, $\eta = 2(\rho_\text{s} - \rho)ga^2/(9v) = 1.4\unit{Pa\,s}$. The check $\mathrm{Re} = 0.018$ confirms that the method is sound.

## Checks

- **Dimensions.** $\eta aU$ is in $\mathrm{(N\,s/m^2)(m)(m/s) = N}$.
- **Scaling.** The page on the Reynolds number predicted a force proportional to $\eta UL$ at small $\mathrm{Re}$. Here the constant is found: $6\pi$ with $L = a$.
- **No sphere.** As $a \to 0$ at fixed $r$, $\vec v$ tends to the uniform stream and $F \to 0$.
- **Long reach.** The disturbance falls only as $1/r$. At $10$ radii beside the sphere it is still $7.5$ per cent of $U$. In ideal flow, where it falls as $1/r^3$, it is $0.05$ per cent.

## Common mistakes and limits

- **Using Stokes' law for large bodies.** Including the first effects of inertia multiplies the drag by about $1 + \tfrac{3}{16}\mathrm{Re}$, with $\mathrm{Re}$ based on the diameter. That is $2$ per cent more at $\mathrm{Re} = 0.1$. At $\mathrm{Re} = 1$ the excess is already well over $10$ per cent, and the correction itself is no longer accurate. For a water drop in air $\mathrm{Re}$ is already $0.1$ at a radius of $18\unit{\mu m}$. A raindrop is far outside the range.
- **Thinking that a streamlined shape helps.** Here a long tail adds surface and friction. What counts most is size.
- **Neglecting walls and neighbours.** Because the disturbance reaches so far, a vessel ten times wider than the sphere still slows it noticeably. In a dense suspension the grains hinder each other.
- **Expecting the theory to hold at any distance.** At a distance of about $a/\mathrm{Re}$ the neglected inertial term becomes as large as the viscous one, however small $\mathrm{Re}$ is. For a sphere the damage is slight. For an infinitely long cylinder across a stream it is fatal: the Stokes equations then have no steady solution that matches a uniform stream, which is *Stokes' paradox*.
- **Forgetting the size of molecules.** For particles in a gas that are not much larger than the mean free path of the molecules, the fluid slips at the surface and the drag is smaller.

## Connections

Stokes flow is the limit $\mathrm{Re} \to 0$ of the [Navier-Stokes equations](navier-stokes-equations.md). The opposite limit leads to the *boundary layer*. Stokes' law enters Millikan's oil-drop experiment, the settling of sediments and the theory of *Brownian motion*, where the same friction $6\pi\eta a$ determines how fast a small particle diffuses. Linear equations of this kind also rule *microfluidics* and the swimming of cells.
