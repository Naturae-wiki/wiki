---
id: geometry/vector-and-tensor-calculus/divergence
title: Divergence
summary: A scalar measure of how much a vector field spreads out from a point.
prerequisites: [geometry/vector-and-tensor-calculus/gradient]
tags: [vector-calculus, vector-fields, flux]
aliases: [divergenza]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

Watch the air near a leaking tyre valve, or water around the outlet of a hose held under the surface of a pool. More fluid leaves any small region around the opening than enters it. The **divergence** of a vector field turns that remark into a number at every point: draw a tiny closed box around the point, add up what flows out through its sides, subtract what flows in, and divide by the volume of the box. A positive result means the point acts as a source, a negative one means a sink, and zero means that whatever enters also leaves. The picture to keep in mind is this bookkeeping on a small box, not the overall look of the arrows, which can be misleading.

## Definition

Let $\vec A = A_x\,\uI + A_y\,\uJ + A_z\,\uK$ be a vector field whose components are differentiable functions of $x$, $y$ and $z$. Its divergence is the scalar field

$$
\nabla\cdot\vec A = \frac{\partial A_x}{\partial x}+\frac{\partial A_y}{\partial y}+\frac{\partial A_z}{\partial z} .
$$

The notation treats the operator $\nabla = \uI\,\partial_x+\uJ\,\partial_y+\uK\,\partial_z$, introduced with the [gradient](gradient.md), as if it were a vector in a [dot product](../vector-algebra/dot-product.md). Each component is differentiated only along its own direction: how $A_x$ changes with $y$ does not matter here, and enters the [curl](curl.md) instead.

If $\vec A$ is measured in some unit $[A]$, the divergence is measured in $[A]$ per metre. For a velocity field in $\mathrm{m/s}$ it comes out in $\mathrm{s^{-1}}$: it is the fractional rate at which a small piece of fluid gains volume.

## Flux per unit volume

The formula follows from the bookkeeping. The **flux** of $\vec A$ through a small flat face is the component of $\vec A$ along the normal to the face, multiplied by the area of the face. Take a box with sides $\Delta x$, $\Delta y$, $\Delta z$ centred at $(x,y,z)$, and count the flux as positive when it goes outwards.

On the face at $x+\Delta x/2$ the outward normal is $+\uI$, so the flux is about $A_x(x+\tfrac{\Delta x}{2},y,z)\,\Delta y\,\Delta z$. On the opposite face the outward normal is $-\uI$, and the flux is $-A_x(x-\tfrac{\Delta x}{2},y,z)\,\Delta y\,\Delta z$. To first order,

$$
A_x\!\left(x\pm\tfrac{\Delta x}{2},y,z\right) = A_x(x,y,z) \pm \frac{\Delta x}{2}\,\frac{\partial A_x}{\partial x} + \dots
$$

When the two contributions are added, the common value $A_x(x,y,z)$ cancels and only the change across the box survives:

$$
\left[A_x\!\left(x+\tfrac{\Delta x}{2}\right)-A_x\!\left(x-\tfrac{\Delta x}{2}\right)\right]\Delta y\,\Delta z \approx \frac{\partial A_x}{\partial x}\,\Delta x\,\Delta y\,\Delta z = \frac{\partial A_x}{\partial x}\,\Delta V .
$$

The faces perpendicular to $y$ and $z$ give the same expression with the other two components. Adding the three pairs, dividing by $\Delta V$ and letting the box shrink to the point,

$$
\nabla\cdot\vec A=\lim_{\Delta V\to0}\frac{1}{\Delta V}\oint_{\partial(\Delta V)}\vec A\cdot\dd\vec S ,
$$

where $\partial(\Delta V)$ is the surface of the box and $\dd\vec S$ is its area element, pointing outwards. No coordinates appear on the right-hand side. This is why the divergence is a genuine property of the field, the same in every rotated set of axes, and why it can be computed in [curvilinear coordinates](curvilinear-coordinates.md) by applying the same count to a curved cell.

## Three fields, three boxes

The figure carries out the count for three plane fields, with the same square box in each. In a plane, "volume" becomes area and "faces" become sides.

![Flux through the four sides of the same square, 0.5 on a side, in three plane fields; the dot is the origin and the numbers inside the square are the outward fluxes through the nearest side. (a) A field growing away from the origin: more leaves than enters, and the divergence is 4. (b) A shear flow: what enters on the left leaves on the right. (c) A field that falls as $1/r$: the arrows spread out, yet the four fluxes add up to zero. Arrow lengths are scaled separately in each panel.](../../../figures/geometry/vector-and-tensor-calculus/divergence-box-flux.svg)

In panel (a), $\partial_x(2x)+\partial_y(2y)=4$ everywhere, and the box confirms it: a net flux of $1.00$ over an area of $0.25$. Panel (c) is the instructive one. The arrows clearly fan out, but they also get shorter, and the two effects balance exactly.

To see that balance in general, use the product rule. For a scalar field $f$ and a vector field $\vec A$, differentiating each product $fA_x$, $fA_y$, $fA_z$ and collecting terms gives

$$
\nabla\cdot(f\vec A) = f\,\nabla\cdot\vec A + \vec A\cdot\nabla f .
$$

Apply it to a radial field $g(r)\,\vec r$ in space, where $r=|\vec r|$. Since $\nabla\cdot\vec r = 1+1+1=3$ and $\nabla g = g'(r)\,\vec r/r$,

$$
\nabla\cdot\big(g(r)\,\vec r\big) = 3\,g(r) + r\,g'(r) .
$$

For the inverse-square field $\vec r/r^3$ we have $g=r^{-3}$, so the result is $3r^{-3}-3r^{-3}=0$ at every point except the origin, where the field is not defined. In the plane the $3$ becomes a $2$, and the field with zero divergence is $\vec r/r^2$, the one in panel (c).

## Worked examples

**A shrinking box.** Take $\vec A = x^3\,\uI$ with $x$ and $\vec A$ in arbitrary units. The formula gives $\nabla\cdot\vec A = 3x^2 = 3$ at $x=1$. A box of side $h$ centred there gives

$$
\frac{(1+h/2)^3-(1-h/2)^3}{h} = 3+\frac{h^2}{4},
$$

which is $3.04$ for $h=0.4$, $3.01$ for $h=0.2$ and $3.0025$ for $h=0.1$. The error drops by four each time the side is halved, because the second-order terms left out of the expansion above are equal on opposite faces and cancel too.

**Air in a pump.** A piston moves at $u=2\unit{m/s}$ towards the closed end of a cylinder, when the air column is $h=0.10\unit{m}$ long. If the air is compressed uniformly, its velocity falls linearly from $u$ at the piston to zero at the closed end. With $z$ measured from the closed end, $v_z=-uz/h$, and

$$
\nabla\cdot\vec v = -\frac{u}{h} = -20\unit{s^{-1}} .
$$

Conservation of mass, for a density $\rho$, reads $\partial_t\rho+\nabla\cdot(\rho\vec v)=0$: the density in a small box falls by exactly what flows out. Here $\rho$ is uniform, so $\dd\rho/\dd t=-\rho\,\nabla\cdot\vec v = 1.2\times20 = 24\unit{kg/(m^3\,s)}$ for air at $1.2\unit{kg/m^3}$. The negative divergence means that the air is being squeezed.

## Checks and common mistakes

- **Uniform field.** Every derivative vanishes, so the divergence is zero, however strong the field is.
- **"Spreading arrows mean positive divergence."** Panel (c) shows spreading arrows with none. Conversely, parallel arrows have a positive divergence if they lengthen along their own direction, as in $x\,\uI$ for all $x$.
- **Writing a vector.** The divergence takes a vector field and returns a scalar. The gradient does the opposite.
- **Reading $\nabla\cdot\vec A$ as an ordinary product.** $\nabla$ acts on what follows it, so $\vec A\cdot\nabla$ is a different object: an operator still waiting for a function.
- **Points where the field is singular.** The formula says nothing at the origin of $\vec r/r^3$. All of its source sits there, and describing it needs the [Dirac delta](../../analysis/distributions-and-function-spaces/dirac-delta.md).

## Connections

This page builds on the [gradient](gradient.md). Adding up the boxes that fill a finite region leads to the [divergence theorem](divergence-theorem.md), and taking the divergence of a gradient gives the [Laplacian](laplacian.md). In physics, the divergence states local laws: Gauss's law $\nabla\cdot\vec E=\rho_q/\varepsilon_0$ says that [electric charge](../../electromagnetism/electrostatics-in-vacuum/electric-charge.md), of density $\rho_q$, is the source of the electric field $\vec E$ (with $\varepsilon_0$ the vacuum permittivity); $\nabla\cdot\vec B=0$ says that the magnetic field has no such sources; and $\nabla\cdot\vec v=0$ describes an incompressible flow.
