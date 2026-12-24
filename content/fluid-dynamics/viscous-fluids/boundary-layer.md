---
id: fluid-dynamics/viscous-fluids/boundary-layer
title: Boundary layer
summary: "The thin region near a solid surface where viscosity changes the flow from rest to the free stream."
prerequisites: [fluid-dynamics/viscous-fluids/reynolds-number]
tags: [fluid-dynamics, viscosity, boundary-layer, drag, flow-separation]
aliases: [strato limite]
references:
  - title: "Boundary layer"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Boundary_layer"
    license: "CC-BY-SA-4.0"
    note: "Prandtl 1904, thickness at 99% of the free stream, pressure constant across the layer, adverse gradients. Blasius numbers not checked here."
  - title: "Flow separation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Flow_separation"
    license: "CC-BY-SA-4.0"
    note: "Separation by an adverse pressure gradient, reversed flow, pressure drag, golf-ball dimples, later separation of turbulent layers."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Dust stays on the blades of a fan that has been spinning for months. The air rushes past at many metres per second, yet right at the surface it does not move at all. Somewhere between the blade and the rushing air the speed must climb from zero to its full value, and in air this happens within a few millimetres or less. This film is the boundary layer. It is thin, but it is where a smooth body gets its friction, and what happens in it decides whether the flow follows the body or breaks away.

## The idea in words

At high Reynolds number viscosity seems negligible, and yet a fluid without viscosity would slip along the wall and exert no drag. In 1904 Ludwig Prandtl resolved the contradiction by dividing the flow in two. Away from the surface the fluid behaves as if it were ideal. Close to the surface there is a layer so thin, and with velocity changing so steeply across it, that friction matters there *however small the viscosity is*.

Why is the layer thin? The wall slows the fluid that touches it, that fluid slows the next, and the slowing spreads outwards by diffusion. Meanwhile the stream carries everything downstream. Fluid that has travelled a distance $x$ at speed $U$ has been near the wall for a time $x/U$, and in that time viscosity has reached out a distance of order

$$
\delta \sim \sqrt{\nu t} = \sqrt{\frac{\nu x}{U}} = \frac{x}{\sqrt{\mathrm{Re}_x}},\qquad \mathrm{Re}_x = \frac{Ux}{\nu},
$$

where $\nu = \eta/\rho$ is the kinematic viscosity in $\mathrm{m^2/s}$ and $\mathrm{Re}_x$ is the [Reynolds number](reynolds-number.md) based on the distance from the front edge.

## Prandtl's equations

Consider steady, laminar, plane flow of an incompressible fluid of uniform viscosity along a wall, with $x$ along the wall and $y$ away from it. Let the wall be flat, or curved with a radius much larger than $\delta$. The [Navier-Stokes equations](navier-stokes-equations.md), with the hydrostatic pressure removed, are

$$
v_x\frac{\partial v_x}{\partial x} + v_y\frac{\partial v_x}{\partial y} = -\frac1\rho\frac{\partial p}{\partial x} + \nu\left(\frac{\partial^2v_x}{\partial x^2} + \frac{\partial^2v_x}{\partial y^2}\right),
$$

the similar equation for $v_y$, and $\partial v_x/\partial x + \partial v_y/\partial y = 0$. Let $L$ be the length of the wall and $\delta \ll L$ the thickness of the layer. We estimate the terms.

- **Continuity.** $\partial v_x/\partial x \sim U/L$, so $\partial v_y/\partial y$ is of the same order, and $v_y \sim U\delta/L$: a very small speed.
- **Along the wall.** Both terms on the left are of order $U^2/L$. The second derivative in $y$ is of order $U/\delta^2$, and the one in $x$, of order $U/L^2$, is smaller by $(\delta/L)^2$. We drop it. The surviving friction $\nu U/\delta^2$ is comparable with $U^2/L$ if $\delta \sim L/\sqrt{\mathrm{Re}}$, as found above.
- **Across the wall.** Every term in the $v_y$ equation is smaller by $\delta/L$ than its partner in the $v_x$ equation, so $(1/\rho)\,\partial p/\partial y \sim U^2\delta/L^2$. Over the whole layer the pressure changes by about $\rho U^2(\delta/L)^2$, which is negligible.

**The pressure in the layer is that of the ideal flow just outside it.** There the speed is $U(x)$, and the Euler equation gives $-(1/\rho)\,\dd p/\dd x = U\,\dd U/\dd x$. The boundary-layer equations are therefore

$$
v_x\frac{\partial v_x}{\partial x} + v_y\frac{\partial v_x}{\partial y} = U\frac{\dd U}{\dd x} + \nu\frac{\partial^2v_x}{\partial y^2},\qquad
\frac{\partial v_x}{\partial x} + \frac{\partial v_y}{\partial y} = 0,
$$

with $v_x = v_y = 0$ at $y = 0$, and $v_x \to U(x)$ far outside the layer.

## The flat plate

Put a thin plate along a uniform stream, with its front edge at $x = 0$. Then $U$ is constant and $\dd p/\dd x = 0$. Nothing in the problem singles out a particular length, so we expect the profile to have the same shape at every $x$, only stretched in proportion to $\sqrt{\nu x/U}$. Let

$$
s = y\sqrt{\frac{U}{\nu x}},\qquad v_x = U f'(s),
$$

where $f$ is an unknown function and the prime means $\dd/\dd s$. Continuity is satisfied if $v_x = \partial\psi/\partial y$ and $v_y = -\partial\psi/\partial x$. The choice $\psi = \sqrt{\nu Ux}\,f(s)$ gives the right $v_x$. With $\partial s/\partial x = -s/(2x)$,

$$
v_y = \frac12\sqrt{\frac{\nu U}{x}}\,(sf' - f),\qquad
\frac{\partial v_x}{\partial x} = -\frac{U}{2x}sf'',\qquad
\frac{\partial v_x}{\partial y} = U\sqrt{\frac{U}{\nu x}}\,f'',\qquad
\nu\frac{\partial^2v_x}{\partial y^2} = \frac{U^2}{x}f''' .
$$

Insert them in the equation of motion:

$$
-\frac{U^2}{2x}sf'f'' + \frac{U^2}{2x}(sf' - f)f'' = \frac{U^2}{x}f''' .
$$

The terms with $sf'f''$ cancel, $x$ drops out, and what remains is an ordinary differential equation,

$$
f''' + \tfrac12ff'' = 0,\qquad f(0) = f'(0) = 0,\quad f'(\infty) = 1 .
$$

This is the **Blasius equation**. That $x$ has disappeared confirms the guess of a common shape. There is no solution in elementary functions, but a computer finds it at once. The one number that matters most is the slope at the wall, $f''(0) = 0.332$.

**Thickness.** The speed approaches $U$ gradually, so the edge has to be defined by convention. The usual choice, $99$ per cent of $U$, is reached at $s = 4.91$:

$$
\delta_{99} = 4.91\,\frac{x}{\sqrt{\mathrm{Re}_x}} .
$$

A definition with a physical meaning is the **displacement thickness**, $\delta^* = \int_0^\infty(1 - v_x/U)\,\dd y = 1.72\,x/\sqrt{\mathrm{Re}_x}$. It is the distance by which the slowed layer pushes the outer stream away from the wall.

**Friction.** The stress on the wall is

$$
\tau_\text{w} = \eta\,\frac{\partial v_x}{\partial y}\bigg|_{y=0} = \eta U\sqrt{\frac{U}{\nu x}}\,f''(0) = \frac{0.332\,\rho U^2}{\sqrt{\mathrm{Re}_x}} .
$$

It falls as $1/\sqrt x$, because the layer thickens. Since $\int_0^L x^{-1/2}\,\dd x = 2\sqrt L$, the drag on one side of a plate of length $L$ and width $b$ is

$$
F = 0.664\,\frac{\rho U^2bL}{\sqrt{\mathrm{Re}_L}} \propto U^{3/2} .
$$

The power $3/2$ lies between the $U$ of slow flow and the $U^2$ of blunt bodies at high Reynolds number.

![Left: velocity profiles in the layer along a flat plate, from the numerical solution of the Blasius equation; heights are greatly exaggerated. All have the same shape, and the edge of the layer rises as the square root of the distance. Right: model profiles where the pressure grows along the wall. The slow fluid near the surface loses its forward speed; at the separation point the friction on the wall is zero, and beyond it the fluid at the wall flows backwards](../../../figures/fluid-dynamics/viscous-fluids/boundary-layer-growth-and-separation.svg)

## Worked example

Air with $\nu = 1.5\times10^{-5}\unit{m^2/s}$ and $\rho = 1.2\unit{kg/m^3}$ flows at $10\unit{m/s}$ along a smooth thin plate $0.50\unit{m}$ long and $1.0\unit{m}$ wide.

At the rear edge $\mathrm{Re}_L = 10\times0.50/(1.5\times10^{-5}) = 3.3\times10^5$. We take the layer to be laminar. Then $\delta_{99} = 4.91\times0.50/577\unit{m} = 4.3\unit{mm}$ and $\delta^* = 1.5\unit{mm}$. At $x = 0.10\unit{m}$ the thickness is $1.9\unit{mm}$. The drag on the two sides together is

$$
F = 2\times0.664\times\frac{1.2\times10^2\times1.0\times0.50}{577}\unit{N} = 0.14\unit{N}.
$$

In water at $0.10\unit{m/s}$, $1\unit{m}$ from the edge, $\mathrm{Re}_x = 10^5$ and $\delta_{99} = 16\unit{mm}$. The estimate $x/\sqrt{\mathrm{Re}_x} = 3\unit{mm}$ has the right scaling, and the factor $4.91$ makes up the difference.

## Separation

If the outer stream slows down, the pressure rises along the wall: $\dd p/\dd x = -\rho U\,\dd U/\dd x > 0$. This is called an **adverse** pressure gradient. The fluid outside has enough kinetic energy to climb the pressure hill. The fluid near the wall feels the same gradient but has lost most of its speed to friction. It slows, stops, and may be pushed back.

The equation shows it in the curvature of the profile. At $y = 0$ both velocities vanish, so

$$
\eta\,\frac{\partial^2v_x}{\partial y^2}\bigg|_{y=0} = \frac{\dd p}{\dd x} .
$$

Where the pressure rises, the profile bends forwards at the wall, although it must bend backwards farther out to join the stream. It becomes S-shaped, and its slope at the wall decreases. In steady plane flow the point where the slope reaches zero, $\tau_\text{w} = 0$, is the **separation point**. Beyond it there is reversed flow; the layer leaves the wall and forms a wide wake.

In the wake the pressure stays low, instead of recovering as in ideal flow. The difference in pressure between front and back is the main drag of a blunt body. So friction in a layer of a few millimetres controls the force on the whole body, even where the force itself is mostly pressure.

## The turbulent layer

Far enough downstream a laminar layer becomes turbulent. On a smooth plate in an ordinary stream this happens at $\mathrm{Re}_x$ of some hundreds of thousands; the value depends on roughness and on disturbances in the stream. In the example above, $\mathrm{Re}_x = 5\times10^5$ would be reached at $0.75\unit{m}$. Eddies mix fast fluid towards the wall, so a turbulent layer grows faster and has more friction. For the same reason it resists an adverse gradient better and separates later. The dimples of a golf ball make the layer turbulent on purpose: a little more friction is paid for with a much narrower wake.

## Checks

- **Dimensions.** $\nu x/U$ is in $\mathrm{(m^2/s)(m)/(m/s) = m^2}$.
- **Vanishing viscosity.** As $\nu \to 0$, $\delta \to 0$ and $F \propto \sqrt\nu \to 0$ for a laminar layer that stays attached. The wall value of the velocity stays zero all the way.
- **Consistency.** At the rear edge in the example $\delta_{99}/x = 0.0085$, so the layer is thin, as assumed.

## Common mistakes and limits

- **Treating $\delta_{99}$ as a sharp border.** It is a convention, and streamlines cross it: fluid keeps entering the layer.
- **Thinking that pressure changes across the layer.** It does not, to a good approximation. That is why a small hole in a wall measures the pressure of the outer stream.
- **Using the results at the front edge.** Where $\mathrm{Re}_x$ is not large, $\delta$ is not small compared with $x$, and the infinite stress at $x = 0$ is not real.
- **Applying them after separation, or to pipes.** Beyond the separation point the layer is no longer thin. In a long pipe the layers from the walls meet, and the flow becomes *Poiseuille flow*.

## Connections

Prandtl's idea joins the two limits of the [Navier-Stokes equations](navier-stokes-equations.md): *potential flow* outside, friction inside. In mathematics it is the model for [boundary layers in differential equations](../../analysis/variational-and-asymptotic-methods/mathematical-boundary-layers.md), where a small number multiplies the highest derivative. It is the key to *lift and drag*, since the layer sheds the vorticity that gives a wing its circulation, and separation causes the stall. Its instability is one route in the *transition to turbulence*.
