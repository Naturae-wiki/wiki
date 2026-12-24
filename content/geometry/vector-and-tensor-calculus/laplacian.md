---
id: geometry/vector-and-tensor-calculus/laplacian
title: Laplacian
summary: The divergence of the gradient, a second-order operator measuring how a field differs from its local average.
prerequisites: [geometry/vector-and-tensor-calculus/divergence]
tags: [vector-calculus, differential-operators, pde]
aliases: [laplaciano, operatore di Laplace]
references:
  - title: "Thermal diffusivity"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Thermal_diffusivity"
    license: "CC-BY-SA-4.0"
    note: "Table of values: 11.72 mm²/s for steel with 1% carbon."
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

Suppose you know the temperature at one point of a metal plate and at the points just around it. Will the point warm up or cool down? If it is colder than its surroundings on average, heat flows in and it warms; if it is hotter than average, it cools. What decides is neither the temperature nor its slope, but the difference between the value at the point and the average of its neighbours. The **Laplacian** is the operator that measures this difference. That is why it turns up in so many laws of physics: whenever each point responds only to its immediate surroundings, with no preferred direction, the Laplacian is the natural way to say so.

## Definition

For a scalar field $f(x,y,z)$ with second derivatives, the Laplacian is the [divergence](divergence.md) of the [gradient](gradient.md):

$$
\nabla^2 f=\nabla\cdot(\nabla f)=\frac{\partial^2 f}{\partial x^2}+\frac{\partial^2 f}{\partial y^2}+\frac{\partial^2 f}{\partial z^2} .
$$

The gradient has components $\partial_xf$, $\partial_yf$, $\partial_zf$, and the divergence differentiates each one once more along its own direction, which gives the sum on the right. The result is a scalar field. If $f$ has units $[F]$, the Laplacian has units $[F]$ per square metre; for a temperature that is $\mathrm{K/m^2}$. Many texts write $\Delta f$ instead of $\nabla^2f$.

The definition as a divergence already has a physical reading. If $\nabla f$ points "uphill", a positive Laplacian means that the uphill arrows spread out from the point: on balance, the surroundings are higher.

## On a line: neighbours at distance $h$

In one dimension the Laplacian is the second derivative. Expand $f$ at two neighbouring points,

$$
f(x\pm h)=f(x)\pm h\,f'(x)+\frac{h^2}{2}\,f''(x)\pm\frac{h^3}{6}\,f'''(x)+O(h^4),
$$

and add the two lines. The odd terms cancel, and after dividing by two

$$
\frac{f(x+h)+f(x-h)}{2}-f(x)=\frac{h^2}{2}\,f''(x)+O(h^4) .
$$

The left-hand side is the average of the two neighbours minus the value in the middle. The slope $f'$ has dropped out: a uniform slope raises one neighbour as much as it lowers the other.

![(a) On a curve, the average of two neighbours at distance $h$ lies on the chord. At the crest the value is above that average and the second derivative is negative; in the trough it is below and the second derivative is positive. (b) Values on a circle of radius $R$ around the origin, minus the value at the centre. For $x^2+y^2$ (dotted) all neighbours are higher. For $x^2-y^2$ (solid) the gains in one direction cancel the losses in the other, and the Laplacian is zero.](../../../figures/geometry/vector-and-tensor-calculus/laplacian-neighbour-average.svg)

## In space: the average over a sphere

Let $\bar f_R$ be the average of $f$ over the surface of a sphere of radius $R$ centred at $\vec r$. Call $\vec s$ the displacement from the centre to a point of the sphere, with components $s_i$, and expand:

$$
f(\vec r+\vec s)=f(\vec r)+\sum_i s_i\,\partial_if+\frac12\sum_{i,j}s_is_j\,\partial_i\partial_jf+\dots
$$

Now average each term over the sphere.

- The average of $s_i$ is zero, since every point has an opposite one.
- The average of $s_is_j$ with $i\ne j$ is zero, since reversing the sign of $s_i$ alone maps the sphere onto itself.
- The averages of $s_x^2$, $s_y^2$ and $s_z^2$ are equal by symmetry, and their sum is $R^2$, so each one is $R^2/3$.
- The third-order terms are odd and vanish like the first.

What remains is

$$
\bar f_R=f(\vec r)+\frac{R^2}{6}\,\nabla^2 f(\vec r)+O(R^4) .
$$

So $\nabla^2f>0$ where the point lies below the average of its neighbours, and $\nabla^2f<0$ where it lies above. In a plane the same argument gives $R^2/4$ in place of $R^2/6$, because $R^2$ is shared between two directions. The function $x^2+y^2$ in the figure confirms it: its Laplacian is $4$, and $\tfrac{R^2}{4}\times4=R^2$ is exactly its average on the circle.

**Check with a function that is not quadratic.** For $f=x^4$ at the point $(1,0,0)$, the Laplacian is $12x^2=12$, so the formula predicts an average of $1+2R^2$. Averaging exactly gives $1+2R^2+R^4/5$. At $R=0.1$ the two values are $1.02000$ and $1.02002$, and the difference is of order $R^4$ as expected.

## Harmonic functions

A function with $\nabla^2f=0$ throughout a region is called **harmonic** there. It equals its average over every sphere that lies, with its interior, inside the region. One consequence is that a harmonic function that is not constant has no local maximum or minimum in the interior: at a maximum no value on a small sphere exceeds the centre, so the average can equal the centre only if the function is constant around it. Its extreme values sit on the boundary.

The most important example is $1/r$, with $r=\sqrt{x^2+y^2+z^2}$. Since $\partial_xr=x/r$,

$$
\partial_x\frac1r=-\frac{x}{r^3}, \qquad \partial_x^2\frac1r=-\frac{1}{r^3}+\frac{3x^2}{r^5} .
$$

Adding the matching terms for $y$ and $z$,

$$
\nabla^2\frac1r=-\frac{3}{r^3}+\frac{3(x^2+y^2+z^2)}{r^5}=0 \qquad (r\ne0) .
$$

At the origin the function is singular and the result does not apply; the source hidden there is a [Dirac delta](../../analysis/distributions-and-function-spaces/dirac-delta.md), $\nabla^2(1/r)=-4\pi\,\delta^3(\vec r)$. For a general function of $r$ alone, a similar calculation gives $\nabla^2f=f''(r)+\tfrac{2}{r}f'(r)$. Other coordinate systems are treated under [curvilinear coordinates](curvilinear-coordinates.md).

## Worked example: a point on a steel plate

A thin steel plate is measured on a square grid with spacing $h=1\unit{cm}$. One point is at $21\unit{^\circ C}$; its four neighbours are at $20$, $22$, $25$ and $23\unit{^\circ C}$. Applying the formula on a line to both directions and adding,

$$
\nabla^2T\approx\frac{T_1+T_2+T_3+T_4-4T_0}{h^2}=\frac{90-84}{(0.01)^2}=6\times10^4\unit{K/m^2} .
$$

The neighbours average $22.5\unit{^\circ C}$, so the point is $1.5\unit{K}$ too cold and must warm up. How fast is given by the [heat equation](../../differential-equations/partial-differential-equations/heat-equation.md), $\partial_tT=D\,\nabla^2T$, where $D$ is the thermal diffusivity. With $D\approx1.2\times10^{-5}\unit{m^2/s}$, the value for steel with $1\,\%$ of carbon, the initial rate is $0.72\unit{K/s}$. The units agree: $\mathrm{m^2/s}$ times $\mathrm{K/m^2}$ is $\mathrm{K/s}$. This five-point formula is also how a computer solves such equations.

## The Laplacian of a vector field

In Cartesian coordinates, $\nabla^2$ acts on a vector field component by component. It then obeys

$$
\nabla\times(\nabla\times\vec A)=\nabla(\nabla\cdot\vec A)-\nabla^2\vec A .
$$

To verify the $x$ component, write the left-hand side with the definition of the [curl](curl.md):

$$
\partial_y(\partial_xA_y-\partial_yA_x)-\partial_z(\partial_zA_x-\partial_xA_z)
=\partial_x(\partial_yA_y+\partial_zA_z)-(\partial_y^2+\partial_z^2)A_x .
$$

Adding and subtracting $\partial_x^2A_x$ turns the right-hand side into $\partial_x(\nabla\cdot\vec A)-\nabla^2A_x$. This identity leads from Maxwell's equations to the wave equation for light.

## Common mistakes

- **"Positive Laplacian means a minimum."** It means below the average of the neighbours. The function $x^2$ has Laplacian $2$ at $x=5$, where it is simply rising.
- **"Zero Laplacian means flat."** The saddle $x^2-y^2$ is curved in both directions, but the curvatures cancel.
- **Acting on polar components one by one.** In spherical or cylindrical coordinates the unit vectors change from point to point, and the component rule fails. The curl identity above remains valid and can be used instead.
- **Confusing $\nabla^2f$ with $|\nabla f|^2$.** The second is the squared slope and contains only first derivatives.

## Connections

This page builds on the [divergence](divergence.md). The Laplacian is the core of the [Laplace and Poisson equations](../../differential-equations/partial-differential-equations/laplace-and-poisson-equations.md), where a potential is determined by its sources, of the [wave equation](../../differential-equations/partial-differential-equations/wave-equation.md), where points below the local average are accelerated upwards, and of the [Schrödinger equation](../../differential-equations/partial-differential-equations/schrodinger-equation-as-a-pde.md), where it represents kinetic energy.
